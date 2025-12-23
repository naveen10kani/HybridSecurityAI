import time
from agent.collector import collect_snapshot
from core.engine import Engine

engine = Engine()
print("Hybrid Security AI started...")
print("Monitoring system behavior...\n")

while True:
    metrics = collect_snapshot()
    drift, risk, attack, confidence, suggestion = engine.process(metrics)

    # Display metrics
    print("METRICS:")
    print(f"  CPU={metrics['cpu']}% | MEM={metrics['memory']}% | PROC={metrics['processes']}")
    print("DRIFT ANALYSIS:")
    for k, v in drift.items():
        print(f"  {k.upper():<10} Δ={v['delta']:>6} | |Δ|={v['magnitude']:>6} | PERSIST={v['persistence']}")
    print(f"RISK SCORE: {risk}")

    # Alert with attack and confidence
    if risk > 20:
        print(f"🚨 CRITICAL ALERT: {attack} (Confidence: {confidence}%)")
    elif risk > 10:
        print(f"⚠️  WARNING: {attack} (Confidence: {confidence}%)")
    else:
        print("✅ STATUS: NORMAL BEHAVIOR")

    # Show mitigation suggestions if risk > 10
    if risk > 10:
        print("SUGGESTED ACTIONS:")
        for s in suggestion:
            print(f"  - {s}")

    print("="*60)
    time.sleep(3)
