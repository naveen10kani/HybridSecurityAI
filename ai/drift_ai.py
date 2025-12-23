class DriftAI:
    def __init__(self):
        self.persistence = {}

    def drift_score(self, baseline, current):
        drift = {}

        for k in baseline:
            delta = current[k] - baseline[k]
            magnitude = abs(delta)

            # Track persistence
            prev = self.persistence.get(k, 0)
            if magnitude > 5:   # sensitivity threshold
                self.persistence[k] = prev + 1
            else:
                self.persistence[k] = max(prev - 1, 0)

            drift[k] = {
                "delta": round(delta, 3),
                "magnitude": round(magnitude, 3),
                "persistence": self.persistence[k]
            }

        return drift
