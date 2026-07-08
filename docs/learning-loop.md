# Learning Loop

## Storage Keys

| Key | Purpose |
|-----|---------|
| `fsim_feedback_log` | Rolling feedback log (last 500) |
| `fsim_accuracy_stats` | Ratings + outcome sample count |
| `fsim_model_adjustments` | Proposed calibration changes |

## Feedback Flow

1. Send `FeedbackRequest` with rating and optional `actual_outcome`
2. Log entry; update accuracy stats
3. Compare predicted vs actual success — if drift > 15%, propose model adjustment

## Model Refinement (Phase 3)

Adjustments target:
- Agent `base_success` rates in `funnel_simulator.py`
- Constraint penalty weights
- Risk profile enrichment

Stored with `pending_review` for human oversight.