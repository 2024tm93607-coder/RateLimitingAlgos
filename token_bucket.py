import time

class TokenBucket:
    def __init__(self, capacity, refill_rate):
        """
        :param capacity: Maximum number of tokens the bucket can hold.
        :param refill_rate: Number of tokens added to the bucket per second.
        """
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.current_tokens = capacity
        self.last_refill_time = time.time()

    def _refill(self):
        """Add new tokens to the bucket based on time elapsed."""
        now = time.time()
        time_elapsed = now - self.last_refill_time

        tokens_to_add = time_elapsed * self.refill_rate

        self.current_tokens = min(self.capacity, self.current_tokens + tokens_to_add)
        self.last_refill_time = now

    def allow_request(self, tokens_needed=1):
        """
        Check if a request can be allowed.
        :param tokens_needed: Number of tokens this request costs.
        :return: True if allowed, False if rejected.
        """
        self._refill()

        if self.current_tokens >= tokens_needed:
            self.current_tokens -= tokens_needed
            return True
        else:
            # Not enough tokens
            return False


if __name__ == "__main__":
    bucket = TokenBucket(capacity=5, refill_rate=1)

    print("--- Simulating a burst of 7 requests ---")
    for i in range(7):
        if bucket.allow_request():
            print(f"Request {i + 1}: Allowed")
        else:
            print(f"Request {i + 1}: REJECTED (Rate Limit)")

    print("\n--- Waiting for 3 seconds to refill... ---")
    time.sleep(3)

    print("--- Simulating 3 more requests ---")
    for i in range(3):
        if bucket.allow_request():
            print(f"Request {i + 8}: Allowed")
        else:
            print(f"Request {i + 8}: REJECTED (Rate Limit)")