"""One planning cycle for synthetic spare-part orders."""
import csv
from random import Random
from pathlib import Path

SITES = ("Hsinchu", "Taichung", "Tainan")


def sample():
    rng = Random(42)
    parts = [f"P{i:03}" for i in range(1, 101)]
    stock = {(p, s): rng.randint(4, 24) for p in parts for s in SITES}
    orders = [(rng.choice(("routine", "urgent")), i, rng.choice(parts),
               rng.choice(SITES), rng.randint(1, 15)) for i in range(1, 501)]
    return stock, orders


def allocate(stock, orders, reserve=4):
    """Use local stock first. Protect the buffer at every site."""
    left = stock.copy()
    rows = []
    for priority, number, part, site, qty in sorted(orders, key=lambda o: (o[0] != "urgent", o[1])):
        need = qty
        sources = [site] + sorted((s for s in SITES if s != site),
                                  key=lambda s: -left[part, s])
        used = dict.fromkeys(SITES, 0)
        for source in sources:
            key = part, source
            take = min(need, max(0, left[key] - reserve))
            used[source] = take
            left[key] -= take
            need -= take
        rows.append([number, priority, part, site, qty, *used.values(), qty-used[site]-need, need])
    return rows, left


def export(name, header, rows):
    with Path(name).open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


if __name__ == "__main__":
    inventory, demand = sample()
    result, remaining = allocate(inventory, demand)
    export("orders.csv", ["ID", "Priority", "Part", "Destination", "Requested",
                          *SITES, "Transfer units", "Unfilled"], result)
    export("stock.csv", ["Part", "Site", "Start", "End", "Buffer", "Reorder point", "Review"],
           ([p, s, n, remaining[p, s], 4, 10, remaining[p, s] <= 10]
            for (p, s), n in inventory.items()))
    print("Orders fully allocated:", sum(row[-1] == 0 for row in result))
    print("Transfer units:", sum(row[-2] for row in result))
    print("Unfilled units:", sum(row[-1] for row in result))
