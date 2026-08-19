# Insurance Rating Property-Based Test Suite

Property/combinatorial testing framework for a quote engine with interacting rating factors.

## Core principle

The expected premium is calculated from an independent documented-rule oracle. The test suite does
not run the production engine and copy its output into fixtures.

In production, the oracle should be maintained from approved actuarial/rating methodology, filed
rate tables, compliance rules and documented exceptions. Do not import the engine's own rule tables.

## Generated dimensions

The controlled campaign crosses and randomizes:
- age-band boundaries
- basic / standard / premium coverage
- four regional rule sets
- deductible levels
- annual-mileage boundaries
- prior-claim count
- safety discount
- multi-policy discount
- loyalty thresholds
- telematics thresholds
- regional regulatory class

Boundary values receive deliberate over-sampling because exact transitions are where hand-written
tests most often miss `<` vs `<=`, half-open ranges and stacking-order bugs.

## Evidence

Every scenario compares both:
- final premium
- component-level factor explanation

A plausible final premium alone is not enough: two wrong factors can cancel.

## Additional properties

Metamorphic checks include:
- increasing coverage tier should not lower premium under the controlled methodology
- increasing deductible should not increase premium
- adding an eligible discount should not increase premium

Only use such invariants when they are truly documented; explicit regulatory exceptions should be
metadata, not a global weakening of tests.

## Failure shrinking

Each distinct mismatch signature is greedily simplified to a smaller reproducing scenario so an
engineer receives a compact regression test rather than a 10-factor random case.

## Controlled sensitivity defects

The bundled quote engine intentionally contains:
1. age 25 left in the 21–24 factor band
2. R4 regional factor omitted for premium coverage
3. multiplicative discount stacking instead of documented additive stacking + cap
4. a minimum-premium/regulatory-order defect on one sparse branch

These are synthetic defects only. They are not findings about the user's production quote engine.

`actual_engine_adapter.py` defines the real integration contract.
