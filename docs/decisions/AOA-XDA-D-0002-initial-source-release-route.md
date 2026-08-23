# AOA-XDA-D-0002: Initial Source Release Route

## Status

Accepted for `v0.1.0`.

## Context

`aoa-xda-connector` had no published baseline or owner-local release route.
The repository is a public-source connector skeleton, while runtime,
cross-repository proof, shared stats grammar, and artifact trust remain owned
by other repositories. The release campaign also identified an unsafe mismatch:
the source registry accepted account-visible and media-bearing values even
though the source and storage policies forbid those routes.

## Decision

Publish `v0.1.0` as a source-only GitHub Release from the exact landed `main`
commit. Use the repository-owned release check and publish scripts as the
authoritative route. A local wheel and sdist build are validation evidence only;
this repository does not publish to a package registry or claim package
artifact admission.

Close the policy mismatch before publication by admitting only `public` access
and `none` media, with invalid account-visible or media-bearing values rejected
at registry and plan construction boundaries.

Bind consumer validation to the exact published provider refs
`aoa-kag@v0.5.0` and `aoa-stats@v0.2.0`. Do not use the workspace-wide
`--all-due` route, and do not broaden this release into runtime health, proof,
human acceptance, or full XDA coverage.

## Consequences

- The release is installable as source and inspectable through its GitHub
  changelog, tag, and release metadata.
- Package build hashes can detect local build regressions but are not registry
  publication or artifact trust attestations.
- Runtime deployment, live XDA behavior, proof verdicts, and human acceptance
  remain explicit non-claims until their owners provide separate evidence.
- The release route is local to this repository until it is admitted to a
  broader owner registry.
