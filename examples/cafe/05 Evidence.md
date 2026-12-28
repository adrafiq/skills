# One preorder reduced waiting in this replay

**Result** — The four synthetic orders meet the [[03 Design|decision rule]]. Further measurement is warranted. Results from this tiny sample apply only to this replay.

Run `python3 examples/cafe/replay.py` from the repository root. Recorded with Python 3.15.3 on 29 December 2026 for [[04 Ticket|CAF-01]].

| Measure | All at counter | A preorders |
| --- | ---: | ---: |
| Total cashier wait | 30 s | 15 s |
| Total pickup wait | 240 s | 150 s |
| Average cashier queue across 600 seconds | 0.05 people | 0.025 people |
| Average pickup queue across 600 seconds | 0.40 people | 0.25 people |
| On-site p90 | 120 s | 95 s |

## Cross-check

- In the control, A pays at second 70, finishes preparation at 100 and collects at 105. With a preorder, preparation runs from 20 to 50. A arrives at 60 and collects at 65.
- The on-site times for A through D are 45, 70, 95 and 120 seconds in the control and 5, 45, 70 and 95 in the variant.
- The script confirmed that removing all preorders reproduces the control and rejected a duplicate ID.

## Next decision

A starts preparation during idle time. Test whether the result holds when the prep station is already busy and several customers preorder. Return to [[02 Research|the research question]] before considering changes in a real café.
