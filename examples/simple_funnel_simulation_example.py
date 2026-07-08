import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.requests import OperationMode, SimulationRequest
from utils.simulation_engine import SimulationEngine


def main():
    print("=" * 60, "\nFUNNEL SIMULATION EXAMPLE\n", "=" * 60)
    engine = SimulationEngine()
    resp = engine.simulate(
        SimulationRequest(
            scenario="Launch multi-agent research pipeline on Agentverse",
            mode=OperationMode.HUMAN.value,
            constraints=["tight deadline"],
            historical_patterns={"avg_feedback_rating": 4.2},
        )
    )
    print(resp.human_summary)
    print(f"\nSimulation ID: {resp.simulation_id}")
    print(f"Success probability: {resp.result.overall_success_probability:.0%}")
    print(f"Stages: {len(resp.result.stage_outcomes)} | Bottlenecks: {len(resp.result.bottlenecks)}")


if __name__ == "__main__":
    main()