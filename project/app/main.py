import redis
import settings
redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    decode_responses=True,
    username=settings.REDIS_USERNAME,
    password=settings.REDIS_PASSWORD,
)
redis_client.set("shop:name", "My Online Shop")
redis_client.set("shop:status", "active", ex=60)
print("shop:name:", redis_client.get("shop:name"))
print("shop:status:", redis_client.get("shop:status"))
redis_client.lpush("shop:products", "Laptop")
redis_client.lpush("shop:products", "Phone")
redis_client.rpush("shop:products", "Headphones")
print("shop:products:", redis_client.lrange("shop:products", start=0, end=-1))
redis_client.expire("shop:products", 300)
laptop_data = {
    "name": "Laptop",
    "price": 35000,
    "quantity": 5,
}
redis_client.hset("product:laptop", mapping=laptop_data)
redis_client.hset("product:laptop", mapping={"price": 37000})
print("HGETALL:", redis_client.hgetall("product:laptop"))
print("HGET price:", redis_client.hget("product:laptop", "price"))
redis_client.set("shop:visitors", 0)
for i in range(5):
    redis_client.incr("shop:visitors", 1)
redis_client.incrby("shop:visitors", 100)
print("shop:visitors:", redis_client.get("shop:visitors"))
redis_client.delete("shop:status", "shop:products")