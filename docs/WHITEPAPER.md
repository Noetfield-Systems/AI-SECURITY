# AI Security technical whitepaper v0.1

## Abstract
Agent action authorization requires trustworthy identity, explicit scope, audience, expiry, replay prevention and independently verified effects. The initial reference instrument evaluates explicit claims and request scope; it deliberately cannot authorize actions or verify signatures.

## Architecture
Trusted identity adapter → canonical signed claims → policy evaluation → atomic nonce reservation → scoped tool invocation → signed outcome receipt → independent readback. Maintain policy, identity and execution owners separately. No new scheduler, model router or identity provider.

## Threat model
Untrusted grant claims, resource and audience substitution, action escalation, stale permissions, replay, race conditions and misleading tool receipts. Local input can be forged; scope match is not identity verification. A future adapter must validate issuer, signature, audience, algorithm, expiration and revocation; use atomic durable nonce reservation before external effects and reconcile uncertain results without retry duplication.

## Evaluation
Labeled positive/negative cases, exact fixture hash and revision, independent policy baseline, concurrent replay tests and real authorized tool readback. Report false positives, false negatives, latency, coverage and cost. Do not claim certification or production authorization from synthetic tests.

## Economic thesis
Sell a scoped assessment of a real agent integration backlog, followed by remediation and ongoing verification when requested. Productize only repeatable paid needs. Separate research contributions, grants, employment and commercial cash.
