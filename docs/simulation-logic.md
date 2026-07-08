# Simulation Logic

## Funnel Simulation

Each funnel stage has:
- `base_success` — agent-specific success rate
- `base_latency` — predicted seconds
- Risk profiles per agent

Modifiers:
- **Historical feedback** — ±3-5% from `avg_feedback_rating`
- **Constraints** — penalty for tight deadlines, limited budget
- **Cumulative success** — product of stage success rates

## Strategy Comparison

Default options:
| Option | Modifier |
|--------|----------|
| ForgeResonance Funnel | +5% success |
| Research-Intensive | +8% success, 1.4x latency |
| Legacy Baseline | -15% success, 2.5x latency |

Delta value score = `(success × quality) - baseline_score`

## Core Reasoning Alignment

- **Data grounding** — citations in comparison results
- **Delta value** — explicit baseline vs recommended comparison
- **Convergence** — funnel simulates cross-agent interaction effects
- **Stigmergic** — Archivist storage recommendation improves future simulations

## Output Actions

**Strategist**: `refine_strategy` with bottleneck list
**Orchestrator**: `pre_flight_check`, `execute_if_favorable` with threshold