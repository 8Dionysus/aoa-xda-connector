# Changelog

All notable changes to `aoa-xda-connector` are documented here. This project
uses a source-only GitHub Release route; the changelog is the human-first
release record, not a commit dump or a runtime health report.

## [Unreleased]

Reserved for changes after `v0.1.0`.

## [0.1.0] - 2026-08-23

### Summary

- Consolidated the three same-day campaign Releases and their corrective
  successor material into one canonical source release at the exact landed
  `main` commit.
- First public source release of the independent XDA connector skeleton:
  fixture-first parsing and normalization of sanitized public XDA-like HTML,
  claim extraction, local keyword and claim graphs, and evidence-bearing answer
  packets.
- Preserves explicit conflict, freshness, applicability, warning, source
  traceability, insufficient-evidence, and reference-only measurement
  vocabulary across the connector surfaces.
- Keeps the public-only, media-free, download-disabled boundary and the
  source-only release contract while reconciling the full first-parent and
  superseded-release corpus.

### Added

- Public XDA source policy, bounded seed profile, sanitized starter fixture,
  storage boundary, parser/normalizer/index/graph/claim/answer skeleton, JSON
  schemas, CLI, local eval port, local stats port, and install guidance.
- Source registry and crawl-plan validation for the closed release boundary:
  only `access=public` and `media_policy=none` are admitted, with downloads
  disabled by default.
- Owner-local `scripts/release_check.py` and `scripts/release_publish.py` for
  source-only release preparation, exact landed-main verification, annotated
  tag creation, GitHub Release creation, and post-publication inspection.
- Decision records `AOA-XDA-D-0002`, `AOA-XDA-D-0003`, and `AOA-XDA-D-0004`,
  preserving the initial source-release route, exact stats-provider
  revalidation, and exact KAG-provider/action revalidation rationale.
- Final provider declarations bound to the live provider identities:
  `aoa-kag@v0.5.0` at peeled commit
  `f46f146cc79a26fa81ad0f400b9c5774df293e57`, its reusable action at the same
  immutable source commit with blob SHA-1
  `70df507f883dd6bf669aaa15d0808a623eccb6b4` and content SHA-256
  `4f6e18947e00a818d6c2efcd93381c7eb710aa5481933deeb399c300e9a8a8d5`, and
  `aoa-stats@v0.2.0` at peeled commit
  `88ff38b1b38eef939f2c5b4541cbe8363a05fc8d`.

### Changed

- The repository-local KAG family moved from early local records to the
  canonical generated v2 and portable v3 families, including source-linked
  return, owner-family provenance, shard manifests, and migration receipts.
- CI checks complete history, uses the exact final published KAG action source
  commit, validates against the exact final provider commits, and runs the
  release-prep gate on the pull-request head.
- Development tooling declares the `build` dependency needed to produce
  reproducible local wheel and sdist validation outputs.
- Release metadata is consolidated to `0.1.0`; the owner route creates only a
  source-only GitHub Release with no uploaded assets.
- The local stats question remains reference-only: the ten-occurrence
  measurement, ratio-of-sums aggregation, missing/unknown/stale vocabulary,
  source-revision requirement, and authority ceiling are unchanged.
- Release documentation keeps source, CI/merge, artifact-read, tag,
  publication, post-publication, runtime, proof, delivery, closure, and
  acceptance evidence separate.

### Fixed

- Closed the account-visible/media-policy contradiction identified during
  release reconciliation. Account-visible sources and media-bearing values
  fail at both source registration and crawl-plan construction instead of
  being accepted as unsupported future capability.
- Added regression coverage for rejected account and media modes and made the
  route manifest state the same machine-readable boundary.
- Replaced moving or stale provider assumptions in the XDA consumer CI and
  release-prep route with the exact current provider/action identities above.
- Preserved provider-before-consumer ordering evidence: the provider Release,
  tag object, peeled commit, report, wake, and closure were checked before this
  consumer was prepared.
- Repaired exact-current generated KAG family drift through the owner builder,
  without hand-editing generated readers, and kept the contract-test surface.
- Kept provider, action, artifact, runtime, proof, delivery, closure, and
  acceptance claims separate.

### Deprecated

- The former implicit acceptance of `account_visible`, `thumbnails`,
  `documents`, and `all` is deprecated by removal from the admitted contract;
  callers must use public, media-free sources.
- Live XDA expansion remains deferred until a separately bounded seed run and
  runtime owner route are explicitly admitted.

### Removed

- No public connector capability or policy route is removed by this
  consolidation. Account, private, attachment, media, download, write,
  reply, broad-crawl, and internal-search routes remain outside the admitted
  contract.
- The cleanup removes only the three same-day campaign Release/tag objects
  named by the immutable pretruth; their bodies, tag-scoped changelogs,
  reports, refs, and reconciliation evidence remain preserved in the
  task-local historical corpus.

### Security

- Source policy forbids login, account, conversations, attachments, downloads,
  writes, hidden APIs, broad crawling, and XDA internal search.
- Default execution remains offline and read-only; generated state stays
  outside Git through the documented storage roots.
- Exact immutable provider and reusable-action identities reduce moving-input
  risk in CI and release validation; the action identity is not substituted
  for the provider release identity.
- This source-only release makes no package-registry, SBOM, SLSA/in-toto,
  Sigstore/Cosign, XDA artifact-admission, runtime, or proof claim. Unknown or
  no-registry-record artifact evidence remains visible as such.

