import random
from datetime import datetime


def generate_metrics(failure_mode):

    if not failure_mode:
        latency = random.randint(150, 250)
        error_rate = random.uniform(0.2, 1.5)
    else:
        latency = random.randint(800, 1200)
        error_rate = random.uniform(15, 35)

    return {
        "latency_ms": latency,
        "error_rate": round(error_rate, 2),
        "cpu": random.randint(40, 95),
        "timestamp": datetime.utcnow().isoformat(),
    }