# Replay the same rush twice

Use the [[02 Research|two-queue measurement]] to test a single change. In the control everyone orders at the counter. In the variant A submits early and bypasses the cashier. All other inputs stay fixed.

## Inputs

The synthetic rush lasts 600 seconds. Times are seconds after opening. Each station starts idle, with one worker. Cashier service takes 10 seconds, preparation 30 and handoff 5.

| Order | Arrival | Submitted early in variant |
| --- | ---: | ---: |
| A | 60 | 20 |
| B | 65 | — |
| C | 70 | — |
| D | 75 | — |

## Rules

1. Serve each station in order of eligibility, breaking ties by order ID. An early order enters preparation when submitted. A counter order enters after payment.
2. Start handoff once both the customer and the drink are present. Count cashier wait until service starts. Count pickup wait from payment completion or preorder customer arrival until handoff starts.
3. Clip both queues to the rush window. For each scenario report total customer-seconds waiting at each station and nearest-rank p90 of arrival-to-collection time. With four customers p90 is the longest time.
4. Reject duplicate IDs. With no preorders, both runs must agree.

**Decision rule** — Continue investigating only if cashier wait decreases while pickup wait and on-site p90 stay level or fall. Use [[04 Ticket|the experiment ticket]] to run the check.
