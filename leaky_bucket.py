import time


class LeakyBucket:
    def __init__(self, capacity, leak_rate):
        """
        :param capacity: Maximum items the bucket (queue) can hold.
        :param leak_rate: Number of items processed (leaked) per second.
        """
        self.capacity = capacity
        self.leak_rate = leak_rate
        self.current_size = 0
        self.last_leak_time = time.time()

    def _leak(self):
        """Remove items from the bucket based on time elapsed."""
        now = time.time()
        time_elapsed = now - self.last_leak_time

        # Calculate how many items should have leaked
        items_leaked = time_elapsed * self.leak_rate

        # Remove leaked items, but don't go below zero
        self.current_size = max(0, self.current_size - items_leaked)
        self.last_leak_time = now

    def allow_request(self, request_size=1):
        """
        Check if a request can be added to the bucket.
        :param request_size: How many "items" this request adds.
        :return: True if added, False if rejected (overflow).
        """
        # Always leak first to make space
        self._leak()

        if self.current_size + request_size <= self.capacity:
            self.current_size += request_size
            return True
        else:
            # Bucket is full, reject the request
            return False


# --- How to Test This ---
if __name__ == "__main__":
    # Capacity = 5 items, Leak Rate = 1 item/second
    bucket = LeakyBucket(capacity=5, leak_rate=1)

    print("--- Simulating a burst of 7 requests ---")
    for i in range(7):
        if bucket.allow_request():
            print(f"Request {i + 1}: Added to bucket")
        else:
            print(f"Request {i + 1}: REJECTED (Bucket Full)")

    print(f"\n--- Current bucket size: {bucket.current_size:.2f} ---")

    print("--- Waiting for 3 seconds to leak... ---")
    time.sleep(3)

    # We should have leaked 3 items (1 item/sec * 3 sec)
    bucket._leak()  # Call leak manually to see the result
    print(f"--- Bucket size after 3 sec: {bucket.current_size:.2f} ---")

    print("--- Simulating 3 more requests ---")
    for i in range(3):
        if bucket.allow_request():
            print(f"Request {i + 8}: Added to bucket")
        else:
            print(f"Request {i + 8}: REJECTED (Bucket Full)")

    print(f"\n--- Final bucket size: {bucket.current_size:.2f} ---")