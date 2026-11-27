"""Two-page example of a catalog monitor waiting for visible product IDs."""

import logging
import unittest


logger = logging.getLogger("catalog_monitor")


def refresh_catalog(page, last_good, max_reads=3):
    first_page = page.read_product_ids()
    page.click_next()
    for _ in range(max_reads):
        next_page = page.read_product_ids()
        if next_page and next_page != first_page:
            return first_page + next_page

    logger.warning("Page 2 product IDs did not advance after %d reads", max_reads)
    return last_good


class CatalogPage:
    """Model the visible rows independently of the Next button."""

    def __init__(self, first_page, reads_after_next):
        self.visible_ids = first_page
        self.reads_after_next = iter(reads_after_next)
        self.clicks = 0
        self.polls = 0

    def click_next(self):
        self.clicks += 1

    def read_product_ids(self):
        if self.clicks:
            self.polls += 1
            self.visible_ids = next(self.reads_after_next, self.visible_ids)
        return self.visible_ids


class DelayedPaginationTests(unittest.TestCase):
    def test_waits_for_new_ids_after_a_single_click(self):
        first_page = ("item-1", "item-2")
        second_page = ("item-3",)
        page = CatalogPage(first_page, reads_after_next=[first_page, first_page, second_page])

        result = refresh_catalog(page, last_good=("previous-item",))

        self.assertEqual(result, ("item-1", "item-2", "item-3"))
        self.assertEqual(page.clicks, 1)
        self.assertEqual(page.polls, 3)

    def test_records_why_stalled_page_kept_the_last_good_catalog(self):
        last_good = ("item-1", "item-2", "item-3")
        page = CatalogPage(first_page=("item-1", "item-2"), reads_after_next=[])

        with self.assertLogs(logger, level="WARNING") as captured:
            result = refresh_catalog(page, last_good)

        self.assertEqual(result, last_good)
        self.assertEqual(
            captured.records[0].getMessage(),
            "Page 2 product IDs did not advance after 3 reads",
        )
        self.assertEqual(page.clicks, 1)
        self.assertEqual(page.polls, 3)
