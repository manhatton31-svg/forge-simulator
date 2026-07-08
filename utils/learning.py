"""Learning loop for ForgeSimulator — refine models from actual outcomes."""

import json
import uuid
from datetime import datetime, timezone
from typing import Any, Dict

from models.requests import FeedbackRequest
from models.responses import FeedbackResponse

LOG_KEY = "fsim_feedback_log"
STATS_KEY = "fsim_accuracy_stats"
MODEL_KEY = "fsim_model_adjustments"


class LearningLoop:
    def __init__(self, storage: Any):
        self.storage = storage

    def record_feedback(self, feedback: FeedbackRequest) -> FeedbackResponse:
        fid = str(uuid.uuid4())
        entry = {
            "id": fid,
            "target_request_id": feedback.target_request_id,
            "rating": feedback.rating,
            "feedback_type": feedback.feedback_type,
            "comments": feedback.comments,
            "actual_outcome": feedback.actual_outcome,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        log = json.loads(self.storage.get(LOG_KEY)) if self.storage.has(LOG_KEY) else []
        log.append(entry)
        self.storage.set(LOG_KEY, json.dumps(log[-500:]))

        self._update_stats(feedback.rating, feedback.actual_outcome)

        model_update = None
        if feedback.rating <= 2 or feedback.actual_outcome:
            model_update = self._propose_model_adjustment(feedback)
            adjustments = (
                json.loads(self.storage.get(MODEL_KEY)) if self.storage.has(MODEL_KEY) else []
            )
            adjustments.append(
                {
                    "proposed_at": entry["timestamp"],
                    "trigger": feedback.comments,
                    "actual_outcome": feedback.actual_outcome,
                    "adjustment": model_update,
                    "status": "pending_review",
                }
            )
            self.storage.set(MODEL_KEY, json.dumps(adjustments[-20:]))

        return FeedbackResponse(
            feedback_id=fid,
            accepted=True,
            message="Simulation feedback recorded.",
            improvement_opportunities=feedback.suggested_improvements,
            simulation_model_proposed=model_update is not None,
            simulation_model_summary=model_update,
        )

    def _update_stats(self, rating: int, actual_outcome: Dict) -> None:
        stats: Dict = (
            json.loads(self.storage.get(STATS_KEY)) if self.storage.has(STATS_KEY) else {}
        )
        stats["total_feedback"] = stats.get("total_feedback", 0) + 1
        stats["avg_rating"] = round(
            (stats.get("avg_rating", 0) * (stats["total_feedback"] - 1) + rating)
            / stats["total_feedback"],
            2,
        )
        if actual_outcome:
            stats["outcome_samples"] = stats.get("outcome_samples", 0) + 1
        self.storage.set(STATS_KEY, json.dumps(stats))

    def _propose_model_adjustment(self, feedback: FeedbackRequest) -> str:
        if feedback.actual_outcome:
            predicted = feedback.actual_outcome.get("predicted_success", 0)
            actual = feedback.actual_outcome.get("actual_success", 0)
            if abs(predicted - actual) > 0.15:
                return (
                    f"Calibration drift detected (predicted {predicted:.0%} vs actual {actual:.0%}); "
                    "adjust agent base_success rates in funnel_simulator"
                )
        return "Simulation insight quality below threshold; enrich bottleneck detection and risk profiles"