#!/usr/bin/env python3
"""
Module that lists all the documents of a MongoDB collection.
"""


def list_all(mongo_collection):
    """
    Return a list of all documents in the collection, empty if there are none.
    """
    return list(mongo_collection.find())
