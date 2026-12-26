#!/usr/bin/env python3
"""
Module that finds the schools teaching a specific topic.
"""


def schools_by_topic(mongo_collection, topic):
    """
    Return the list of schools that have the topic in their topics list.
    """
    return list(mongo_collection.find({"topics": topic}))
