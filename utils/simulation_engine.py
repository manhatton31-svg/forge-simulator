"""Core simulation engine — scenario runs and strategy comparisons."""

import uuid
from typing import Any, Optional

from models.requests import ComparisonRequest, OperationMode, SimulationRequest
from models.responses import ComparisonResponse, DeltaValueInsight, SimulationResponse
from simulators import compare_strategies, simulate_funnel, simulate_strategy

AGENT_VERSION = "1.0.0"


class SimulationEngine:
    def __init__(self, storage: Optional[Any] = None):
        self.storage = storage

    def simulate(self, request: SimulationRequest) -> SimulationResponse:
        request_id = request.request_id or str(uuid.uuid4())
        simulation_id = str(uuid.uuid4())

        if request.funnel_stages:
            result, bottlenecks, recommendations = simulate_funnel(
                request.scenario,
                funnel_stages=request.funnel_stages,
                constraints=request.constraints,
                historical_patterns=request.historical_patterns,
            )
        else:
            result = simulate_strategy(
                request.scenario,
                constraints=request.constraints,
                historical_patterns=request.historical_patterns,
            )
            bottlenecks = result.bottlenecks
            recommendations = result.recommendations

        baseline = request.baseline_approach or "Legacy human coordination"
        delta_insight = DeltaValueInsight(
            baseline_description=baseline,
            best_option_id="simulated-funnel",
            best_option_name="Simulated ForgeResonance Funnel",
            delta_summary=(
                f"Simulated success {result.overall_success_probability:.0%} with "
                f"quality {result.predicted_quality_score:.0%} vs baseline manual approach."
            ),
            exceeds_cost=result.overall_success_probability > 0.5,
            quantified_benefits=[
                f"Predicted latency {result.predicted_total_latency_seconds:.0f}s end-to-end",
                f"{len(result.stage_outcomes)} stages simulated",
            ],
        )

        human_summary = None
        if request.mode == OperationMode.HUMAN.value:
            human_summary = self._format_simulation_report(request.scenario, result, delta_insight)

        strategist_actions = [
            {"action": "refine_strategy", "simulation_id": simulation_id, "bottlenecks": bottlenecks},
        ]
        orchestrator_actions = [
            {"action": "pre_flight_check", "simulation_id": simulation_id, "success_prob": result.overall_success_probability},
            {"action": "execute_if_favorable", "threshold": 0.6, "predicted": result.overall_success_probability},
        ]

        if self.storage:
            self.storage.set(f"simulation_{simulation_id}", request.scenario)

        return SimulationResponse(
            request_id=request_id,
            simulation_id=simulation_id,
            correlation_id=request.correlation_id,
            mode=request.mode,
            simulation_type=request.simulation_type,
            result=result,
            delta_insight=delta_insight,
            human_summary=human_summary,
            strategist_actions=strategist_actions,
            orchestrator_actions=orchestrator_actions,
            confidence=min(0.9, result.overall_success_probability + 0.1),
            version=AGENT_VERSION,
        )

    def compare(self, request: ComparisonRequest) -> ComparisonResponse:
        comparison_id = str(uuid.uuid4())
        comparisons, delta_insight, best_id = compare_strategies(
            request.scenario,
            options=request.options or None,
            baseline_option_id=request.baseline_option_id,
        )

        human_summary = None
        if request.mode == OperationMode.HUMAN.value:
            human_summary = self._format_comparison_report(
                request.scenario, comparisons, delta_insight, best_id
            )

        return ComparisonResponse(
            comparison_id=comparison_id,
            correlation_id=request.correlation_id,
            mode=request.mode,
            scenario=request.scenario,
            comparisons=comparisons,
            delta_insight=delta_insight,
            human_summary=human_summary,
            recommended_option_id=best_id,
            confidence=0.85,
            version=AGENT_VERSION,
        )

    def _format_simulation_report(self, scenario, result, delta) -> str:
        lines = [
            f"# Simulation Report: {scenario}\n",
            f"**Overall success probability:** {result.overall_success_probability:.0%}",
            f"**Predicted latency:** {result.predicted_total_latency_seconds:.0f}s",
            f"**Quality score:** {result.predicted_quality_score:.0%}\n",
            "## Stage Outcomes\n",
        ]
        for s in result.stage_outcomes:
            lines.append(
                f"- **{s.stage_name}** ({s.agent_id}): {s.predicted_success_rate:.0%} success, "
                f"{s.predicted_latency_seconds:.0f}s"
            )
        if result.bottlenecks:
            lines.append("\n## Bottlenecks\n")
            for b in result.bottlenecks:
                lines.append(f"- {b}")
        lines.append("\n## Recommendations\n")
        for r in result.recommendations:
            lines.append(f"- {r}")
        lines.append(f"\n## Delta Value\n{delta.delta_summary}")
        return "\n".join(lines)

    def _format_comparison_report(self, scenario, comparisons, delta, best_id) -> str:
        lines = [f"# Strategy Comparison: {scenario}\n"]
        for c in comparisons:
            rec = " **(RECOMMENDED)**" if c.recommended else ""
            lines.append(f"## {c.option_name}{rec}\n")
            lines.append(f"- Success: {c.predicted_outcome.overall_success_probability:.0%}")
            lines.append(f"- Latency: {c.predicted_outcome.predicted_total_latency_seconds:.0f}s")
            lines.append(f"- Delta score: {c.delta_value_score:+.3f}")
            lines.append(f"- {c.delta_vs_baseline}\n")
        lines.append(f"## Best Option: {delta.best_option_name}\n")
        lines.append(delta.delta_summary)
        return "\n".join(lines)