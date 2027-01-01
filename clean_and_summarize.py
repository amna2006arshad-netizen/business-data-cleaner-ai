import csv
from collections import defaultdict


def load_and_clean(path: str = "sample_sales.csv") -> list[dict]:
    cleaned_rows = []
    seen_ids = set()

    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            order_id = (row.get("order_id") or "").strip()
            if not order_id or order_id in seen_ids:
                continue

            raw_revenue = (row.get("revenue") or "").strip()
            raw_qty = (row.get("quantity") or "").strip()
            if not raw_revenue or not raw_qty:
                continue

            cleaned_rows.append({
                "order_id": order_id,
                "category": (row.get("category") or "Unknown").strip(),
                "region": (row.get("region") or "Unknown").strip(),
                "revenue": float(raw_revenue),
                "quantity": int(raw_qty),
            })
            seen_ids.add(order_id)

    return cleaned_rows


def summarize(rows: list[dict]) -> dict:
    total_revenue = sum(r["revenue"] for r in rows)
    total_orders = len(rows)
    aov = round(total_revenue / total_orders, 2) if total_orders else 0.0

    by_category = defaultdict(float)
    for r in rows:
        by_category[r["category"]] += r["revenue"]

    return {
        "clean_orders": total_orders,
        "total_revenue": total_revenue,
        "avg_order_value": aov,
        "revenue_by_category": dict(by_category),
    }


if __name__ == "__main__":
    data = load_and_clean()
    print(summarize(data))
