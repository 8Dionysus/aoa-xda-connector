# Changelog

All notable changes to `aoa-xda-connector` are documented here. This project
uses a source-only GitHub Release route; the changelog is the human-first
release record, not a commit dump or a runtime health report.

## [Unreleased]

Reserved for changes after `v0.1.2`.

## [0.1.2] - 2026-08-23

### Summary

- Corrective source release revalidating the XDA connector against the exact
  final `aoa-kag@v0.5.2` provider and `aoa-stats@v0.2.2` provider.
- Preserves the public-only, media-free, download-disabled source boundary and
  the reference-only local measurement semantics.
- Keeps `v0.1.0` and `v0.1.1` immutable while publishing the successor required
  to carry the corrected provider, action, and generated-consumer contract.

### Added

- Decision record `AOA-XDA-D-0004` for exact KAG provider revalidation and the
  separate reusable-action identity.
- Explicit CI declarations for KAG provider `v0.5.2` at commit
  `8136d3eb629da28cea1206d13a8f1df52ee14739`, KAG action source commit
  `cc0ba190c932921f1e23dff4536229f359275f8a`, action blob
  `70df507f883dd6bf669aaa15d0808a623eccb6b4`, and action content digest
  `4f6e18947e00a818d6c2efcd93381c7eb710aa5481933deeb399c300e9a8a8d5`.

### Changed

- CI and `scripts/release_check.py` now require the exact published
  `aoa-kag@v0.5.2` and `aoa-stats@v0.2.2` provider commits, while checking the
  KAG action identity separately.
- Release metadata advances to `v0.1.2`; the owner release route still
  creates only a source-only GitHub Release with no uploaded assets.
- The compatibility canary pins `aoa-stats` to the exact final provider while
  retaining its documented moving-sibling boundary; this is not immutable
  release proof.
- The local KAG family is regenerated with the final KAG provider builder and
  remains a derived source-linked record surface.

### Fixed

- Removed the stale KAG provider and action assumptions from the XDA consumer
  CI and release-prep route.
- Repaired the exact-current generated KAG family drift reproduced against the
  final KAG provider without hand-editing generated readers.
- Kept provider, action, artifact, runtime, proof, delivery, closure, and
  acceptance claims separate.

### Deprecated

- None. The prior `v0.1.0` and `v0.1.1` releases remain supported as immutable
  historical source evidence and are not rewritten.

### Removed

- No connector capability or policy route is removed. Account, private,
  attachment, media, download, write, reply, broad-crawl, and internal-search
  routes remain outside the admitted contract.

### Security

- Source access remains `public`, media policy remains `none`, downloads remain
  disabled, and default execution remains offline and read-only.
- The provider and reusable action are independently pinned to immutable
  identities; no moving or stale KAG input is admitted by the release gate.
- No package-registry, XDA artifact-admission, runtime, or proof claim is
  created by this source-only release. Unknown/no-registry-record artifact
  evidence remains visible.

### Validation

- Exact final KAG owner-family generation, validation, assembly, and the exact
  `aoa-stats@v0.2.2` local stats-port validation are run against clean task-local
  checkouts.
- Owner connector validation, focused contract tests, full test suite, CLI
  doctor/policy/fixture/index/graph/eval smoke routes, local eval-port
  inspection, release-prep, GitHub CI, tag identity, release body, latest
  marker, and empty-asset checks are run by the release handoff.
- Artifact verdicts, runtime health, proof, delivery closure, and human
  acceptance remain reported separately rather than inferred from green source
  validation.

### Notes

- This is a release-worthy consumer correction, not a local stats semantic
  change: the ten-occurrence reference measurement, ratio-of-sums aggregation,
  missing/unknown/stale vocabulary, source revision requirement, and authority
  ceiling remain unchanged.
- Local wheel and sdist outputs are temporary validation evidence only. GitHub
  source archives are not signed release assets.
- Live XDA coverage, account-visible behavior, media retrieval, runtime health,
  central eval proof, artifact admission, delivery, closure, and human
  acceptance are not established by this source release.

### First-Parent Reconciliation

Previous release boundary: `v0.1.1` at `166a166f59bf819232a10e0046ee17a6a801542e`.
First-parent range: `v0.1.1..HEAD`.

