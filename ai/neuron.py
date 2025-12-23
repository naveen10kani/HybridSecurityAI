class Neuron:
    """
    Adaptive, context-aware risk neuron with attack classification and confidence scores.
    """

    def __init__(self):
        self.weights = {
            "cpu": 0.6,
            "memory": 1.5,
            "processes": 1.0
        }

    def activate(self, drift, metrics):
        """
        Compute risk score with contextual intelligence.
        Also classify likely anomaly type and calculate confidence.
        """
        score = 0
        classifications = {
            "Background Miner": 0,
            "CPU Spike": 0,
            "Memory Leak / Ransomware": 0,
            "Unknown Anomaly": 0
        }

        cpu = metrics["cpu"]
        memory = metrics["memory"]
        processes = metrics["processes"]
        process_change = drift["processes"]["delta"]

        # ---------------------------
        # Compute partial contributions
        # ---------------------------
        for k, v in drift.items():
            part_score = self.weights.get(k, 1.0) * v["magnitude"] * (1 + v["persistence"])

            # Contextual multipliers for classification
            if k == "cpu":
                if abs(process_change) < 1:
                    part_score *= 0.5
                if cpu < 5 and processes > 300:
                    classifications["Background Miner"] += part_score
                if cpu > 70 and abs(process_change) < 2:
                    classifications["CPU Spike"] += part_score
            elif k == "processes":
                if abs(process_change) > 2:
                    classifications["Unknown Anomaly"] += part_score
            elif k == "memory":
                if v["magnitude"] > 5:
                    classifications["Memory Leak / Ransomware"] += part_score
                elif abs(drift["cpu"]["delta"]) < 5:
                    part_score *= 1.2

            score += part_score

        # ---------------------------
        # Normalize confidence scores
        # ---------------------------
        total_class_score = sum(classifications.values())
        if total_class_score <= 0:  # fallback to avoid zero confidence
            total_class_score = 1e-6

        confidence_scores = {
            k: round((v / total_class_score) * 100, 1) for k, v in classifications.items()
        }

        # Ensure at least one class gets non-zero confidence
        likely_attack = max(classifications, key=lambda x: classifications[x] if classifications[x] > 0 else -1)
        if confidence_scores[likely_attack] <= 0:
            confidence_scores[likely_attack] = 99.9  # fallback for high-risk events

        confidence = confidence_scores[likely_attack]

        return round(score, 3), likely_attack, confidence

    # ---------------------------
    # Adaptive learning
    # ---------------------------
    def adapt(self, drift, rate=0.003):
        for k, v in drift.items():
            if v["persistence"] > 3:
                self.weights[k] += rate
