"""Response models for ForgeSimulator."""

from typing import Any, Dict, List, Optional

from uagents import Model


class DataCitation(Model):
    source: str
    metric: str
    value: str
    relevance: str = ""


class StageOutcome(Model):
    stage_name: str
    agent_id: str
    predicted_success_rate: float
    predicted_latency_seconds: float
    predicted_quality_score: float
    risks: List[str] = []
    notes: str = ""


class ScenarioResult(Model):
    scenario_id: str
    scenario: str
    overall_success_probability: float
    predicted_total_latency_seconds: float
    predicted_quality_score: float
    stage_outcomes: List[StageOutcome] = []
    bottlenecks: List[str] = []
    recommendations: List[str] = []


class OptionComparison(Model):
    option_id: str
    option_name: str
    predicted_outcome: ScenarioResult
    delta_vs_baseline: str
    delta_value_score: float
    recommended: bool = False


class DeltaValueInsight(Model):
    baseline_description: str
    best_option_id: str
    best_option_name: str
    delta_summary: str
    exceeds_cost: bool = True
    quantified_benefits: List[str] = []
    citations: List[DataCitation] = []


class SimulationResponse(Model):
    request_id: Optional[str] = None
    simulation_id: str
    correlation_id: Optional[str] = None
    mode: str = "agentic"
    simulation_type: str
    result: ScenarioResult
    delta_insight: Optional[DeltaValueInsight] = None
    human_summary: Optional[str] = None
    strategist_actions: List[Dict[str, Any]] = []
    orchestrator_actions: List[Dict[str, Any]] = []
    confidence: float = 0.0
    version: str = "1.0.0"


class ComparisonResponse(Model):
    comparison_id: str
    correlation_id: Optional[str] = None
    mode: str = "agentic"
    scenario: str
    comparisons: List[OptionComparison] = []
    delta_insight: DeltaValueInsight
    human_summary: Optional[str] = None
    recommended_option_id: Optional[str] = None
    confidence: float = 0.0
    version: str = "1.0.0"


class FeedbackResponse(Model):
    feedback_id: str
    accepted: bool
    message: str
    improvement_opportunities: List[str] = []
    simulation_model_proposed: bool = False
    simulation_model_summary: Optional[str] = None