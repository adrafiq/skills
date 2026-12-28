"""Replay the synthetic orders from the café vault. All times are in seconds."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    name: str
    arrival: int
    preorder: int | None = None


ORDERS = (Order("A", 60, 20), Order("B", 65), Order("C", 70), Order("D", 75))
RUSH = 600


def serve(jobs, duration):
    """One idle server, earliest eligible job first, ties broken by order ID."""
    free_at = 0
    times = {}
    for eligible, name in sorted(jobs):
        start = max(eligible, free_at)
        free_at = start + duration
        times[name] = (start, free_at)
    return times


def replay(orders, enable_preorders):
    if not orders or len({order.name for order in orders}) != len(orders):
        raise ValueError("Supply a nonempty rush with unique order IDs")
    if any(not 0 <= order.arrival < RUSH for order in orders):
        raise ValueError("Arrival outside the rush")
    ahead = {o.name: o.preorder for o in orders if enable_preorders and o.preorder is not None}
    if any(not 0 <= ahead[o.name] <= o.arrival for o in orders if o.name in ahead):
        raise ValueError("Preorder must be submitted between opening and arrival")

    cashier = serve([(o.arrival, o.name) for o in orders if o.name not in ahead], 10)
    preparation = serve([
        (ahead[o.name] if o.name in ahead else cashier[o.name][1], o.name)
        for o in orders
    ], 30)
    handoff = serve([(max(o.arrival, preparation[o.name][1]), o.name) for o in orders], 5)
    cashier_wait = 0
    pickup_wait = 0
    elapsed = []
    for order in orders:
        name = order.name
        if name in cashier:
            cashier_wait += min(RUSH, cashier[name][0]) - order.arrival
            pickup_arrival = cashier[name][1]
        else:
            pickup_arrival = order.arrival
        pickup_wait += max(0, min(RUSH, handoff[name][0]) - pickup_arrival)
        elapsed.append(handoff[name][1] - order.arrival)
    rank = (9 * len(elapsed) + 9) // 10
    return cashier_wait, pickup_wait, sorted(elapsed)[rank - 1]


def main():
    control = replay(ORDERS, False)
    variant = replay(ORDERS, True)
    print("Scenario       Cashier wait   Pickup wait   On-site p90")
    for label, result in [("Counter", control), ("A preorders", variant)]:
        print(f"{label:<14} {result[0]:>8}s {result[1]:>12}s {result[2]:>12}s")

    plain_orders = [Order(o.name, o.arrival) for o in ORDERS]
    if replay(plain_orders, True) != control:
        raise RuntimeError("Empty preorder cohort changed the baseline")
    try:
        replay(ORDERS + (ORDERS[0],), True)
    except ValueError as error:
        if "unique order IDs" not in str(error):
            raise
    else:
        raise RuntimeError("Duplicate order ID was accepted")
    print("Checks passed for an empty preorder cohort and a duplicate ID.")


if __name__ == "__main__":
    main()
