import os
import redis
from flask import Flask


app = Flask(__name__)
cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
    decode_responses=True
)

cache.delete("hits")

LIMIT = 10
WINDOW = 60

@app.route("/")
def hello():
    count = cache.incr("hits")
    if count == 1:
        cache.expire("hits", WINDOW)
    
    ttl = cache.ttl("hits")

    if count > LIMIT:
        return f"Please try again afters {ttl} seconds.\n"
    
    return f"Hello from Docker! I have been seen {count} time(s).\n"

