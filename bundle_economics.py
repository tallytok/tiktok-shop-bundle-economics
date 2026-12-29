#!/usr/bin/env python3
"""
TikTok Shop Bundle Economics Calculator (US & UK)
Open-source reference script by TallyTok (https://tallytok.com)
Zero external dependencies — Python 3.8+
"""

from dataclasses import dataclass
from typing import List


@dataclass
class BundleInput:
    label: str
    units: int
    single_price: float
    bundle_discount_pct: float
    unit_cogs: float
    shipping_cost: float
    packaging_cost: float
    market: str = "US"            # "US" or "UK"
    vat_registered: bool = False  # Applies when market == "UK"
    vat_rate_pct: float = 20.0
    referral_fee_pct: float = 6.0  # US baseline 6%, UK baseline 9%
    affiliate_pct: float = 10.0
    seller_promo_pct: float = 0.0
    refund_buffer_pct: float = 2.0


def evaluate_bundle(item: BundleInput) -> dict:
    list_price = round(item.single_price * item.units, 2)
    gross_price = round(list_price * (1 - item.bundle_discount_pct / 100.0), 2)
    customer_savings = round(list_price - gross_price, 2)

    if item.market.upper() == "UK" and item.vat_registered:
        divisor = 1.0 + item.vat_rate_pct / 100.0
        output_vat = round(gross_price - (gross_price / divisor), 2)
        net_revenue = round(gross_price - output_vat, 2)
    else:
        output_vat = 0.0
        net_revenue = gross_price

    cogs_total = round(item.unit_cogs * item.units, 2)
    referral_fee = round(gross_price * (item.referral_fee_pct / 100.0), 2)
    affiliate_fee = round(gross_price * (item.affiliate_pct / 100.0), 2)
    promo_cost = round(gross_price * (item.seller_promo_pct / 100.0), 2)
    refund_cost = round(net_revenue * (item.refund_buffer_pct / 100.0), 2)

    total_costs = round(
        cogs_total
        + item.shipping_cost
        + item.packaging_cost
        + referral_fee
        + affiliate_fee
        + promo_cost
        + refund_cost,
        2,
    )
    contribution = round(net_revenue - total_costs, 2)
    margin_gross_pct = round((contribution / gross_price) * 100.0, 2) if gross_price else 0.0
    margin_net_pct = round((contribution / net_revenue) * 100.0, 2) if net_revenue else 0.0
    profit_per_unit = round(contribution / item.units, 2)
    be_roas = round(gross_price / contribution, 2) if contribution > 0 else float("inf")
    ship_drag_pct = round((item.shipping_cost / gross_price) * 100.0, 1) if gross_price else 0.0

    return {
        "label": item.label,
        "units": item.units,
        "gross_price": gross_price,
        "customer_savings": customer_savings,
        "output_vat": output_vat,
        "net_revenue": net_revenue,
        "cogs": cogs_total,
        "shipping": item.shipping_cost,
        "ship_drag_pct": ship_drag_pct,
        "packaging": item.packaging_cost,
        "referral_fee": referral_fee,
        "affiliate_fee": affiliate_fee,
        "promo_cost": promo_cost,
        "refund_cost": refund_cost,
        "contribution": contribution,
        "margin_gross_pct": margin_gross_pct,
        "margin_net_pct": margin_net_pct,
        "profit_per_unit": profit_per_unit,
        "max_cpa": max(contribution, 0.0),
        "be_roas": be_roas,
    }


def max_safe_discount(
    single_unit_profit: float,
    units: int,
    single_price: float,
    unit_cogs: float,
    bundle_shipping: float,
    bundle_packaging: float,
    variable_fee_pct_sum: float,
    match_total_unit_profit: bool = True,
) -> dict:
    """Compute minimum bundle price and max discount % without cutting profit."""
    target_profit = single_unit_profit * units if match_total_unit_profit else single_unit_profit
    fixed_bundle_cost = unit_cogs * units + bundle_shipping + bundle_packaging
    denom = 1.0 - (variable_fee_pct_sum / 100.0)
    min_price = (target_profit + fixed_bundle_cost) / denom
    gross_list = single_price * units
    max_disc_pct = (1.0 - min_price / gross_list) * 100.0
    return {
        "min_price": round(min_price, 2),
        "max_discount_pct": round(max_disc_pct, 2),
    }


def print_table(results: List[dict], currency: str = "$") -> None:
    header = (
        f"{'Tier':<12} {'Price':>8} {'Ship%':>6} {'Fees+Ref':>9} "
        f"{'Profit':>8} {'Margin%':>8} {'$/Unit':>8} {'BE ROAS':>8}"
    )
    print(header)
    print("-" * len(header))
    for r in results:
        fees_sum = r["referral_fee"] + r["affiliate_fee"] + r["promo_cost"] + r["refund_cost"]
        roas_str = f"{r['be_roas']:.2f}x" if r["be_roas"] != float("inf") else "N/A"
        print(
            f"{r['label']:<12} {currency}{r['gross_price']:>7.2f} "
            f"{r['ship_drag_pct']:>5.1f}% {currency}{fees_sum:>8.2f} "
            f"{currency}{r['contribution']:>7.2f} {r['margin_gross_pct']:>7.2f}% "
            f"{currency}{r['profit_per_unit']:>7.2f} {roas_str:>8}"
        )


def run_examples() -> None:
    print("=== US Sub-$20 Example ($12 SKU, 6% Ref, 10% Aff, 2% Refund Buffer) ===")
    us_tiers = [
        BundleInput("1x Single", 1, 12.00, 0.00, 3.20, 4.75, 0.35),
        BundleInput("2-Pack", 2, 12.00, 8.33, 3.20, 5.25, 0.50),
        BundleInput("3-Pack", 3, 12.00, 12.50, 3.20, 5.95, 0.65),
        BundleInput("4-Pack", 4, 12.00, 15.00, 3.20, 6.70, 0.80),
    ]
    us_results = [evaluate_bundle(t) for t in us_tiers]
    print_table(us_results, "$")

    print("\n=== Max Safe Discount Check (preserving $1.54/unit profit) ===")
    for n, ship, pack in [(2, 5.25, 0.50), (3, 5.95, 0.65), (4, 6.70, 0.80)]:
        d = max_safe_discount(us_results[0]["contribution"], n, 12.00, 3.20, ship, pack, 18.0, True)
        print(f"{n}-Pack -> Min Price: ${d['min_price']:.2f} | Max Discount: {d['max_discount_pct']:.2f}%")

    print("\n=== UK VAT-Registered Example (£14 SKU, 9% Comm, 10% Aff, 20% Output VAT) ===")
    uk_tiers = [
        BundleInput("1x Single", 1, 14.00, 0.0, 3.00, 3.20, 0.30, "UK", True, 20.0, 9.0, 10.0, 0.0, 2.0),
        BundleInput("2-Pack", 2, 14.00, 8.0, 3.00, 3.55, 0.45, "UK", True, 20.0, 9.0, 10.0, 0.0, 2.0),
        BundleInput("3-Pack", 3, 14.00, 12.0, 3.00, 4.10, 0.60, "UK", True, 20.0, 9.0, 10.0, 0.0, 2.0),
    ]
    uk_results = [evaluate_bundle(t) for t in uk_tiers]
    print_table(uk_results, "£")


if __name__ == "__main__":
    run_examples()
