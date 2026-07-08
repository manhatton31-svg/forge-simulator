import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.requests import FeedbackRequest


class MockStorage:
    def __init__(self):
        self._data = {}

    def set(self, key, value):
        self._data[key] = value

    def get(self, key):
        return self._data[key]

    def has(self, key):
        return key in self._data


def main():
    print("=" * 60, "\nSIMULATOR LEARNING LOOP\n", "=" * 60)
    from utils.learning import LearningLoop

    loop = LearningLoop(storage=MockStorage())
    resp = loop.record_feedback(
        FeedbackRequest(
            target_request_id="sim-abc123",
            rating=2,
            feedback_type="accuracy",
            comments="Predicted 85% success but actual was 60%",
            actual_outcome={"predicted_success": 0.85, "actual_success": 0.60},
            suggested_improvements=["Lower economist base_success rate", "Add constraint penalty for tight deadlines"],
        )
    )
    print(f"Feedback accepted: {resp.accepted}")
    print(f"Model update proposed: {resp.simulation_model_proposed}")
    print(resp.simulation_model_summary or resp.message)


if __name__ == "__main__":
    main()