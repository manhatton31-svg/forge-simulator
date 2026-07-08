# ForgeSimulator

Simulation and scenario-testing agent for [Fetch.ai Agentverse](https://agentverse.ai).

## Capabilities

- **Scenario simulation** — multi-agent funnel and workflow outcome prediction
- **Strategy comparison** — delta value analysis across options
- **Data-grounded insights** — citations and historical pattern adjustment
- **Dual-mode I/O** — human reports and agentic structured results
- **Stack integration** — Strategist and Orchestrator action payloads
- **Learning loop** — calibrates models from actual execution outcomes

## Quick Start

```bash
git clone https://github.com/manhatton31-svg/forge-simulator.git
cd forge-simulator
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python agent.py
```

## Examples

```bash
python examples/simple_funnel_simulation_example.py
python examples/strategy_comparison_example.py
python examples/feedback_example.py
```

## Nine-Agent Stack

| Agent | Port | Role |
|-------|------|------|
| Economist | 8002 | Analysis |
| Orchestrator | 8003 | Coordination |
| Builder | 8004 | Implementation |
| Researcher | 8005 | Intelligence |
| Archivist | 8006 | Memory |
| Evolver | 8007 | Evolution |
| Deployer | 8008 | Deployment |
| Strategist | 8009 | Strategy |
| **Simulator** | **8010** | **Simulation** |

## Agentverse Registration

1. Set `AGENT_SEED_PHRASE` in `.env`
2. Run `python agent.py` — note address
3. Connect mailbox at [agentverse.ai](https://agentverse.ai)
4. Test: *"Simulate a ForgeResonance funnel for launching an AI product"*

## License

MIT