#!/usr/bin/env python3


class Book:
    """A book that can be read online, one page at a time."""

    def __init__(self, title, page_count):
        self.title = title
        self._page_count = None         # stays None if the value passed in is invalid
        self.page_count = page_count    # goes through the setter below, which validates it

    @property
    def page_count(self):
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        # bool is a subclass of int in Python, so rule it out explicitly.
        if isinstance(value, int) and not isinstance(value, bool):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Turn to the next page."""
        print("Flipping the page...wow, you read fast!")
