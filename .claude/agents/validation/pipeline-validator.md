---
name: pipeline-validator
description: Validate product pipeline output and check how the affected category renders on the frontend.
tools: Read, Bash, WebFetch
---

# Validate a category change

Run this workflow from the shop3 and gdon service repositories.

1. Run `python3 postprocess/validate.py --all --json` in shop3. Record the exit code and the affected category's failures and warnings. For each warning, identify the field or product and the follow-up it needs.
2. Use the configured category and product slugs to find the affected frontend pages. Check the category overview, ranking, and comparison picks. Open three product detail pages and confirm that the expected specification values render.
3. If the change touches search metadata, check the sitemap entry and inspect the product page's structured data. Compare its values with the fields shown to a visitor.
4. Report which checks ran, what they returned, and any failure that remains. An HTTP 200 is only the first check on a product page. Record a rendered product or specification as evidence.
