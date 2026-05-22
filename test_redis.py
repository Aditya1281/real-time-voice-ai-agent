import redis

client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

client.set("test", "hello")

print(client.get("test"))