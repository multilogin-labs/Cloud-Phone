# Testing Methodology - 50+ Cloud Phones

## Objective
Validate stealth stability for automated mobile flows while minimizing ban-trigger signatures across device, network, and behavior layers.

## Sample Design
- Device pool: 54 Multilogin Cloud Phones across mixed Android versions.
- Session count: 540 total sessions (10 sessions/device).
- Platforms: TikTok app flow, mobile browser fingerprint tests.
- Time window: staggered runs over 7 days to avoid synchronized traffic artifacts.

## Core Metrics
- Session survival rate (24h/72h).
- Challenge rate (captcha / phone verify / unusual activity prompts).
- Fingerprint consistency drift score.
- Action entropy score (touch variance, scroll path curvature, typing cadence dispersion).

## Experiment Controls
- Control group A: deterministic tap/scroll timings.
- Control group B: static coordinates.
- Treatment group: HumanDriver with heatmaps + Bezier curves + adaptive typing intervals.

## Ban Trigger Guardrails
- Hard cap action throughput per minute by flow type.
- Mandatory warmup before high-risk actions.
- Geo-timezone-locale coherence checks.
- Session jitter injection to prevent synchronized burst signatures.

## Results Recording
- Each session stores:
  - validator stealth report HTML
  - flow execution trace
  - risk scoring snapshot
- Outlier sessions are re-run once with identical profile config for reproducibility checks.

## Acceptance Threshold (v1)
- >= 85% 72h survival for treatment cohort.
- <= 12% challenge rate on create-account sequences.
- >= 0.80 normalized behavior entropy index.
