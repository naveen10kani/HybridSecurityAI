import time
from ai.neuron import Neuron

class Engine:
    """
    Core engine for Hybrid Security AI.
    Processes metrics, computes drift, risk score, alerts, and mitigation suggestions.
    """

    def __init__(self):
        self.baseline = None
        self.neuron = Neuron()

    def process(self, metrics):
        if self.baseline is None:
            self.baseline = {k: metrics[k] for k in metrics if k != "time"}
            drift = self._drift(metrics, self.baseline)
            risk, attack, confidence = self.neuron.activate(drift, metrics)
            suggestion = self.get_mitigation_suggestion(attack)
            return drift, risk, attack, confidence, suggestion

        drift = self._drift(metrics, self.baseline)
        risk, attack, confidence = self.neuron.activate(drift, metrics)
        suggestion = self.get_mitigation_suggestion(attack)

        # Update baseline gradually (adaptive learning)
        self._update_baseline(metrics)
        return drift, risk, attack, confidence, suggestion

    def _drift(self, metrics, baseline):
        drift = {}
        for k in ["cpu", "memory", "processes"]:
            delta = metrics[k] - baseline[k]
            drift[k] = {
                "delta": delta,
                "magnitude": abs(delta),
                "persistence": getattr(self, f"{k}_persist", 0)
            }

            # Update persistence counter
            if abs(delta) > 10:  # threshold
                drift[k]["persistence"] += 1
                setattr(self, f"{k}_persist", drift[k]["persistence"])
            else:
                setattr(self, f"{k}_persist", 0)
        return drift

    def _update_baseline(self, metrics, alpha=0.05):
        # Smooth baseline update
        for k in ["cpu", "memory", "processes"]:
            self.baseline[k] = (1 - alpha) * self.baseline[k] + alpha * metrics[k]

    # ---------------------------
    # Auto Mitigation Suggestions
    # ---------------------------
    def get_mitigation_suggestion(self, attack_type):
        suggestions = {
            "Background Miner": [
                "Check running processes for unusual CPU usage",
                "Terminate suspicious processes",
                "Limit CPU usage via system throttling"
            ],
            "CPU Spike": [
                "Close heavy applications",
                "Check for runaway processes",
                "Investigate scheduled tasks"
            ],
            "Memory Leak / Ransomware": [
                "Identify memory-hogging processes",
                "Consider system reboot if persistent",
                "Run malware scan"
            ],
            "Unknown Anomaly": [
                "Review system logs",
                "Monitor for recurring patterns",
                "Consider sandbox analysis"
            ]
        }
        return suggestions.get(attack_type, ["No suggestion available"])
