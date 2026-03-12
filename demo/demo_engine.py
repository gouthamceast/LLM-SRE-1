import time
import random
from datetime import datetime

from simulator import generate_metrics
from state_manager import read_state, write_state
from llm_agent import diagnose

failure_mode = False


def detect_incident(metrics):

    if metrics["latency_ms"] > 700 or metrics["error_rate"] > 10:

        return {
            "id": f"INC-{random.randint(1000,9999)}",
            "latency": metrics["latency_ms"],
            "error_rate": metrics["error_rate"],
            "time": datetime.utcnow().isoformat()
        }

    return None


def apply_fix(state):

    state["status"] = "RECOVERING"
    write_state(state)

    time.sleep(3)

    state["status"] = "HEALTHY"
    write_state(state)


def run():

    global failure_mode

    print("Demo engine running")

    while True:

        state = read_state()
        if state.get("trigger_failure"):
            failure_mode = True
            state["trigger_failure"] = False
            write_state(state)

        if random.random() < 0.05:
            failure_mode = True

        metrics = generate_metrics(failure_mode)

        state["metrics"].append(metrics)

        if len(state["metrics"]) > 60:
            state["metrics"].pop(0)

        incident = detect_incident(metrics)

        if incident:

            print("Incident detected")

            state["incidents"].append(incident)
            state["status"] = "INCIDENT"
            write_state(state)

            diagnosis = diagnose(metrics)

            state = read_state()
            state["diagnosis"] = diagnosis
            write_state(state)

            apply_fix(state)

            failure_mode = False

        write_state(state)

        time.sleep(2)


if __name__ == "__main__":
    run()