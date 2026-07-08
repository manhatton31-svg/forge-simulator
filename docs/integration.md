# Integration

## ForgeStrategist

Strategist sends strategies for pre-execution simulation:
```
StrategyRequest → Strategist → PlanRequest
PlanRequest → Simulator (simulate funnel) → refine if bottlenecks
```

Set `FORGE_SIMULATOR_ADDRESS` in Strategist `.env` after registration.

## ForgeResonance Orchestrator

Orchestrator uses simulation for pre-flight checks:
- `pre_flight_check` — validate success probability before funnel execution
- `execute_if_favorable` — threshold-gated execution (default 60%)

## Stigmergic Exponential Economist

Economist can request comparison simulations to validate economic viability of strategic options.

## ForgeArchivist

Feed historical patterns via `historical_patterns` in `SimulationRequest`:
- `avg_feedback_rating` — calibrates agent success rates
- Past execution outcomes improve prediction accuracy (Phase 3)

## Protocols

| Protocol | Messages |
|----------|----------|
| ForgeSimulationProtocol | SimulationRequest, ComparisonRequest |
| ForgeSimulatorFeedbackProtocol | FeedbackRequest |