| Range | Human release entry | Classification and reason |
| --- | --- | --- |
| `v0.1.1..HEAD` | Exact `aoa-kag@v0.5.2` consumer revalidation | One bounded corrective successor scope: exact provider and action identities, generated-family repair, release metadata, decision rationale, and source-only artifact boundaries. The exact landed commit and PR are recorded in the execution handoff. |

## [0.1.1] - 2026-08-23

### Summary

- Corrective source release revalidating the XDA connector against the exact
  published `aoa-stats@v0.2.1` provider commit.
- Preserves the existing public-only, media-free, download-disabled source
  boundary and the reference-only local measurement semantics.
- Keeps `v0.1.0` immutable while publishing the successor required to carry
  the corrected executable provider contract.

### Added

- Decision record `AOA-XDA-D-0003` for exact provider-before-consumer
  revalidation and the bounded successor route.
- Exact provider identity in the owner release output: tag `v0.2.1`, tag
  object `45ec36ced2117bc387e3bd51fa1af52c2e70f83c`, peels to commit
  `339ecb2db22ac4552fa88756b650896ebbff5b56`.

### Changed

- CI and `scripts/release_check.py` now require
  `aoa-stats@v0.2.1` at commit
  `339ecb2db22ac4552fa88756b650896ebbff5b56`.
- Release metadata advances to `v0.1.1`; the owner release route still
  creates only a source-only GitHub Release with no uploaded assets.
- The first-parent reconciliation gate now binds the successor to the
  immutable `v0.1.0` boundary instead of copying the initial release's ledger
  into a corrective release.
- The local KAG family is regenerated from the changed source tree; it remains
  a derived source-linked record surface and does not replace authored meaning.

### Fixed

- Removed the stale current-provider assumption in the XDA consumer CI and
  release-prep route without changing the local stats question or packet.
- Kept provider-before-consumer ordering evidence exact: the published
  provider commit is checked before the consumer successor is landed.

### Deprecated

- None. The prior `v0.1.0` release remains supported as immutable historical
  source evidence and is not rewritten.

### Removed

- No connector capability or policy route is removed. Account, private,
  attachment, media, download, write, reply, broad-crawl, and internal-search
  routes remain outside the admitted contract.

### Security

- Source access remains `public`, media policy remains `none`, downloads remain
  disabled, and default execution remains offline and read-only.
- The consumer now rejects a moving or stale `aoa-stats` checkout by exact
  commit identity.
- No package-registry, SBOM, SLSA/in-toto, Sigstore/Cosign, artifact-admission,
  runtime, or proof claim is created by this source-only release.

### Validation

- Exact `aoa-stats@v0.2.1` local stats-port validation passes, with the
  unchanged XDA reference packet retaining its public/reference-only posture.
- Owner connector validation, full test suite, CLI doctor and policy checks,
  fixture/index/graph/eval smoke routes, local eval-port inspection, KAG
  generated-family parity, release-prep, GitHub CI, tag identity, release
  body, latest marker, and empty-asset checks are run by the release handoff.
- Artifact verdicts, runtime health, proof, delivery closure, and human
  acceptance remain reported separately rather than inferred from green source
  validation.

### Notes

- This is a release-worthy consumer correction, not a stats semantic change:
  the ten-occurrence reference measurement, ratio-of-sums aggregation,
  missing/unknown/stale vocabulary, source revision requirement, and authority
  ceiling remain unchanged.
- Local wheel and sdist outputs are temporary validation evidence only. GitHub
  source archives are not signed release assets.
- Live XDA coverage, account-visible behavior, media retrieval, runtime health,
  central eval proof, artifact admission, delivery, closure, and human
  acceptance are not established by this source release.

### First-Parent Reconciliation

Previous release boundary: `v0.1.0` at `58a53f69bd4ecb2d40a24534bd42f0ce0148367b`.
First-parent range: `v0.1.0..HEAD`.

| Range | Human release entry | Classification and reason |
| --- | --- | --- |
| `v0.1.0..HEAD` | Exact `aoa-stats@v0.2.1` consumer revalidation | One bounded corrective successor scope: immutable provider pin, release-gate contract, release metadata, decision rationale, and regenerated derived KAG records. The exact landed commit and PR are recorded in the execution handoff; the release carrier is not presented as a separate product change. |

