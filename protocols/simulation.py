"""ForgeSimulationProtocol — scenario simulation and strategy comparison."""

from uagents import Context, Protocol

from models.requests import ComparisonRequest, SimulationRequest
from models.responses import ComparisonResponse, SimulationResponse
from utils.simulation_engine import SimulationEngine

simulation_proto = Protocol(name="ForgeSimulationProtocol", version="1.0.0")


@simulation_proto.on_message(model=SimulationRequest, replies=SimulationResponse)
async def handle_simulation(ctx: Context, sender: str, msg: SimulationRequest) -> None:
    ctx.logger.info(f"Simulation from {sender}: {msg.scenario[:60]}...")
    engine = SimulationEngine(storage=ctx.storage)
    response = engine.simulate(msg)
    await ctx.send(sender, response)


@simulation_proto.on_message(model=ComparisonRequest, replies=ComparisonResponse)
async def handle_comparison(ctx: Context, sender: str, msg: ComparisonRequest) -> None:
    ctx.logger.info(f"Comparison from {sender}: {msg.scenario[:60]}...")
    engine = SimulationEngine(storage=ctx.storage)
    response = engine.compare(msg)
    await ctx.send(sender, response)