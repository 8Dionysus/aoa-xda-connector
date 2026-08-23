# Releasing `aoa-xda-connector`

This is the owner-local route for a source-only GitHub Release. It is not a
runtime deployment procedure, an `aoa-evals` proof procedure, or a package
registry publication route. The current corrective successor is `v0.1.2`;
the previously published `v0.1.0` and `v0.1.1` tags and Releases remain
immutable history.

## Preconditions

Start from a clean isolated release-prep worktree based on the current
`origin/main`. Reconcile the first-parent history before drafting the release;
the candidate must not be derived from a stale Wave-1 snapshot. The release
must keep the policy boundary closed: source access is `public`, media policy
is `none`, and downloads remain disabled.

The consumer pins the exact published provider refs `aoa-kag@v0.5.2` at
`8136d3eb629da28cea1206d13a8f1df52ee14739` and `aoa-stats@v0.2.2` at
`f119805cda69b3edeb2a4c5e407368d70e68650d`. The reusable KAG action is a
separate immutable identity: source commit
`cc0ba190c932921f1e23dff4536229f359275f8a`, action blob SHA-1
`70df507f883dd6bf669aaa15d0808a623eccb6b4`, and action content SHA-256
`4f6e18947e00a818d6c2efcd93381c7eb710aa5481933deeb399c300e9a8a8d5`. These
provider, action, and stats refs were independently checked before this
consumer revalidation proceeded; the action identity is not substituted for
the KAG provider release identity.

## Preparation and landing

Run `python scripts/release_check.py --release-prep` with the exact
`aoa-stats@v0.2.2` checkout exposed through `AOA_STATS_ROOT`. Run the
connector validator, local stats-port validator, local eval-port validator,
tests, CLI smoke checks, and the package wheel/sdist build. The build output
belongs in task-local temporary artifact state and is evidence only.

Open a release-prep PR from the isolated branch, wait for the required checks,
repair any failure on that branch, and land it through GitHub. After landing,
fast-forward the canonical local `main` to the exact remote commit and rerun
the same gates. The repository's release scripts are authoritative for this
owner; the workspace SDK may report this repository as unknown until it is
admitted to that registry, which is not a reason to mutate the SDK here.

## Publication

Run the owner-local `scripts/release_publish.py --dry-run` on the exact clean
landed `main`, then run its confirmed publish mode. The route creates only the
approved annotated tag `v0.1.2` on that commit and a source-only GitHub Release
whose body is derived from the canonical `CHANGELOG.md`. It refuses to move or
recreate the existing `v0.1.0` or `v0.1.1` tags or Releases.

There is no package-registry publication, release asset upload, SBOM claim,
SLSA claim, Cosign claim, or external artifact-registry admission in this
release. A local artifact trust read may therefore be `unknown` or
`no_registry_record`; that result must remain visible rather than being
converted into a green attestation. GitHub-generated source archives are not
treated as signed release assets.

Do not use `aoa release publish --all-due` for this owner-local route. The
workspace release audit can be run as an additional read-only admission check;
an unknown-owner result is evidence of registry scope, not permission to
change another repository.

## Post-publication and recovery

Run `scripts/release_publish.py --postpublish` and verify the tag object and
peeled commit, GitHub Release state, latest marker, exact release body, empty
asset list, and attestation endpoint result. Confirm the local canonical
`main` is clean and still points at the landed commit.

If publication fails after the tag is pushed, preserve the tag and diagnose the
release operation; never move or recreate an approved tag. Rollback means
stopping publication or fixing the release metadata, not rewriting source
history. None of these checks proves runtime health, live-source coverage,
proof acceptance, or human acceptance.