## [0.1.0] - 2026-08-22

### Summary

- First public source release of the independent XDA connector skeleton.
- Provides a fixture-first, deterministic pipeline for parsing sanitized public
  XDA-like HTML, normalizing posts, extracting claims, building local keyword
  and claim graphs, and rendering evidence-bearing answer packets.
- Preserves explicit conflict, freshness, applicability, warning, source
  traceability, and insufficient-evidence vocabulary across the connector
  surfaces.
- Establishes a source-only GitHub Release contract with a first-parent
  reconciliation ledger, exact provider pins, local package-build evidence,
  and owner-local preflight and post-publication checks.

### Added

- Public XDA source policy, bounded seed profile, sanitized starter fixture,
  storage boundary, parser/normalizer/index/graph/claim/answer skeleton, JSON
  schemas, CLI, local eval port, local stats port, and install guidance.
- Source registry and crawl-plan validation for the closed release boundary:
  only `access=public` and `media_policy=none` are admitted, with download
  default disabled.
- Owner-local `scripts/release_check.py` and `scripts/release_publish.py` for
  source-only release preparation, exact landed-main verification, annotated
  tag creation, GitHub Release creation, and post-publication inspection.
- Decision record `AOA-XDA-D-0002`, which fixes the release route and records
  why package-registry publication and broader owner claims are out of scope.
- Provider compatibility references to the published tags `aoa-kag@v0.5.0`
  and `aoa-stats@v0.2.0`.

### Changed

- The repository-local KAG family moved from early local records to the
  canonical generated v2 and portable v3 families, including source-linked
  return, owner-family provenance, shard manifests, and migration receipts.
- CI now checks out complete history, uses the exact published KAG action
  commit for `v0.5.0`, validates against the exact `aoa-stats@v0.2.0` commit,
  and runs the release-prep gate.
- Development tooling now declares the `build` dependency needed to produce
  reproducible local wheel and sdist validation outputs.
- Release documentation distinguishes source, CI, artifact-read, tag,
  publication, post-publication, runtime, proof, and acceptance evidence.

### Fixed

- Closed the account-visible/media-policy contradiction identified during
  release reconciliation. Account-visible sources and media-bearing values
  now fail at both source registration and crawl-plan construction instead of
  being accepted as unsupported future capability.
- Added regression tests for the rejected account and media modes and made the
  route manifest state the same machine-readable boundary.
- Pinned generated KAG consumer validation to immutable refs of the published
  provider releases rather than stale historical commits.

### Deprecated

- The former implicit acceptance of `account_visible`, `thumbnails`,
  `documents`, and `all` is deprecated by removal from the admitted contract;
  callers must use public, media-free sources.
- Live XDA expansion remains deferred until a separately bounded seed run and
  runtime owner route are explicitly admitted.

### Removed

- No public capability is removed from a prior release because this is the
  first published baseline.
- No account, attachment, download, private-source, hidden-API, write-route,
  broad-crawl, or internal-search behavior is introduced as a side effect of
  this release.

### Security

- Source policy forbids login, account, conversations, attachments,
  downloads, writes, hidden APIs, broad crawling, and XDA internal search.
- Default execution remains offline and read-only; generated state stays
  outside Git through the documented storage roots.
- Exact immutable provider refs reduce moving-input risk in CI and release
  validation.
- Local package hashes are validation evidence only. This release intentionally
  makes no SBOM, SLSA/in-toto, Sigstore/Cosign, package-registry, or artifact
  trust admission claim; missing registry or attestation evidence remains
  visible as such.

### Validation

- Owner validator checks required files and directories, JSON schemas, heavy
  artifact exclusions, policy text, eval-port ownership, and Markdown command
  hygiene.
- Local stats-port validation uses the exact published `aoa-stats@v0.2.0`
  provider checkout; local eval-port checks preserve `aoa-evals` as proof
  owner.
- Unit and integration tests exercise parsing, normalization, policy routes,
  fixture materialization, claim relations, and answer packets.
- CLI doctor, policy, fixture, index, graph, and eval commands remain
  fixture-first and no-network by default.
- Release-prep and post-publication gates check version surfaces, first-parent
  ledger coverage, exact provider refs, clean landed `main`, annotated tag and
  peeled commit identity, release body, latest marker, empty asset list, and
  attestation endpoint status.

