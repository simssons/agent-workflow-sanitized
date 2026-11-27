# Agent Context & Regression Example (Sanitized)

I maintain a product comparison service across two repositories. `shop3` collects product data, normalizes specifications, and calculates scores. `gdon` uses that data on product detail and comparison pages. Start with [AGENTS.md](AGENTS.md) to see where a change belongs and which existing helper to use.

## Files

- [AGENTS.md](AGENTS.md) collects selected ownership rules, cross-repo parser checks, and shared helpers such as `getProductDisplaySpecs`.
- [CLAUDE.md](CLAUDE.md) is a Git symlink to the same instructions.
- [Pipeline validator](.claude/agents/validation/pipeline-validator.md) shows how the verification agent checks the data pipeline and the pages that display its output. Paths in the instructions refer to the two service repositories.
- [Delayed pagination regression](examples/test_delayed_pagination.py) is a standalone adaptation of a catalog-monitor test. After a successful click on Next, the fixture returns the previous page's product IDs twice before showing the new ones. A second case keeps returning the old IDs and checks that the monitor logs the reason and preserves the last good catalog.

## Run the regression example

From the repository root, run these two tests with Python 3 and its standard library.

```bash
python3 -m unittest examples/test_delayed_pagination.py
```
