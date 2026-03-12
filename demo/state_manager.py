import json
import os

STATE_FILE = os.path.join(os.path.dirname(__file__), "state.json")


def read_state():
    with open(STATE_FILE, "r") as f:
        return json.load(f)


def write_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)