# AOA-XDA-D-0004: Exact `aoa-kag` v0.5.2 Consumer Revalidation

## Status

Accepted for `v0.1.2`.

## Context

The published XDA successor `v0.1.1` was released before the final KAG
provider repair. Its executable CI contract still named the older
`aoa-kag@v0.5.0` provider identity and its generated local family was built
before the final KAG provider. The provider spine subsequently published
`aoa-stats@v0.2.2` at
`f119805cda69b3edeb2a4c5e407368d70e68650d`, and KAG published `v0.5.2` at
`8136d3eb629da28cea1206d13a8f1df52ee14739` after revalidating that exact
stats provider.

The KAG reusable action is a separate input, not an alias for the KAG release:
its source commit is
`cc0ba190c932921f1e23dff4536229f359275f8a`, its action blob is
`70df507f883dd6bf669aaa15d0808a623eccb6b4`, and its decoded content digest
is `4f6e18947e00a818d6c2efcd93381c7eb710aa5481933deeb399c300e9a8a8d5`.

## Decision

Publish the corrective consumer successor `v0.1.2` from the exact landed
`main` commit. Pin the provider contract to KAG `v0.5.2` and the stats
provider to `v0.2.2`, while pinning the reusable KAG action to its separately
verified immutable source commit and content identity. Regenerate the
repository-local KAG family with the final KAG generator and keep the
generated records derived rather than authoritative.

The scheduled compatibility canary pins `aoa-stats` exactly but may retain
the other scheduled sibling inputs as moving, as stated by the canary owner
contract. This is compatibility evidence for that run, not immutable release
proof, artifact admission, runtime health, or human acceptance.

Do not rewrite or move `v0.1.0` or `v0.1.1`. Do not broaden the XDA public-only,
media-free, download-disabled boundary; publish no package, runtime, proof,
or artifact claim from this source-only correction.

## Consequences

- Release-prep fails closed unless the exact stats checkout and both the KAG
  provider and separate action declarations match the final published refs.
- The generated KAG family is refreshed against the exact final provider and
  remains a derived source-linked consumer surface.
- The release is release-worthy because it changes executable provider/action
  identity, generated consumers, and the owner release contract, even though
  the connector's local measurement semantics do not change.
- XDA artifact trust remains owner-local evidence. A source-only release with
  no XDA artifact registry record retains `unknown`/`no_registry_record` rather
  than borrowing KAG or stats artifact verdicts.
- Runtime, central proof, delivery, closure, and human acceptance remain
  separate claims requiring their own evidence.
