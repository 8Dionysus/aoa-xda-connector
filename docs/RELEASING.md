# Releasing `aoa-xda-connector`

This is the owner-local route for the single consolidated `v0.1.0`
source-only GitHub Release. It is not a runtime deployment procedure, an
`aoa-evals` proof procedure, or a package-registry publication route. The
dated changelog has one canonical section; superseded same-day release
material is preserved in the task-local corpus and reconciliation ledger.

## Preconditions

Start from a clean isolated release-prep worktree based on the current
`origin/main`. Reconcile the complete first-parent history before drafting the
release; the candidate must not be derived from a stale successor snapshot.
The candidate must keep the policy boundary closed: source access is `public`,
media policy is `none`, and downloads remain disabled.

The consumer binds to the exact live provider handoff and identities:
`aoa-kag@v0.5.0` peels to
`f46f146cc79a26fa81ad0f400b9c5774df293e57`; the reusable KAG action is pinned
to that same immutable source commit, blob SHA-1
`70df507f883dd6bf669aaa15d0808a623eccb6b4`, and content SHA-256
`4f6e18947e00a818d6c2efcd93381c7eb710aa5481933deeb399c300e9a8a8d5`; and
`aoa-stats@v0.2.0` peels to
`88ff38b1b38eef939f2c5b4541cbe8363a05fc8d`. These identities were
independently checked against the exact provider handoff, report, wake,
recovery closure, and live GitHub state before consumer preparation.

## Preparation and landing

Run `python scripts/release_check.py --release-prep` with the exact
`aoa-stats@v0.2.0` checkout exposed through `AOA_STATS_ROOT`. Run the connector
validator, local stats-port validator, local eval-port validator, tests, CLI
smoke checks, and the package wheel/sdist build. Build outputs belong in
task-local temporary artifact state and are evidence only.

Open a release-prep PR from the isolated branch, wait for the required checks,
repair any failure on that branch, and land it through GitHub. After landing,
fast-forward the canonical local `main` to the exact remote commit and rerun
the same gates. The repository release scripts are authoritative for this
owner; the workspace SDK may report this repository as unknown until it is
admitted to that registry, which is not a reason to mutate the SDK here.

The final landed consolidation commit is included in the task-local
first-parent ledger as the source carrier for this unified release item. Its
exact SHA and PR are recorded after merge; the canonical changelog accounts
for its release metadata and does not invent a new product version.

## Cleanup and publication

After landed-main gates pass, delete only the three Releases and remote tag
refs listed in the immutable pretruth for publication date 2026-08-23. Preserve
all captured bodies, tag-scoped changelogs, tag objects, peeled commits, merged
PRs, reports, and pre-campaign refs. Then run the owner-local
`scripts/release_publish.py --dry-run` on exact clean landed `main`, followed
by its confirmed mode. The route creates only the approved annotated tag
`v0.1.0` on that commit and one source-only latest GitHub Release whose body is
derived from the sole dated `CHANGELOG.md` section. It never creates another
version and never force-pushes `main`.

There is no package-registry publication, release asset upload, SBOM claim,
SLSA claim, Cosign claim, or external artifact-registry admission in this
release. A local artifact trust read may therefore be `unknown` or
`no_registry_record`; that result must remain visible rather than being
converted into a green attestation. GitHub-generated source archives are not
treated as signed release assets.

Do not use `aoa release publish --all-due` for this owner-local route. The
workspace release audit can be run as an additional read-only check; an
unknown-owner result is evidence of registry scope, not permission to change
another repository.

## Post-publication and recovery

Run `scripts/release_publish.py --postpublish` and verify the annotated tag
object and peeled commit, GitHub Release state, latest marker, exact release
body, empty asset list, local/remote synchronization, and attestation endpoint
result. Confirm local `main` is clean and points at the landed commit; confirm
all pre-campaign refs remain byte-for-byte preserved.

If publication fails after the tag is pushed, preserve the tag and diagnose the
release operation; never move or recreate an approved tag. Rollback means
stopping publication or fixing release metadata, not rewriting source history.
None of these checks proves runtime health, live-source coverage, proof
acceptance, or human acceptance.
