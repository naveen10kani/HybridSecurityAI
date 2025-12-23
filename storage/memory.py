class Memory:
    def __init__(self, max_size=100):
        self.max_size = max_size
        self.data = []

    def add(self, metrics):
        self.data.append(metrics)
        if len(self.data) > self.max_size:
            self.data.pop(0)

    def values(self, key):
        return [d[key] for d in self.data if key in d]
