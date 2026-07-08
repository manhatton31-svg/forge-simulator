"""Request models for ForgeSimulator."""

from enum import Enum
from typing import Any, Dict, List, Optional

from uagents import Model


class OperationMode(str, Enum):
    HUMAN = "human"
    AGENTIC = "agentic"


class SimulationType(str, Enum):
    FUNNEL = "funnel"
    STRATEGY = "strategy"
    TEAM = "team"


class SimulationRequest(Model):
    """Run a scenario simulation for multi-agent workflows."""

    scenario: str
    simulation_type: str = SimulationType.FUNNEL.value
    mode: str = OperationMode.AGENTIC.value
    agents: List[Dict[str, Any]] = []
    funnel_stages: List[Dict[str, Any]] = []
    constraints: List[str] = []
    baseline_approach: Optional[str] = None
    strategist_context: Dict[str, Any] = {}
    historical_patterns: Dict[str, Any] = {}
    request_id: Optional[str] = None
    correlation_id: Optional[str] = None


class ComparisonRequest(Model):
    """Compare multiple strategic options via simulation."""

    scenario: str
    options: List[Dict[str, Any]] = []
    mode: str = OperationMode.AGENTIC.value
    baseline_option_id: Optional[str] = None
    comparison_criteria: List[str] = []
    correlation_id: Optional[str] = None


class FeedbackRequest(Model):
    """Learning loop input — compare simulation vs actual outcomes."""

    target_request_id: str
    rating: int
    feedback_type: str = "general"
    comments: str = ""
    actual_outcome: Dict[str, Any] = {}
    suggested_improvements: List[str] = []
    source: str = "agent"
    correlation_id: Optional[str] = None