### Notes

- Compatibility starts at `0.1.0`; there is no prior published package or
  migration path. Consumers should treat the public source policy and JSON
  schemas as the initial contract and pin this tag.
- The release is a source-only GitHub Release. A locally built wheel and sdist
  may be inspected by the release report, but neither is uploaded or admitted
  through a package registry.
- Deployment and observability evidence are limited to source/release
  metadata and owner-local checks. The XDA runtime is not claimed healthy,
  active, deployed, or reachable by this release.
- Recovery is conservative: an approved tag is never moved or recreated. If a
  post-tag release operation fails, preserve the tag and repair only the
  release metadata through the owner route.
- This release does not claim complete XDA coverage, live-source correctness,
  attachment or account support, answer quality, runtime acceptance, proof
  acceptance, or human acceptance.
- `aoa-xda-connector` is not yet an owner admitted to the workspace-wide SDK
  release registry; the local route remains authoritative for this release.

### First-Parent Reconciliation

Every first-parent commit from the unreleased range is accounted for below.
Generated index and provenance refreshes are identified rather than silently
collapsed. The release-prep metadata itself is outside this product-range
ledger and is bound by the execution report after landing.

| # | First-parent commit | PR | Human release entry | Classification and reason |
| --- | --- | --- | --- | --- |
| 1 | `0901eb59ad7815689f156134ed7bf083f732e4be` | — | Initial public method, code, schema, and fixture skeleton | Product capability; establishes the connector proof surface and public-safe fixture. |
| 2 | `9869dc063e30d8d20dc94cef997176f6acb06bc3` | #1 | Local KAG provider home | Product capability; adds source-linked local KAG ownership and navigation. |
| 3 | `edcd6981e5091cf9bdf13702d0a1ebb5550bccb8` | #2 | Repo-local KAG indexes | Generated churn grouped under the KAG family; consumer-visible index availability is retained. |
| 4 | `b736baad754eb6b9035dd01e08bb415efbab1145` | — | Bounded operator source planning | Product capability; adds an explicit no-network planning route without broad crawling. |
| 5 | `39342d5f87470c0564c605ef6a38694e76d570b4` | #3 | KAG index generated refresh | Generated churn grouped with KAG provenance; refresh keeps the committed family coherent. |
| 6 | `98b9c32e98110ca2032a92558fb4369714d7ff2c` | #4 | KAG source return, index, and validator backfill | Product and generated change; strengthens source return and validation while refreshing derived records. |
| 7 | `19cb8da351f8396b360d2bc3385a6e7d5f24ac69` | #5 | Malformed KAG JSON validator test | Internal hardening; protects the validator boundary without adding user-facing connector capability. |
| 8 | `755fbd504556f3508613dafda49d366c4fc26e1a` | #6 | KAG parity hosted gate | Product/CI boundary; makes generated KAG parity a hosted validation concern and refreshes its records. |
| 9 | `f0a2ba364db170e6198361741c4dd3688e242de1` | #7 | Deterministic immutable KAG action pin | Security and reproducibility fix; makes the CI consumer input immutable and refreshes generated provenance. |
| 10 | `200f019ae6d3827c06046c9a61286584988bf7d4` | #8 | Repository KAG index family | Product and generated change; adds the repository-level index family used by downstream navigation. |
| 11 | `0bce839df06edba50553fb34ca758716792b05f6` | #9 | Canonical seven-file KAG family | Product and generated change; establishes the canonical family shape and its owner-linked records. |
| 12 | `e7d1c7d8cc659b6643e6c5fe050d3c693e43253b` | #10 | Local stats port and reference packet | Product/docs and generated change; adds structural traceability measurement without taking shared stats or proof ownership. |
| 13 | `45dc97667c104f17b71fcd13978de5172e5c4c8d` | #11 | Portable v3 KAG family and migration receipt | Product and generated migration; replaces v2 monoliths with portable shards and records the migration boundary. |
| 14 | `0d6f2574088cc64717a858f88edc7e3db7e98d05` | #12 | Accepted aoa-kag owner-family DAG pin | Product/provenance and generated change; binds the current source to the accepted owner-family graph. |
