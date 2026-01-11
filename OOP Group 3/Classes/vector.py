# Vector Class

class Vector:
    def __init__(self, values):
        self.values = values

    def __mul__(self, other):
        return sum(a * b for a, b in zip(self.values, other.values))
    
    