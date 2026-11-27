# Product data and frontend ownership

Use these paths to trace a product change across the two service repositories.

| When changing | Start in | Check the consumer |
| --- | --- | --- |
| Which source products belong to a category | `shop3/crawler/ec2/configs/{slug}.json` | Verify the resulting category list. |
| How source specs are normalized | `shop3/postprocess/{category}/specs.json` | If a field name, type, or shape changes, inspect the category's `2_spec-parser.ts` in `gdon/src/lib/quiz/`. |
| How product scores are calculated | `shop3/postprocess/calculate_scores.py` | Check the resulting values on the gdon ranking page. |
| Which product facts appear on a detail page, in a comparison, or in structured data | `gdon/src/lib/config/product-spec-fields.ts` | Inspect the existing registry helper and its caller before adding a field. |

For example, if a specification appears on the product page but is missing from its structured data, start in gdon. The product page uses `getProductDisplaySpecs`. The JSON-LD builder uses `getProductJsonLdProperties` from the same module. Trace the missing field through those two helpers before changing the collector or adding a second mapping.

For changes spanning both repositories, check one product from its normalized fields through to the rendered page. The [pipeline validator](.claude/agents/validation/pipeline-validator.md) describes the evidence to collect.
