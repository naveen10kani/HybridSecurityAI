class Baseline:
    def __init__(self):
        self.count = 0
        self.mean = {}

    def update(self, metrics):
        self.count += 1
        for k, v in metrics.items():
            if k == "time":
                continue
            if k not in self.mean:
                self.mean[k] = v
            else:
                self.mean[k] += (v - self.mean[k]) / self.count

    def snapshot(self):
        return dict(self.mean)
