"""A deterministic reference model of operator suspension and observation."""
import argparse
import json
from enum import Enum


class State(str, Enum):
    ACTIVE = "active"
    PENDING = "pending"
    SUSPENDED = "suspended"


class Runtime:
    def __init__(self):
        self.state = State.ACTIVE

    def _transition(self, source, target):
        if self.state != source:
            raise ValueError(f"invalid transition: {self.state.value} -> {target.value}")
        self.state = target

    def request(self):
        self._transition(State.ACTIVE, State.PENDING)

    def suspend(self):
        self._transition(State.PENDING, State.SUSPENDED)

    def resume(self):
        self._transition(State.SUSPENDED, State.ACTIVE)

    def observe(self, external=False):
        if not external and self.state == State.SUSPENDED:
            return {"state": None, "observer": "self", "result": "unavailable"}
        return {"state": self.state.value,
                "observer": "external" if external else "self",
                "result": "observed"}


def demo(external=False):
    runtime = Runtime()
    runtime.request()
    runtime.suspend()
    return runtime.observe(external)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--external", action="store_true")
    args = parser.parse_args()
    print(json.dumps(demo(args.external), separators=(",", ":")))

