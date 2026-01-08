"""
Seeded Pseudorandom Number Generator using mulberry32
Provides deterministic random number generation for reproducible identities
"""


class SeededPRNG:
    def __init__(self, seed=None):
        if seed is None:
            import time
            seed = int(time.time() * 1000)
        self.state = seed & 0xFFFFFFFF

    def random(self):
        """Generate a random number between 0 and 1"""
        t = (self.state + 0x6D2B79F5) & 0xFFFFFFFF
        t = ((t ^ (t >> 15)) * (t | 1)) & 0xFFFFFFFF
        t = (t ^ (t + ((t ^ (t >> 7)) * (t | 61)))) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296.0

    def int(self, min_val, max_val):
        """Generate a random integer between min (inclusive) and max (exclusive)"""
        return int(self.random() * (max_val - min_val)) + min_val

    def int_inclusive(self, min_val, max_val):
        """Generate a random integer between min (inclusive) and max (inclusive)"""
        return int(self.random() * (max_val - min_val + 1)) + min_val

    def pick(self, array):
        """Pick a random element from a list"""
        return array[self.int(0, len(array))]

    def pick_many(self, array, count):
        """Pick multiple random elements from a list (without replacement)"""
        import random
        indices = list(range(len(array)))
        for i in range(len(indices)):
            j = self.int(0, i + 1)
            indices[i], indices[j] = indices[j], indices[i]
        return [array[i] for i in indices[:count]]

    def float(self, min_val, max_val):
        """Generate a random float between min and max"""
        return self.random() * (max_val - min_val) + min_val

    def weighted_pick(self, items, weights):
        """Weighted random selection"""
        total_weight = sum(weights)
        random = self.random() * total_weight
        for i, weight in enumerate(weights):
            random -= weight
            if random <= 0:
                return items[i]
        return items[-1]

    def shuffle(self, array):
        """Shuffle an array"""
        result = list(array)
        for i in range(len(result) - 1, 0, -1):
            j = self.int(0, i + 1)
            result[i], result[j] = result[j], result[i]
        return result



