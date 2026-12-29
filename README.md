# TikTok Shop Bundle Economics

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB.svg)](./bundle_economics.py)
[![Markets](https://img.shields.io/badge/Markets-US%20%26%20UK-111827.svg)](#worked-case-studies)

An open-source unit economics reference, pricing framework, and zero-dependency Python model for **US and UK TikTok Shop sellers** pricing multi-pack bundles and sub-$20 SKUs.

Maintained by [TallyTok](https://tallytok.com) — free, no-login browser calculators for TikTok Shop sellers. For interactive web modeling without running code, use the [TikTok Shop Bundle Pricing Calculator](https://tallytok.com/bundle-pricing.html).

---

## Table of Contents

1. [Why Sub-$20 Single SKUs Lose Margin](#why-sub-20-single-skus-lose-margin)
2. [Core Formulas (US & UK)](#core-formulas-us--uk)
3. [Worked Case Study 1: US $12 SKU (1x to 4-Pack)](#worked-case-study-1-us-12-sku-1x-to-4-pack)
4. [Discount Cliff Analysis (Max Safe Bundle Discount)](#discount-cliff-analysis-max-safe-bundle-discount)
5. [Cross-Price-Point Matrix ($10 to $25 SKUs)](#cross-price-point-matrix-10-to-25-skus)
6. [Affiliate Commission Headroom](#affiliate-commission-headroom)
7. [Worked Case Study 2: UK £14 SKU (VAT vs. Non-VAT)](#worked-case-study-2-uk-14-sku-vat-vs-non-vat)
8. [Impact on GMV Max Break-Even ROAS & Max CPA](#impact-on-gmv-max-break-even-roas--max-cpa)
9. [Quickstart: Run the Python Model](#quickstart-run-the-python-model)
10. [Operational Bundling Checklist](#operational-bundling-checklist)
11. [Common Bundle Pricing Mistakes](#common-bundle-pricing-mistakes)
12. [Related Free Interactive Tools & Guides](#related-free-interactive-tools--guides)
13. [Assumptions & Disclaimer](#assumptions--disclaimer)
14. [License](#license)

---

## Why Sub-$20 Single SKUs Lose Margin

On marketplace channels like TikTok Shop, fulfillment behaves like a **quasi-fixed cost per parcel** rather than a flat percentage of revenue. Shipping a single $12 lightweight item often costs nearly as much in base label and pick/pack handling as shipping two or three units in the same mailer.

That fixed-cost floor creates **shipping drag**:

- On a **$12.00 single order** with $4.75 shipping, shipping alone consumes **39.6% of gross revenue** before product cost, referral fees, affiliate commissions, refunds, or ads.
- On a **$22.00 2-pack** with $5.25 shared shipping, shipping drops to **23.9% of gross revenue** — freeing **15.7 percentage points** of revenue structure to fund a customer discount, higher creator commissions, and paid acquisition.

For a practical walkthrough focused specifically on sub-$20 catalog structures, see [Sub-$20 TikTok Shop Bundle Strategy](https://tallytok.com/blog/bundling-strategy-sub-20-skus.html).

---

## Core Formulas (US & UK)

All dollar and percentage figures in this repository use transparent, reproducible contribution-margin equations (before fixed overhead and paid ads).

### Variable Definitions

- `n` = units in bundle (`1`, `2`, `3`, `4`, ...)
- `P_1` = single-unit retail price
- `d` = bundle discount as a decimal (e.g., `0.10` for 10% off)
- `P_b = n * P_1 * (1 - d)` = gross customer-paid bundle price
- `c` = landed unit COGS (ex-VAT for UK VAT-registered sellers)
- `S_n` = total parcel shipping cost for `n` units
- `K_n` = total packaging, insert, and kitting cost for `n` units
- `r` = platform referral / commission fee rate (illustrative baseline: `0.06` US, `0.09` UK)
- `a` = creator / affiliate commission rate
- `m` = seller-funded promo / voucher share
- `q` = refund / return allowance buffer

### US Model (Contribution Profit Before Ads)

```text
Gross Revenue (P_b) = n * P_1 * (1 - d)
Variable Fees       = P_b * (r + a + m + q)
Fixed Order Costs   = (n * c) + S_n + K_n

Contribution Profit = P_b - Fixed Order Costs - Variable Fees
Margin %            = (Contribution Profit / P_b) * 100
```

### UK VAT-Registered Model (20% Standard Output VAT)

```text
Gross Price (VAT-inc) = n * P_1 * (1 - d)
Output VAT (20%)      = Gross Price - (Gross Price / 1.20)
Net Revenue (ex-VAT)  = Gross Price - Output VAT

Commission & Aff Fees = Gross Price * (r + a + m)
Refund Buffer         = Net Revenue * q
Fixed Order Costs     = (n * c_ex_vat) + S_n_ex_vat + K_n_ex_vat

Contribution Profit   = Net Revenue - Fixed Order Costs - Commission & Aff Fees - Refund Buffer
Margin % (on Gross)   = (Contribution Profit / Gross Price) * 100
Margin % (on Net)     = (Contribution Profit / Net Revenue) * 100
```

*Note: For UK sellers **below the VAT registration threshold**, set `Output VAT = 0`, so `Net Revenue = Gross Price`, and apply the refund buffer on gross revenue.*

### Max Safe Discount Formula

To find the **lowest bundle price** that earns at least the same **total profit per unit** as selling `n` single orders separately (`n * pi_1`):

```text
v_sum = r + a + m + q
Min Bundle Price (same $/unit) = (n * pi_1 + n * c + S_n + K_n) / (1 - v_sum)
Max Safe Discount %            = (1 - Min Bundle Price / (n * P_1)) * 100
```

To match at least the same **profit per order** as a single 1x shipment (`pi_1`):

```text
Min Bundle Price (same $/order) = (pi_1 + n * c + S_n + K_n) / (1 - v_sum)
```

*(Note: matching $/order only protects single-order cash flow; matching $/unit protects catalog margin when customers substitute bundles for multiple separate purchases.)*

### Break-Even ROAS & Max CPA

```text
Max Allowable CPA (before loss) = Contribution Profit
Break-Even ROAS (Gross basis)   = P_b / Contribution Profit
```

---

## Worked Case Studies

All tables below are computed directly by [`bundle_economics.py`](./bundle_economics.py) and rounded to two decimal places.

### Worked Case Study 1: US $12 SKU (1x to 4-Pack)

**Illustrative baseline assumptions:**
- Single-item price (`P_1`): **$12.00**
- Landed unit COGS (`c`): **$3.20**
- Platform referral fee (`r`): **6.0%**
- Creator affiliate commission (`a`): **10.0%**
- Refund allowance (`q`): **2.0%**
- Seller-funded promo (`m`): **0.0%**

| Tier | Discount | Customer Saves | Bundle Price | COGS | Shipping | Ship % of Price | Pack/Kit | Ref (6%) | Aff (10%) | Refund (2%) | Net Profit | Margin % | Profit / Unit | vs. 1x Order | BE ROAS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **1x Single** | 0.00% | $0.00 | $12.00 | $3.20 | $4.75 | 39.6% | $0.35 | $0.72 | $1.20 | $0.24 | **$1.54** | 12.83% | $1.54 | 1.00x | 7.79x |
| **2-Pack** | 8.33% | $2.00 | $22.00 | $6.40 | $5.25 | 23.9% | $0.50 | $1.32 | $2.20 | $0.44 | **$5.89** | 26.77% | $2.94* | 3.82x | 3.74x |
| **3-Pack** | 12.50% | $4.50 | $31.50 | $9.60 | $5.95 | 18.9% | $0.65 | $1.89 | $3.15 | $0.63 | **$9.63** | 30.57% | $3.21 | 6.25x | 3.27x |
| **4-Pack** | 15.00% | $7.20 | $40.80 | $12.80 | $6.70 | 16.4% | $0.80 | $2.45 | $4.08 | $0.82 | **$13.15** | 32.23% | $3.29 | 8.54x | 3.10x |

*\*Exact `$5.89 / 2 = $2.945`, shown rounded-half-to-even (`$2.94`) by Python.*

**Parcel savings unlocked vs. shipping the same units separately ($4.75 ship + $0.35 pack per order):**
- **2-Pack:** saves **$4.25** in shipping + **$0.20** in packaging = **$4.45** saved per order.
- **3-Pack:** saves **$8.30** in shipping + **$0.40** in packaging = **$8.70** saved per order.
- **4-Pack:** saves **$12.30** in shipping + **$0.60** in packaging = **$12.90** saved per order.

Notice how the **2-pack captures the largest jump in margin** (+13.94 percentage points, from 12.83% to 26.77%). Moving from 3-pack to 4-pack still adds dollars ($9.63 → $13.15), but with diminishing margin gains (+1.66 percentage points).

---

## Discount Cliff Analysis (Max Safe Bundle Discount)

Over-discounting wipes out shared-shipping gains faster than most sellers expect. Below is the exact profit curve for the same **$12.00 US SKU** across bundle discounts from 0% to 30%.

### 2-Pack Discount Curve (List: $24.00, Ship: $5.25, Pack: $0.50)

*Reference baseline: selling 2 separate single orders earns **$3.08** total (`2 × $1.54`).*

| Discount | Bundle Price | Profit | Margin % | Profit / Unit | Delta vs. 2x Single Orders | BE ROAS |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0% | $24.00 | $7.53 | 31.38% | $3.77 | +$4.45 | 3.19x |
| 5% | $22.80 | $6.54 | 28.68% | $3.27 | +$3.46 | 3.49x |
| 10% | $21.60 | $5.56 | 25.74% | $2.78 | +$2.48 | 3.88x |
| 15% | $20.40 | $4.58 | 22.45% | $2.29 | +$1.50 | 4.45x |
| 20% | $19.20 | $3.60 | 18.75% | $1.80 | +$0.52 | 5.33x |
| **25%** | **$18.00** | **$2.61** | **14.50%** | **$1.30** | **-$0.47** | **6.90x** |
| **30%** | **$16.80** | **$1.62** | **9.64%** | **$0.81** | **-$1.46** | **10.37x** |

- **Exact unit-profit break-even (2-Pack):** **$18.57** minimum price (**22.61%** maximum discount). Anything past 22.6% off makes less profit per unit than selling single orders.

### 3-Pack Discount Curve (List: $36.00, Ship: $5.95, Pack: $0.65)

*Reference baseline: selling 3 separate single orders earns **$4.62** total (`3 × $1.54`).*

| Discount | Bundle Price | Profit | Margin % | Profit / Unit | Delta vs. 3x Single Orders | BE ROAS |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0% | $36.00 | $13.32 | 37.00% | $4.44 | +$8.70 | 2.70x |
| 5% | $34.20 | $11.85 | 34.65% | $3.95 | +$7.23 | 2.89x |
| 10% | $32.40 | $10.37 | 32.01% | $3.46 | +$5.75 | 3.12x |
| 15% | $30.60 | $8.89 | 29.05% | $2.96 | +$4.27 | 3.44x |
| 20% | $28.80 | $7.41 | 25.73% | $2.47 | +$2.79 | 3.89x |
| 25% | $27.00 | $5.94 | 22.00% | $1.98 | +$1.32 | 4.55x |
| **30%** | **$25.20** | **$4.47** | **17.74%** | **$1.49** | **-$0.15** | **5.64x** |

- **Exact unit-profit break-even (3-Pack):** **$25.39** minimum price (**29.47%** maximum discount).
- **Exact unit-profit break-even (4-Pack):** **$32.27** minimum price (**32.77%** maximum discount).

---

## Cross-Price-Point Matrix ($10 to $25 SKUs)

Holding COGS constant at **26% of single retail price**, US referral fee at **6%**, affiliate at **10%**, refund buffer at **2%**, single shipping/pack at **$4.75 / $0.35**, and 2-pack shipping/pack at **$5.25 / $0.50**:

| Single SKU Price | Unit COGS (26%) | 1x Profit | 1x Margin | 1x BE ROAS | 2-Pack @ 10% Off | 2x Profit | 2x Margin | 2x BE ROAS |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **$10.00** | $2.60 | $0.50 | 5.00% | 20.00x | $18.00 | $3.81 | 21.17% | 4.72x |
| **$12.00** | $3.12 | $1.62 | 13.50% | 7.41x | $21.60 | $5.72 | 26.48% | 3.78x |
| **$15.00** | $3.90 | $3.30 | 22.00% | 4.55x | $27.00 | $8.59 | 31.81% | 3.14x |
| **$18.00** | $4.68 | $4.98 | 27.67% | 3.61x | $32.40 | $11.46 | 35.37% | 2.83x |
| **$20.00** | $5.20 | $6.10 | 30.50% | 3.28x | $36.00 | $13.37 | 37.14% | 2.69x |
| **$25.00** | $6.50 | $8.90 | 35.60% | 2.81x | $45.00 | $18.15 | 40.33% | 2.48x |

**Key takeaway:** Below **$15.00**, single-item orders leave almost no room for creator incentives or paid ads. A **$10.00 SKU** needs a **20.0x ROAS** just to break even on a single unit, while a 2-pack at 10% off drops that threshold to **4.72x**.

---

## Affiliate Commission Headroom

Creators generally prioritize products with competitive payouts. On the Case Study 1 US **$12.00 SKU** (6% referral fee, 2% refund buffer, $3.20 COGS, before paid ads):

| Tier | Selling Price | Max Affiliate % for 15% Net Margin | Max Payout ($ / order) | Break-Even Affiliate % (0% profit) |
| :--- | ---: | ---: | ---: | ---: |
| **1x Single** | $12.00 | **7.8%** | $0.94 | 22.8% |
| **2-Pack** | $22.00 | **21.8%** | $4.79 | 36.8% |
| **3-Pack** | $31.50 | **25.6%** | $8.05 | 40.6% |
| **4-Pack** | $40.80 | **27.2%** | $11.12 | 42.2% |

Moving a creator campaign from the single SKU to the **2-pack bundle** lifts both the sustainable rate (**7.8% → 21.8%**) and the actual dollar payout per converted order (**$0.94 → $4.79**) while keeping a 15% seller margin intact. Model custom payout tiers using the [TikTok Shop Affiliate Commission Calculator](https://tallytok.com/affiliate-commission-calculator.html).

---

### Worked Case Study 2: UK £14 SKU (VAT vs. Non-VAT)

**Illustrative baseline assumptions:**
- Single-item gross price: **£14.00** (VAT-inclusive for registered sellers)
- Landed unit COGS (ex-VAT): **£3.00**
- UK platform commission (`r`): **9.0%** (modeled on gross customer-paid price)
- Creator affiliate commission (`a`): **10.0%** (modeled on gross customer-paid price)
- Refund allowance (`q`): **2.0%** (modeled on net revenue)

#### UK VAT-Registered Seller (20% Output VAT)

| Tier | Disc. | Gross Price | Output VAT | Net Revenue | COGS | Ship | Pack | Comm (9%) | Aff (10%) | Refund (2%) | Profit | Margin (Gross / Net) | BE ROAS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **1x Single** | 0% | £14.00 | £2.33 | £11.67 | £3.00 | £3.20 | £0.30 | £1.26 | £1.40 | £0.23 | **£2.28** | 16.29% / 19.54% | 6.14x |
| **2-Pack** | 8% | £25.76 | £4.29 | £21.47 | £6.00 | £3.55 | £0.45 | £2.32 | £2.58 | £0.43 | **£6.14** | 23.84% / 28.60% | 4.20x |
| **3-Pack** | 12% | £36.96 | £6.16 | £30.80 | £9.00 | £4.10 | £0.60 | £3.33 | £3.70 | £0.62 | **£9.45** | 25.57% / 30.68% | 3.91x |

#### UK Non-VAT-Registered Seller (0% Output VAT)

| Tier | Disc. | Gross Price | COGS | Ship | Pack | Comm (9%) | Aff (10%) | Refund (2%) | Profit | Margin % | BE ROAS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **1x Single** | 0% | £14.00 | £3.00 | £3.20 | £0.30 | £1.26 | £1.40 | £0.28 | **£4.56** | 32.57% | 3.07x |
| **2-Pack** | 8% | £25.76 | £6.00 | £3.55 | £0.45 | £2.32 | £2.58 | £0.52 | **£10.34** | 40.14% | 2.49x |
| **3-Pack** | 12% | £36.96 | £9.00 | £4.10 | £0.60 | £3.33 | £3.70 | £0.74 | **£15.49** | 41.91% | 2.39x |

*Note: UK VAT-registered sellers must not confuse gross customer price with recognized net revenue — 1/6th of VAT-inclusive sales goes to HMRC as Output VAT (subject to applicable input VAT credits on eligible business costs).* For interactive VAT-on/VAT-off switching, use the [UK TikTok Shop Profit & 20% VAT Calculator](https://tallytok.com/uk-tiktok-shop-profit-calculator.html).

---

## Impact on GMV Max Break-Even ROAS & Max CPA

Paid campaigns such as GMV Max evaluate total order revenue against ad spend. Because bundling lifts **contribution profit per order** faster than it lifts order revenue, your required ROAS drops sharply:

- **1x Single ($12.00):** Max CPA = **$1.54** → Break-Even ROAS = **7.79x** (hard to scale profitably with paid ads).
- **2-Pack ($22.00):** Max CPA = **$5.89** → Break-Even ROAS = **3.74x** (more than halves the required efficiency).
- **3-Pack ($31.50):** Max CPA = **$9.63** → Break-Even ROAS = **3.27x**.
- **4-Pack ($40.80):** Max CPA = **$13.15** → Break-Even ROAS = **3.10x**.

If you want to layer target ad ROI and campaign-level fees on top of these numbers, run the [TikTok Shop Break-Even ROAS Calculator](https://tallytok.com/roas-calculator.html).

---

## Quickstart: Run the Python Model

No third-party packages are required — only Python 3.8+.

```bash
git clone [https://github.com/tallytok/tiktok-shop-bundle-economics.git](https://github.com/tallytok/tiktok-shop-bundle-economics.git)
cd tiktok-shop-bundle-economics
python3 bundle_economics.py
```

### Expected Output

```text
=== US Sub-$20 Example ($12 SKU, 6% Ref, 10% Aff, 2% Refund Buffer) ===
Tier            Price  Ship%  Fees+Ref   Profit  Margin%   $/Unit  BE ROAS
--------------------------------------------------------------------------
1x Single    $  12.00  39.6% $    2.16 $   1.54   12.83% $   1.54    7.79x
2-Pack       $  22.00  23.9% $    3.96 $   5.89   26.77% $   2.94    3.74x
3-Pack       $  31.50  18.9% $    5.67 $   9.63   30.57% $   3.21    3.27x
4-Pack       $  40.80  16.4% $    7.35 $  13.15   32.23% $   3.29    3.10x

=== Max Safe Discount Check (preserving $1.54/unit profit) ===
2-Pack -> Min Price: $18.57 | Max Discount: 22.61%
3-Pack -> Min Price: $25.39 | Max Discount: 29.47%
4-Pack -> Min Price: $32.27 | Max Discount: 32.77%

=== UK VAT-Registered Example (£14 SKU, 9% Comm, 10% Aff, 20% Output VAT) ===
Tier            Price  Ship%  Fees+Ref   Profit  Margin%   $/Unit  BE ROAS
--------------------------------------------------------------------------
1x Single    £  14.00  22.9% £    2.89 £   2.28   16.29% £   2.28    6.14x
2-Pack       £  25.76  13.8% £    5.33 £   6.14   23.84% £   3.07    4.20x
3-Pack       £  36.96  11.1% £    7.65 £   9.45   25.57% £   3.15    3.91x
```

Edit `us_tiers` or `uk_tiers` inside `bundle_economics.py` (or keep a copy of [`data/sample_tiers.csv`](./data/sample_tiers.csv)) to test your own landed COGS, weight-tier shipping quotes, creator commission rates, and co-funded promotions.

---

## Operational Bundling Checklist

1. **Test dimensional weight before locking shipping savings:** Going from 1x to 3x or 4x can cross carrier weight or box-size tiers (especially at 1 lb / 16 oz in the US or large-letter-to-small-parcel limits in the UK). Verify real packed weight on a scale.
2. **Default to the 2-pack or 3-pack on high-converting listings:** Offer a 1x option for trial buyers, a 2-pack labeled as the value tier, and a 3-pack only where unit consumption makes multi-pack purchase natural.
3. **Decide between pre-kitted FBT vs. virtual bundles:** Pre-kitting saves pick/pack fees on replenishment SKUs; virtual/multi-variant listings keep inventory flexible while validating demand.
4. **Audit promo stacking:** Confirm whether a seller-funded bundle discount stacks with flash sales, platform-co-funded Smart Promotions, or creator-exclusive vouchers before enabling both.
5. **Define partial-return handling:** Make sure return policies clearly address damaged/opened multi-packs so a single returned unit does not wipe out bundle economics.
6. **Verify full listing readiness before driving traffic:** Walk through the [TikTok Shop Product Listing Launch Checklist](https://tallytok.com/seller-checklist.html) before launching bundle SKUs to affiliates or GMV Max.

---

## Common Bundle Pricing Mistakes

- **Copying "Buy 2 Get 25% Off" without checking the discount cliff:** On sub-$20 SKUs, flat 25–30% discounts frequently reduce total profit per unit below single-item sales.
- **Assuming shipping stays identical:** Even a lightweight $0.50–$1.20 postage bump per added unit matters on low-dollar packs; always enter real `S_n` rates per pack size.
- **Ignoring affiliate stacking on top of bundle discounts:** A 15% discount *plus* a 20% creator commission removes 35% of gross revenue structure instantly.
- **Forgetting UK 20% output VAT:** Pricing UK bundles off gross VAT-inclusive margins overstates real profit by up to ~16.7% of gross revenue.
- **Judging bundles on single-order revenue instead of contribution margin:** Higher AOV only helps paid ads if contribution margin per order increases.

---

## Related Free Interactive Tools & Guides

No-login browser tools maintained at [tallytok.com](https://tallytok.com):

| Resource | Best Used For |
| :--- | :--- |
| [Bundle Pricing Calculator (US & UK)](https://tallytok.com/bundle-pricing.html) | Multi-pack & bundle pricing after referral fees, affiliate commission, shipping & promos |
| [Sub-$20 Bundle Strategy Guide](https://tallytok.com/blog/bundling-strategy-sub-20-skus.html) | Practical unit-economics playbook for lifting AOV on low-ticket SKUs |
| [US TikTok Shop Profit & Fee Calculator](https://tallytok.com/us-tiktok-shop-profit-calculator.html) | US per-order profit modeling with 6% referral fee, FBT shipping, Smart Promotion & ad CPA |
| [UK TikTok Shop Profit & 20% VAT Calculator](https://tallytok.com/uk-tiktok-shop-profit-calculator.html) | UK VAT-registered & non-VAT net profit calculation with 9% commission & FBT rates |
| [Affiliate Commission Calculator](https://tallytok.com/affiliate-commission-calculator.html) | Creator payouts, net seller profit & break-even affiliate commission caps |
| [Break-Even ROAS Calculator (GMV Max)](https://tallytok.com/roas-calculator.html) | Break-even ROAS & max CPA thresholds for TikTok Shop ads |
| [TikTok Shop Fees Guide (2026–2027)](https://tallytok.com/fee-guide.html) | Complete US, UK, refund, FBT & VAT fee reference breakdown |
| [Product Listing Launch Checklist](https://tallytok.com/seller-checklist.html) | Pre-launch margin, conversion & listing QA checklist |

---

## Assumptions & Disclaimer

- Fee percentages (`6%` US referral fee, `9%` UK commission, `20%` UK standard VAT), shipping tiers, packaging adders, and refund buffers used in this repository are **illustrative baseline modeling assumptions** for educational and analytical comparison.
- Marketplace fee structures, category-specific referral rates, FBT fulfillment rate cards, and tax treatments can change by region and seller status. Always verify active fee schedules inside TikTok Shop Seller Center and confirm tax handling with a qualified accountant.
- This repository is an independent open-source resource by TallyTok and is not affiliated with or endorsed by TikTok or ByteDance.

---

## License

Released under the [MIT License](./LICENSE).
