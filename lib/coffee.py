#!/usr/bin/env python3


class Coffee:
    """A coffee sold in the bookstore's cafe."""

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        self._size = None       # stays None if the value passed in is invalid
        self.size = size        # goes through the setter below, which validates it
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in self.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Leave a tip: say thanks and add 1 to the price."""
        # \u2019 is the curly apostrophe (the one in here's) that the lab's tests expect.
        print("This coffee is great, here\u2019s a tip!")
        self.price += 1
