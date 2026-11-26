# Exclusive Does Not Always Mean Expensive

## Sephora exclusivity and the price of 50 mL moisturizers

Krystal Rose Uduma | CS 82A | November 26, 2026

**Question:** Among comparable 50 mL moisturizers in this dataset, how do listed prices differ between Sephora-exclusive and nonexclusive products?

**Main finding:** The 56 exclusive listings average $42.62, compared with $87.94 for 190 nonexclusive listings. That is an observed difference of $45.32, with exclusive products priced lower. However, comparisons within shared brands do not show a consistent exclusive discount. The overall result describes this catalog selection; it does not show that exclusivity causes lower prices.

## Why this question matters

An exclusive label can sound premium, but price positioning needs evidence. I wanted to see whether that expectation holds for a comparable set of beauty products. This is a product-listing comparison, not a study of sales, profitability, product quality, or clinical effectiveness.

## Data source, license, and unit of analysis

Nady Inky's [Sephora Products and Skincare Reviews](https://www.kaggle.com/datasets/nadyinky/sephora-products-and-skincare-reviews), version 2, contains 8,494 product rows and 27 columns in product_info.csv. Kaggle lists a last-update date of August 2, 2023. I downloaded the file on November 26, 2026. Treat it as a historical snapshot, not current pricing.

The uploader lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This report credits the creator, links the source and license, and identifies changes: filtering, derived fields, summaries, and charts. The raw CSV is preserved in data/raw. Only product information is used, without individual reviews or reviewer identifiers. The dataset is not an endorsement by Sephora or its brands.

One row is one product ID. The analysis uses price_usd as the listed USD price and sephora_exclusive as the recorded 0/1 flag. I use the listed size field to select 50 mL products. I do not combine child variants into new observations or substitute sale prices. See [the data dictionary](DATA_DICTIONARY.md).

## Cleaning and comparable groups

I selected Skincare / Moisturizers / Moisturizers across the three category fields. The broader secondary category also contains oils and mists, so using the narrower category makes the comparison more focused. I then selected explicit 50 mL sizes, removed refill-only packages, and excluded one listing labeled Mini despite its 50 mL size. Refillable jars remain if they are not labeled as a refill-only size.

| Step | Before | Removed | Remaining |
| --- | --- | --- | --- |
| Comparable category | 8494 | 8108 | 386 |
| Valid price and flag | 386 | 0 | 386 |
| Explicit 50 mL | 386 | 136 | 250 |
| Standard package | 250 | 3 | 247 |
| Not labeled Mini | 247 | 1 | 246 |

These sequential exclusions sum to 8,248 rows, leaving 246. Most exclusions define the study's scope rather than fix errors. Product IDs are complete and unique; no duplicate rows were removed. All category-selected prices and exclusivity flags were valid. No price imputation or price-outlier deletion was needed. Missing ratings remain because the question does not use ratings. Size strings were parsed for an explicit mL value without converting ambiguous ounces. The complete reasons appear in [the cleaning log](results/cleaning_log.csv), and [the category audit](results/category_scope_audit.csv) identifies included and excluded product IDs.

Matching labeled volume improves comparability, but ingredients, formula, SPF, and brand still vary. The product-level price and size fields are accepted as paired source fields rather than independently reverified against each historical variant.

## Findings

### 1. There are enough listings in both groups

![Counts of nonexclusive and exclusive 50 mL moisturizers](figures/01_group_counts.png)

There are 190 nonexclusive listings from 60 brands and 56 exclusive listings from 28 brands. These are usable group sizes for descriptive analysis and an approximate two-group test. Unequal sizes are acceptable, but they do not fix catalog selection bias or dependence within brands.

### 2. Nonexclusive prices are higher and more spread out

![Price distributions with each product shown](figures/02_price_distribution.png)

| Group | Products | Mean | Median | Standard deviation | Range |
| --- | --- | --- | --- | --- | --- |
| Nonexclusive | 190 | $87.94 | $69.00 | $60.99 | $24.00-$360.00 |
| Sephora-exclusive | 56 | $42.62 | $41.00 | $20.95 | $7.99-$120.00 |

