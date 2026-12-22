# FabSupply | Spare parts allocation
**In progress** · Python 3.9+ · Standard library · Synthetic data

Which orders need a transfer or escalation? This single-cycle simulation assigns 100 parts across Hsinchu, Taichung and Tainan to 500 orders. No live ERP connection.

```sh
python3 plan.py
python3 -m unittest -v
```

The run replaces two CSV reports. Open **orders.csv** in Excel and filter Unfilled > 0, then Priority = urgent. Site columns are quantities sourced from each site. Transfer units are included in those quantities. In **stock.csv**, Review flags closing balances at or below 10 (illustrative demand of 2/day × 3 days + 4 buffer).

| Seed 42 result | Value |
|---|---:|
| Fully allocated orders | 255 of 500 |
| Units requiring transfer | 920 |
| Unfilled units | 1,702 |

Urgent orders precede routine orders, then lower order IDs go first. Use local stock first, then the largest remaining donor. Protect four units at every site. For a six-unit urgent order with one local and four transferable units above buffer, allocate five and escalate one. Reservations reduce the next order's available quantity.

This is a proposed allocation, not a shipping commitment. Transit times and open purchase orders are out of scope. Next step: compare transfer dates with customer deadlines.
