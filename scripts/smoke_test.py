"""Run inside the Compose network with make smoke-test."""

import json
import time
import uuid
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def request(url, **payload):
    body = json.dumps(payload).encode() if payload else None
    # Django accepts localhost as the Host header in development.
    headers = {"Host": "localhost", "Content-Type": "application/json"}
    with urlopen(Request(url, data=body, headers=headers), timeout=10) as response:
        return json.load(response)


def wait_for(url, field, expected):
    deadline = time.monotonic() + 45
    while True:
        try:
            actual = request(url)[field]
            if actual == expected:
                print(f"OK {url} → {field} = {actual}")
                return
        except HTTPError as error:
            if error.code != 404:
                raise
            actual = "HTTP 404"
        if time.monotonic() >= deadline:
            raise TimeoutError(f"{url}: expected {field}={expected}, got {actual}")
        time.sleep(1)


users = "http://user:8001/api/v1/users/"
products = "http://product:8003/products/"
orders = "http://order:8000/orders/"
reviews = "http://review:8080/reviews"
name = "demo" + uuid.uuid4().hex[:12]
uid = request(users, username=name, email=f"{name}@example.com", password="demo-only")["id"]
wait_for(f"http://review:8080/users/{uid}/username", "username", name)

pid = request(products, title="Demo", seller_id=uid, category_id=1,
              price="12.50", quantity=5)["product_id"]
oid = request(orders, product_id=pid, buyer_id=uid, quantity=2, status="pending")["order_id"]
wait_for(f"{orders}{oid}", "total_price", 25)
wait_for(f"{products}{pid}/", "quantity", 3)

rid = request(reviews, user_id=uid, product_id=pid, rating=5, comment=name)["review_id"]
wait_for(f"{reviews}/{rid}", "comment", name)
wait_for(f"{users}{uid}/review_count", "review_count", 1)
