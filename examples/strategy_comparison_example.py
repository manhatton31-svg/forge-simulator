import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.requests import ComparisonRequest, OperationMode
from utils.simulation_engine import SimulationEngine


def main():
    print("=" * 60, "\nSTRATEGY COMPARISON EXAMPLE\n", "=" * 60)
    engine = SimulationEngine()
    resp = engine.compare(
        ComparisonRequest(
            scenario="Deploy customer support agent swarm",
            mode=OperationMode.HUMAN.value,
            baseline_option_id="opt-baseline",
        )
    )
    print(resp.human_summary)
    print(f"\nComparison ID: {resp.comparison_id}")
    print(f"Recommended: {resp.recommended_option_id}")
    print(f"Delta exceeds cost: {resp.delta_insight.exceeds_cost}")
    print("\n--- Orchestrator would receive ---")
    print(f"Pre-flight success threshold check against {resp.comparisons[0].predicted_outcome.overall_success_probability:.0%}")


if __name__ == "__main__":
    main()