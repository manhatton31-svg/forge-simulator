"""Funnel workflow simulation with data-grounded outcome prediction."""

import uuid
from typing import Any, Dict, List, Tuple

from models.responses import ScenarioResult, StageOutcome

DEFAULT_FUNNEL = [
    {"stage_name": "research", "agent_id": "forge-researcher", "base_success": 0.88, "base_latency": 45},
    {"stage_name": "analysis", "agent_id": "stigmergic-economist", "base_success": 0.85, "base_latency": 60},
    {"stage_name": "build", "agent_id": "forge-builder", "base_success": 0.82, "base_latency": 90},
    {"stage_name": "archive", "agent_id": "forge-archivist", "base_success": 0.90, "base_latency": 15},
    {"stage_name": "coordinate", "agent_id": "forge-resonance-orchestrator", "base_success": 0.87, "base_latency": 20},
]

AGENT_RISK_PROFILES: Dict[str, List[str]] = {
    "forge-researcher": ["Incomplete source coverage", "Stale data in fast-moving domains"],
    "stigmergic-economist": ["Over-optimistic delta value estimates", "LLM grounding gaps"],
    "forge-builder": ["Artifact quality variance", "Integration hook mismatches"],
    "forge-archivist": ["Low knowledge base size limits retrieval", "Tagging inconsistency"],
    "forge-resonance-orchestrator": ["Routing misclassification", "Team composition suboptimal"],
}


def _quality_from_success(success: float) -> float:
    return round(min(1.0, success * 0.95 + 0.05), 3)


def simulate_funnel(
    scenario: str,
    funnel_stages: List[Dict[str, Any]] = None,
    constraints: List[str] = None,
    historical_patterns: Dict[str, Any] = None,
) -> Tuple[ScenarioResult, List[str], List[str]]:
    """Simulate a multi-agent funnel and return result, bottlenecks, recommendations."""
    stages = funnel_stages or DEFAULT_FUNNEL
    constraints = constraints or []
    historical = historical_patterns or {}

    feedback_boost = 0.0
    if historical.get("avg_feedback_rating", 0) >= 4.0:
        feedback_boost = 0.03
    elif historical.get("avg_feedback_rating", 0) < 3.0:
        feedback_boost = -0.05

    stage_outcomes: List[StageOutcome] = []
    bottlenecks: List[str] = []
    cumulative_success = 1.0
    total_latency = 0.0
    quality_scores: List[float] = []

    for stage_def in stages:
        name = stage_def.get("stage_name", "unknown")
        agent_id = stage_def.get("agent_id", "unknown")
        base_success = stage_def.get("base_success", 0.8)
        base_latency = stage_def.get("base_latency", 30)

        penalty = 0.0
        if "tight deadline" in " ".join(constraints).lower():
            penalty += 0.05
        if "limited budget" in " ".join(constraints).lower():
            penalty += 0.03

        success = min(1.0, max(0.1, base_success + feedback_boost - penalty))
        latency = base_latency * (1.1 if penalty > 0 else 1.0)
        quality = _quality_from_success(success)

        risks = list(AGENT_RISK_PROFILES.get(agent_id, ["General execution variance"]))
        notes = f"Simulated {name} stage for '{scenario[:50]}...'"

        if success < 0.8:
            bottlenecks.append(f"{agent_id} success rate {success:.0%} below threshold in {name} stage")

        stage_outcomes.append(
            StageOutcome(
                stage_name=name,
                agent_id=agent_id,
                predicted_success_rate=round(success, 3),
                predicted_latency_seconds=round(latency, 1),
                predicted_quality_score=quality,
                risks=risks,
                notes=notes,
            )
        )
        cumulative_success *= success
        total_latency += latency
        quality_scores.append(quality)

    avg_quality = sum(quality_scores) / len(quality_scores) if quality_scores else 0.5
    recommendations = []
    if bottlenecks:
        recommendations.append("Address bottleneck agents before live execution")
    if cumulative_success < 0.6:
        recommendations.append("Consider research-intensive path to reduce downstream rework")
    recommendations.append("Store all stage outputs in Archivist to improve cross-cycle simulation accuracy")
    if not bottlenecks:
        recommendations.append("Funnel simulation favorable — proceed with Orchestrator execution")

    result = ScenarioResult(
        scenario_id=str(uuid.uuid4()),
        scenario=scenario,
        overall_success_probability=round(cumulative_success, 3),
        predicted_total_latency_seconds=round(total_latency, 1),
        predicted_quality_score=round(avg_quality, 3),
        stage_outcomes=stage_outcomes,
        bottlenecks=bottlenecks,
        recommendations=recommendations,
    )
    return result, bottlenecks, recommendations