Each dot is a product. Boxes show the middle half of prices and their median; whiskers use the usual 1.5-times-IQR rule. All prices are shown. Nonexclusive products have a longer upper tail. Their median is also higher, so the overall direction is not only a difference in means.

### 3. The observed mean gap is about $45

![Mean prices with 95 percent model-based intervals](figures/03_mean_price_intervals.png)

I used a two-sided Welch's t-test at alpha = 0.05 because the groups have different sizes and variation. H0 states that the underlying mean listed prices are equal; H1 states that they differ. The difference is defined as exclusive minus nonexclusive.

- Observed mean difference: **-$45.32**, or **51.5% below** the nonexclusive mean.
- Model-based 95% confidence interval for the difference: **-$55.64 to -$35.01**.
- Welch t = **-8.6556**, degrees of freedom = **239.0098**, p = **7.36 x 10^-16**.

Under independent-product assumptions, the result is evidence against equal means. The p-value is not the probability that the null hypothesis is true. It does not prove that exclusivity causes a price change. The chart shows separate intervals for each group mean; the difference interval above was calculated directly with Welch's method.

The price gap is substantial relative to these product prices. However, this file is not a random sample and multiple products share brands. The confidence interval and p-value are approximate model-based classroom results, not a reliable population-wide uncertainty statement. The descriptive difference in this fixed catalog does not itself require a significance test. See [SciPy's method documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html).

## Checks that qualify the result

**Package-size scope:** Across all 386 listings in the same narrow moisturizer category, exclusive products still have a lower mean: $46.63 versus $87.45. This check keeps other sizes and Mini/refill listings, so it is less comparable. It shows the direction is not solely created by the 50 mL restriction.

**Brand composition:** Ten brands have products in both primary-analysis groups. Giving each of those brands equal weight, the mean within-brand difference is **+$3.38**, with mixed individual differences and small counts for some brands. For example, the direction differs between FaceGym and Tatcha. This smaller comparison changes both the population and weighting; it is not a fully adjusted causal estimate. Still, it cautions against applying the overall negative gap to every brand. See [the full shared-brand table](results/shared_brand_check.csv).

Both checks are descriptive and exploratory. I report the result that complicates the headline rather than searching for additional significant tests.

## What I would tell a marketing team

In this catalog selection, Sephora exclusivity does not signal a higher average price. I would compare exclusives with similar products inside the same brand and formulation before using exclusivity to justify a premium-price message. I would not recommend changing prices based only on this label. Demand, margins, sales, and campaign exposure are missing, so this analysis cannot establish a profitable pricing strategy.

## Limitations and ethics

The data are historical and cover one retailer. Category and size filters leave out products that might behave differently. Products share brands, and formulas, ingredients, SPF, and variants are not matched. The recorded exclusivity flag does not establish permanent exclusivity across all countries or channels. The study is observational and does not represent a randomized experiment or all beauty consumers. No personal customer information is needed or published. High prices are retained rather than removed to improve a result. Three charts use labeled USD/count axes, readable scales, and zero baselines.

## How to run

Use Python 3.12 and install the versions listed in requirements.txt in a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_analysis.py
```

The command executes exclusivity_pricing.ipynb from a fresh kernel, refreshing the notebook outputs, processed CSV, figures, and tables. It does not download new data or publish anything. You can also open the notebook in Jupyter or VS Code and run all cells. Keep data/raw/product_info.csv in the repository. The notebook includes a SHA-256 checksum of the input; see data/raw/SOURCE.md. PDF exports are saved snapshots and must be re-exported if the analysis changes.

## Repository contents

- exclusivity_pricing.ipynb: code, outputs, and interpretation.
- data/raw: original CSV and attribution/checksum.
- data/processed: filtered 246-row analysis table.
- figures: the three report charts.
- results: cleaning log, statistics, and scope/brand checks.
- DATA_DICTIONARY.md, requirements.txt, and run_analysis.py: definitions and reproducibility.

No predictive model is included; it is optional and unnecessary for this comparison.
