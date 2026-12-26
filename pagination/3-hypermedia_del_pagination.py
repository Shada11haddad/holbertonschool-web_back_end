#!/usr/bin/env python3
"""
Deletion-resilient hypermedia pagination
"""
import csv
from typing import Any, Dict, List, Optional


class Server:
    """Server class to paginate a database of popular baby names.
    """
    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server with empty dataset caches.
        """
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Return the dataset rows, reading the file only once.
        """
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Return the dataset indexed by sorting position, starting at 0.
        """
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(self, index: Optional[int] = None,
                        page_size: int = 10) -> Dict[str, Any]:
        """Return a page starting at index, skipping any deleted rows, along
        with the index to use to query the next page.
        """
        if index is None:
            index = 0

        rows = self.indexed_dataset()
        last_index = max(rows)
        assert isinstance(index, int) and 0 <= index <= last_index
        assert isinstance(page_size, int) and page_size > 0

        data = []
        next_index = None
        for i in range(index, last_index + 1):
            if i not in rows:
                continue
            if len(data) == page_size:
                next_index = i
                break
            data.append(rows[i])

        return {
            'index': index,
            'data': data,
            'page_size': len(data),
            'next_index': next_index
        }
