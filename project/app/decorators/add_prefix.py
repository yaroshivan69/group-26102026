from functools import wraps

def add_prefix(prefix: str):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            result = function(*args, **kwargs)
            return f"{prefix}{result}"
        return wrapper
    return decorator

@add_prefix("[INFO]")
def get_message():
    return "Application started"

print(get_message())
