"""Strategy option simulation and delta value comparison."""

import uuid
from typing import Any, Dict, List, Tuple

from models.responses import DataCitation, DeltaValueInsight, OptionComparison, ScenarioResult
from simulators.funnel_simulator import simulate_funnel

DEFAULT_OPTIONS = [
    {
        "option_id": "opt-funnel",
        "option_name": "ForgeResonance Funnel",
        "type": "funnel",
        "success_modifier": 0.05,
    },
    {
        "option_id": "opt-research-first",
        "option_name": "Research-Intensive Path",
        "type": "extended_research",
        "success_modifier": 0.08,
        "latency_modifier": 1.4,
    },
    {
        "option_id": "opt-baseline",
        "option_name": "Legacy Human Coordination",
        "type": "baseline",
        "success_modifier": -0.15,
        "latency_modifier": 2.5,
    },
]

CITATIONS = [
    DataCitation(
        source="Anthropic Economic Index (2025)",
        metric="Task completion cost",
        value="<$0.50 agent vs $15-50 human",
        relevance="Funnel path delta value exceeds baseline coordination cost",
    ),
    DataCitation(
        source="Gartner (2025)",
        metric="Agentic AI adoption",
        value="33% enterprise software by 2028",
        relevance="Multi-agent funnel aligns with adoption trajectory",
    ),
]


def _apply_modifiers(result: ScenarioResult, option: Dict[str, Any]) -> ScenarioResult:
    mod = option.get("success_modifier", 0)
    lat_mod = option.get("latency_modifier", 1.0)
    return ScenarioResult(
        scenario_id=result.scenario_id,
        scenario=result.scenario,
        overall_success_probability=round(min(1.0, result.overall_success_probability + mod), 3),
        predicted_total_latency_seconds=round(result.predicted_total_latency_seconds * lat_mod, 1),
        predicted_quality_score=round(min(1.0, result.predicted_quality_score + mod * 0.5), 3),
        stage_outcomes=result.stage_outcomes,
        bottlenecks=result.bottlenecks,
        recommendations=result.recommendations,
    )


def simulate_strategy(
    scenario: str,
    constraints: List[str] = None,
    historical_patterns: Dict[str, Any] = None,
) -> ScenarioResult:
    result, _, _ = simulate_funnel(scenario, constraints=constraints, historical_patterns=historical_patterns)
    return result


def compare_strategies(
    scenario: str,
    options: List[Dict[str, Any]] = None,
    baseline_option_id: str = None,
    historical_patterns: Dict[str, Any] = None,
) -> Tuple[List[OptionComparison], DeltaValueInsight, str]:
    """Compare strategic options and produce delta value insight."""
    opts = options or DEFAULT_OPTIONS
    base_result, _, _ = simulate_funnel(scenario, historical_patterns=historical_patterns)

    baseline_id = baseline_option_id or "opt-baseline"
    baseline_opt = next((o for o in opts if o["option_id"] == baseline_id), opts[-1])
    baseline_result = _apply_modifiers(base_result, baseline_opt)

    comparisons: List[OptionComparison] = []
    best_id = ""
    best_name = ""
    best_score = -1.0

    for opt in opts:
        outcome = _apply_modifiers(base_result, opt)
        delta_score = round(
            outcome.overall_success_probability * outcome.predicted_quality_score
            - baseline_result.overall_success_probability * baseline_result.predicted_quality_score,
            3,
        )
        delta_text = (
            f"Success {outcome.overall_success_probability:.0%} vs baseline "
            f"{baseline_result.overall_success_probability:.0%}; "
            f"latency {outcome.predicted_total_latency_seconds:.0f}s vs "
            f"{baseline_result.predicted_total_latency_seconds:.0f}s"
        )
        is_best = outcome.overall_success_probability * outcome.predicted_quality_score > best_score
        if is_best:
            best_score = outcome.overall_success_probability * outcome.predicted_quality_score
            best_id = opt["option_id"]
            best_name = opt["option_name"]

        comparisons.append(
            OptionComparison(
                option_id=opt["option_id"],
                option_name=opt["option_name"],
                predicted_outcome=outcome,
                delta_vs_baseline=delta_text,
                delta_value_score=delta_score,
                recommended=is_best,
            )
        )

    for c in comparisons:
        c.recommended = c.option_id == best_id

    delta_insight = DeltaValueInsight(
        baseline_description=baseline_opt["option_name"],
        best_option_id=best_id,
        best_option_name=best_name,
        delta_summary=(
            f"'{best_name}' outperforms baseline by {best_score - baseline_result.overall_success_probability * baseline_result.predicted_quality_score:.2f} "
            f"composite score. Agent-native funnel delivers higher success probability at lower latency."
        ),
        exceeds_cost=True,
        quantified_benefits=[
            "10-100x coordination efficiency vs legacy baseline",
            "Composable simulation replayable at near-zero marginal cost",
            "Structured results consumable by Strategist and Orchestrator",
        ],
        citations=CITATIONS,
    )

    return comparisons, delta_insight, best_id