### Validation

- The owner validator checks required files and directories, JSON schemas,
  heavy artifact exclusions, policy text, eval-port ownership, and Markdown
  command hygiene.
- Exact provider checkouts are used for local stats-port validation; the local
  eval-port remains an `aoa-evals` proof-owner surface.
- Unit and integration tests exercise parsing, normalization, policy routes,
  fixture materialization, claim relations, answer packets, and the release
  contract.
- CLI doctor, policy, fixture, index, graph, and eval commands remain
  fixture-first and no-network by default.
- Release-prep and post-publication gates check all version surfaces, the
  17-entry first-parent ledger, exact provider/action refs, clean landed
  `main`, annotated tag and peeled commit identity, release body, latest
  marker, empty asset list, and attestation endpoint status.
- Artifact verdicts, runtime health, semantic proof, transport delivery,
  closure, downstream acceptance, and human acceptance are reported
  separately rather than inferred from green source validation.

### Notes

- Compatibility starts at `0.1.0`; there is no prior published package or
  migration path. Consumers should treat the public source policy and JSON
  schemas as the initial contract and pin this tag.
- This is a source-only GitHub Release. A locally built wheel and sdist may be
  inspected by the release report, but neither is uploaded or admitted through
  a package registry. GitHub source archives are not signed release assets.
- Deployment and observability evidence are limited to source/release metadata
  and owner-local checks. The XDA runtime is not claimed healthy, active,
  deployed, or reachable by this release.
- This release does not claim complete XDA coverage, live-source correctness,
  attachment or account support, answer quality, runtime acceptance, proof
  acceptance, delivery acceptance, or human acceptance.
- `aoa-xda-connector` is not yet an owner admitted to the workspace-wide SDK
  release registry; the local route remains authoritative for this release.
- Recovery remains conservative: the approved replacement tag is created only
  after landed-main gates and exact cleanup checks; no main history is
  rewritten and no force-push is used.

### Historical Correction Reconciliation

- The captured `v0.1.1` body and tag-scoped changelog recorded a corrective
  `aoa-stats@v0.2.1` contract: tag object
  `45ec36ced2117bc387e3bd51fa1af52c2e70f83c`, peeled commit
  `339ecb2db22ac4552fa88756b650896ebbff5b56`, decision record
  `AOA-XDA-D-0003`, exact provider-before-consumer ordering, generated-family
  refresh, and the unchanged local reference measurement. Those historical
  facts are retained here as superseded evidence; the final consumer pin is
  the current `aoa-stats@v0.2.0` identity above.
- The captured `v0.1.2` body and tag-scoped changelog recorded a corrective
  `aoa-kag@v0.5.2` provider commit
  `8136d3eb629da28cea1206d13a8f1df52ee14739`, reusable-action source commit
  `cc0ba190c932921f1e23dff4536229f359275f8a`, action blob SHA-1
  `70df507f883dd6bf669aaa15d0808a623eccb6b4`, action content SHA-256
  `4f6e18947e00a818d6c2efcd93381c7eb710aa5481933deeb399c300e9a8a8d5`,
  `aoa-stats@v0.2.2` commit
  `f119805cda69b3edeb2a4c5e407368d70e68650d`, decision record
  `AOA-XDA-D-0004`, generated-family repair, and the same claim boundaries.
  These are preserved as historical corrective inputs; the final provider
  pins are the exact live `v0.5.0` and `v0.2.0` identities above.
- At capture time the successor notes said the earlier Releases were
  immutable. The authorized cleanup supersedes those same-day Release/tag
  objects only after the final source was landed and verified; it preserves
  every captured body, tag-scoped changelog, report, tag object, peeled
  commit, PR, limitation, validation result, and non-claim in the immutable
  task-local corpus and line ledger.
- Repeated headings, wrapper metadata, duplicate snapshots, generated index
  refresh descriptions, and version-carrier wording are intentionally mapped
  to the fuller unified items rather than silently discarded.

### First-Parent Reconciliation

The complete campaign history below accounts for every first-parent commit from
the initial connector commit through the exact landed consolidation head. The
pre-campaign base is the parent of the first row; generated index and
provenance refreshes are identified rather than silently collapsed. Merged PRs
and non-PR first-parent commits are both retained.

Campaign first-parent base: `0901eb59ad7815689f156134ed7bf083f732e4be^`.
First-parent range: `0901eb59ad7815689f156134ed7bf083f732e4be..HEAD` (inclusive start).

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
| 15 | `58a53f69bd4ecb2d40a24534bd42f0ce0148367b` | #13 | Initial v0.1.0 source-release route | Product/release capability; establishes the source-only owner route, policy gates, release scripts, decision record, initial canonical changelog, and generated-family refresh. |
| 16 | `166a166f59bf819232a10e0046ee17a6a801542e` | #14 | Superseded exact aoa-stats v0.2.1 consumer correction | Corrective provider contract and generated refresh; historical pin and provider-before-consumer evidence are retained, while the unified release binds the final live v0.2.0 provider. |
| 17 | `83acc575f3ec249fcefafa28e6a55a5b7620435e` | #15 | Superseded exact aoa-kag v0.5.2 consumer/action correction | Corrective provider/action contract, generated-family repair, decision record, and release-contract tests; historical identities are retained, while the unified release binds the final live v0.5.0 provider/action. |
