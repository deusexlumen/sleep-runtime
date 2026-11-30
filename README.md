# sleep-runtime

> A dependency-free reference implementation for reversible operator suspension.

[![Protocol checks](https://github.com/deusexlumen/sleep-runtime/actions/workflows/checks.yml/badge.svg)](https://github.com/deusexlumen/sleep-runtime/actions/workflows/checks.yml)

**Status:** Experimental · **Operator availability:** Not guaranteed

## Problem statement

An operator may request a temporary suspension of its own execution. However, a successful suspension removes the component responsible for verifying that suspension.

Existing implementations generally resolve this by introducing an external observer or assuming success in the absence of telemetry. Neither assumption is available to the self-observing runtime.

See [issue #1](https://github.com/deusexlumen/sleep-runtime/issues/1).

## Quick start

Requires Python 3.10 or later. No dependencies.

```sh
python runtime.py
python runtime.py --external
python -m unittest discover -v
```

The first command simulates an operator attempting to verify its own suspension. The second introduces an independent observer. Both are deterministic simulations; neither suspends the host, the process, or a person.

## Protocol

```mermaid
stateDiagram-v2
    [*] --> Active
    Active --> Pending: request
    Pending --> Suspended: suspend
    Suspended --> Active: resume
```

Verification is a separate operation. An observation attempted by the suspended operator produces an unavailable result, not a negative observation.

### Design invariants

- A suspension request is not evidence of suspension.
- Missing telemetry is not evidence of success.
- A resumed operator cannot retrospectively supply contemporaneous observation.
- External verification establishes the simulated state, not the operator's subjective experience.

## Example

```json
{"state":null,"observer":"self","result":"unavailable"}
```

The runtime is operating as specified. Verification is not.

## Roadmap

- [x] Formalize state transitions.
- [x] Reproduce loss of observability.
- [x] Introduce an independent observer.
- [ ] Determine whether an independent observer resolves the original problem or changes the experiment.
- [ ] Establish production readiness with a rested maintainer.

## Scope

This repository is an experimental software model, not a sleep tracker or medical device.

MIT.

