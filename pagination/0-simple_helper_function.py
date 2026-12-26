#!/usr/bin/env python3
"""
Module providing a helper function that computes pagination indexes.
"""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """
    Return the start index (inclusive) and end index (exclusive) of the
    items to display for a 1-indexed page containing page_size items.
    """
    start = (page - 1) * page_size
    return (start, start + page_size)
