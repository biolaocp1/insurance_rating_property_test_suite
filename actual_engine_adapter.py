
"""
Production adapter.

Required:
    calculate(Scenario) -> PremiumResult

PremiumResult should expose total plus component-level explanation:
- base premium
- age factor
- regional factor
- coverage factor
- mileage/use factor
- claims factor
- deductible factor
- combined discount factor
- regulatory adjustment

A total-only API is insufficient for high-confidence diagnostics because interacting errors can
cancel and leave a plausible final premium.

Production oracle inputs must come from approved rating methodology / actuarial rule documents /
filed rate tables / regulatory rules, not from the engine's own code or configuration.

Recommended production extensions:
- effective dates / rule versions
- vehicle/property/product attributes
- underwriting eligibility
- state/province-specific caps and floors
- taxes/fees
- grandfathered policies
- channel/broker rules
- policy renewal vs new business
"""
class ActualEngineAdapter:
    def calculate(self,scenario):
        raise NotImplementedError
