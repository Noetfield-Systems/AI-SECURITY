# Agent Authorization Regression Workbench — market and system specification v2

## Ideal customer profile
Agent platform security or engineering leads with actual tool authorization backlog; AI infrastructure vendors and security integrators. Target a bounded integration, not another governance dashboard.

## Commercial offer and unit economics
Scoped tool authorization and replay-control engineering assessment, proposed US$3,500; remediation by agreed scope. Reuse existing AEGIS/Clinic delivery only under authorized boundaries. Verify buyer authority, exact scope, actual budget and direct delivery costs before contracting. Record net contribution after compute, partner cost and founder labor. No assumed revenue or speculative hosting.

## Benchmark and reuse matrix — 2026-12-05
- [OWASP agent security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html): Adversarial regression and independent authorization. Documented benchmark, not measured parity.
- [MCP](https://modelcontextprotocol.io/specification/): Protocol authorization boundaries. Documented benchmark, not measured parity.
- [OPA](https://github.com/open-policy-agent/opa): Policy evaluation. Documented benchmark, not measured parity.
- [SPIFFE](https://spiffe.io/): Workload identity. Documented benchmark, not measured parity.
- [OWASP DevSecOps](https://owasp.github.io/DevSecOpsGuideline/2-Process/2-2-Develop/2-2-5-AI-Agent-and-MCP-Security/): Scope, identity and audit. Documented benchmark, not measured parity.

## Architecture
Trusted workload identity → verified scoped grant → independent policy decision → atomic replay reservation → bounded execution → signed outcome evidence. Current evaluator only compares local claims, not actual authorization.

## Acceptance metrics
Unauthorized candidate allow, false denial, missing scenarios, exact policy revision, expiry/audience/replay coverage, concurrent replay and actual independently read-back effects.

## Current deliverable
Run `python workbench.py fixtures/workbench.json` and `python -m unittest discover -s tests -v`. Local evidence only.

## Production qualification
Run labeled cases against OPA and current evaluator; integrate existing identity verifier and durable atomic nonce reservation, then test a real allowed/denied tool effect without production credentials. Preserve existing execution authority and independent verification. Track outreach, accepted scope, delivery and paid receipts separately.
