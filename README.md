# volunteer-agent-helloworld

> **Intentionally minimal** reference implementation for our CS5 Final Project 3 (AWS Microservices + CI/CD + Auto-Scaling). This is a *conceptual scaffold*, not a substitute for the production project.

## Why This Exists

Our team's Final Project has 9 phases, 11 microservices, AWS auto-scaling, and a CI/CD pipeline with computational formulas. This hello-world repo strips all of that away to expose the **architectural skeleton**:

- 3 mock tools = single-responsibility microservices pattern
- `run_agent` = orchestrator pattern
- `[trace]` prints = observability layer
- `__main__` assert = CI gate / smoke test

If you're stuck on Lab Phase 4–9 and the framework feels overwhelming, come back here, run this in 30 seconds, and the pattern becomes clear.

## How This Maps to the Full Project

| This hello-world | Final Project 3 (AWS) |
|---|---|
| `check_distance(zip)` function | Distance microservice (Lambda / EC2) |
| `match_role(age, desc)` function | Role matching microservice |
| `compose_recommendation(role, dist)` function | Recommendation aggregator |
| `run_agent(...)` function | Orchestrator (API Gateway / Step Functions) |
| `[trace]` print statements | CloudWatch logs / X-Ray traces |
| `__main__` assert | CI/CD smoke test in CodePipeline |
| Hard-coded zip table | DynamoDB / RDS lookup |
| In-memory dict | Auto-scaled service mesh |

**The pattern is identical. The complexity is what differs.**

## How to Run

```bash
python volunteer_agent.py
```

Expected output (reasoning trace + recommendation):

```
[trace] About to call check_distance('94110')...
[trace] About to call match_role(age=65, description='low energy')...
[trace] About to call compose_recommendation(role='Home Visit Care', distance=8)...
{'role': 'Home Visit Care', 'reason': '...', 'next_action': '...'}
```

The smoke test in `if __name__ == "__main__"` asserts that a 65-year-old in zip 94110 with "low energy" routes to "Home Visit Care".

## Real-World Context

Simplified scenario based on Tzu Chi USA's volunteer recruitment for the Hunters Point district of San Francisco (~6,800 households served). The production system would integrate with:
- Real distance APIs (Google Maps / Mapbox)
- Role matching ML models
- CRM contact records (volunteer coordinator)
- SMS/email notification pipelines

## Limitations (Intentional)

This repo deliberately does NOT include:
- AWS deployment
- Real REST endpoints / network calls
- Auto-scaling
- CI/CD pipeline
- Database
- Authentication
- Logging beyond `print`
- Tests beyond a single `assert`

These are the components added in the Final Project. **This repo is purely the conceptual frame.**

## For Teammates

If a Lab phase is blocking you, the architectural pattern here should clarify what each component is supposed to do. The production version replaces these Python function calls with service calls — the **shape of the system is the same**.
