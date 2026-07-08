"""ForgeSimulator — scenario simulation and testing for the ForgeResonance stack."""

import asyncio
import os
from datetime import datetime, timezone
from uuid import uuid4

from dotenv import load_dotenv
from uagents import Agent, Context, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    EndSessionContent,
    TextContent,
    chat_protocol_spec,
)

from models.requests import ComparisonRequest, OperationMode, SimulationRequest
from protocols.feedback import feedback_proto
from protocols.simulation import simulation_proto
from utils.simulation_engine import AGENT_VERSION, SimulationEngine

load_dotenv()

try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

AGENT_NAME = os.getenv("AGENT_NAME", "forge-simulator")
AGENT_SEED = os.getenv("AGENT_SEED_PHRASE", "forge_simulator_seed_v1")
AGENT_PORT = int(os.getenv("AGENT_PORT", "8010"))

agent = Agent(
    name=AGENT_NAME,
    seed=AGENT_SEED,
    port=AGENT_PORT,
    mailbox=True,
    publish_agent_details=True,
)

chat_proto = Protocol(spec=chat_protocol_spec)


@chat_proto.on_message(ChatMessage)
async def handle_chat(ctx: Context, sender: str, msg: ChatMessage) -> None:
    await ctx.send(
        sender,
        ChatAcknowledgement(
            timestamp=datetime.now(timezone.utc),
            acknowledged_msg_id=msg.msg_id,
        ),
    )
    text = "".join(i.text for i in msg.content if isinstance(i, TextContent))
    if not text.strip():
        text = "Simulate a ForgeResonance funnel for launching an AI product"

    ctx.logger.info(f"Human simulation request: {text[:80]}...")

    engine = SimulationEngine(storage=ctx.storage)
    compare_mode = any(w in text.lower() for w in ("compare", "versus", "vs", "options", "alternative"))

    if compare_mode:
        response = engine.compare(
            ComparisonRequest(scenario=text, mode=OperationMode.HUMAN.value)
        )
        reply = response.human_summary or f"Recommended: {response.recommended_option_id}"
    else:
        response = engine.simulate(
            SimulationRequest(
                scenario=text,
                mode=OperationMode.HUMAN.value,
                request_id=str(uuid4()),
            )
        )
        reply = response.human_summary or response.result.scenario

    await ctx.send(
        sender,
        ChatMessage(
            timestamp=datetime.now(timezone.utc),
            msg_id=uuid4(),
            content=[
                TextContent(type="text", text=reply),
                EndSessionContent(type="end-session"),
            ],
        ),
    )


@chat_proto.on_message(ChatAcknowledgement)
async def handle_ack(ctx: Context, sender: str, msg: ChatAcknowledgement) -> None:
    pass


@agent.on_event("startup")
async def on_startup(ctx: Context) -> None:
    ctx.logger.info(f"ForgeSimulator v{AGENT_VERSION}")
    ctx.logger.info(f"Agent address: {agent.address}")


agent.include(chat_proto, publish_manifest=True)
agent.include(simulation_proto, publish_manifest=True)
agent.include(feedback_proto, publish_manifest=True)

if __name__ == "__main__":
    agent.run()