#!/usr/bin/env python3
"""
Module that displays statistics about Nginx logs stored in MongoDB.
"""
from pymongo import MongoClient


def log_stats():
    """
    Print the number of logs, of each HTTP method and of status checks.
    """
    client = MongoClient("mongodb://127.0.0.1:27017")
    logs = client.logs.nginx

    print("{} logs".format(logs.count_documents({})))
    print("Methods:")
    for method in ["GET", "POST", "PUT", "PATCH", "DELETE"]:
        total = logs.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, total))

    checks = logs.count_documents({"method": "GET", "path": "/status"})
    print("{} status check".format(checks))


if __name__ == "__main__":
    log_stats()
