# Data dictionary

One row represents one product listing, not one customer or transaction.

| Field | Meaning and use |
| --- | --- |
| product_id | Source product identifier; kept as text, checked for duplicates. |
| product_name | Source listing name; used to flag Mini labels. |
| brand_name | Brand; used for the shared-brand check. |
| primary_category | Must equal Skincare. |
| secondary_category | Must equal Moisturizers. |
| tertiary_category | Must equal Moisturizers, excluding other secondary subtypes. |
| price_usd | Listed product price in USD; primary outcome, not sale price or unit revenue. |
| sephora_exclusive | Source label: 1 exclusive, 0 nonexclusive; not independently audited. |
| size | Source package-size string. |
| volume_ml | Derived numeric explicit mL value extracted from size; analysis requires 50. |
| group | Derived readable label from sephora_exclusive. |
| rating, reviews | Source product-level average rating and review count; not used to filter this price analysis. |

Other raw columns are preserved for provenance but are not used in the analysis. The scope audit's included column marks final selection. Cleaning-log Removed values are sequential, not overlapping reason counts. All monetary differences use exclusive minus nonexclusive unless stated otherwise.
