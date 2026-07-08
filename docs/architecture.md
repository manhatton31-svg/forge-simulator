# Architecture

## Overview

ForgeSimulator tests strategies, funnels, and agent compositions in simulated environments before live execution.

## Components

```
agent.py                → uAgent entry (chat + protocols)
simulators/
  funnel_simulator.py   → Per-stage outcome prediction
  strategy_simulator.py → Option comparison + delta value
utils/
  simulation_engine.py  → Orchestrates simulate + compare
  learning.py           → Calibration from actual outcomes
protocols/
  simulation.py         → ForgeSimulationProtocol
  feedback.py           → ForgeSimulatorFeedbackProtocol
```

## Data Flow

```
Scenario → SimulationRequest → funnel_simulator → SimulationResponse
                                      ↓
              Strategist/Orchestrator consume actions + insights

Options → ComparisonRequest → strategy_simulator → ComparisonResponse
                                      ↓
              Delta value insight + recommended option
```