# AOA-XDA-D-0003: Exact `aoa-stats` v0.2.1 Consumer Revalidation

## Status

Accepted for `v0.1.1`.

## Context

The published XDA connector baseline `v0.1.0` was validated against the
previous `aoa-stats@v0.2.0` provider commit. The stats provider subsequently
published `v0.2.1` at immutable commit
`339ecb2db22ac4552fa88756b650896ebbff5b56`. The local XDA measurement
contract and reference packet remain semantically unchanged, but the consumer
CI and release gates must name and check the exact current provider commit.

The connector's source policy remains deliberately narrow: public access only,
no media, downloads disabled, offline fixture-first execution, and no login,
account, private, attachment, write, reply, broad-crawl, or internal-search
route. The shared stats grammar and cross-owner federation remain owned by
`aoa-stats`.

## Decision

Publish the corrective consumer successor `v0.1.1` from the exact landed
`main` commit. Pin CI and the owner release gate to
`aoa-stats@v0.2.1` at
`339ecb2db22ac4552fa88756b650896ebbff5b56`, after independently confirming
that the published `v0.2.1` tag peels to that commit. Revalidate the unchanged
local stats port through that exact checkout.

Do not rewrite, move, or recreate `v0.1.0`. Do not expand XDA account-visible
or media-bearing capability, upload package artifacts, promote an artifact
registry record, or imply runtime, proof, delivery, or human-acceptance
evidence from this source-only correction.

## Consequences

- Future CI and release-prep runs fail closed if the stats checkout is not the
  exact published `v0.2.1` commit.
- The local XDA measurement remains a public, reference-only structural ratio;
  the provider revalidation does not change its population, privacy posture,
  or authority ceiling.
- `v0.1.1` is release-worthy because it changes the executable consumer
  contract and immutable provider identity, even though the measurement
  semantics do not change.
- Artifact trust, runtime health, central proof, delivery closure, and human
  acceptance remain separate claims requiring their own owner evidence.
