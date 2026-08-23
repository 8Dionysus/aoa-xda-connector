#!/usr/bin/env python3
"""Publish and audit the exact owner-local aoa-xda-connector source release."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess

import release_check


ROOT = release_check.ROOT
RELEASE_VERSION = release_check.RELEASE_VERSION
RELEASE_TAG = release_check.RELEASE_TAG
SLUG = "8Dionysus/aoa-xda-connector"
RELEASE_DATE = "2026-08-23"


def fail(message: str) -> None:
    raise SystemExit(f"release_publish: FAIL: {message}")


def run(command: list[str], *, input_text: str | None = None) -> subprocess.CompletedProcess[str]:
    return release_check.run(command, input_text=input_text)


def output(command: list[str]) -> str:
    result = run(command)
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "no command output"
        fail(f"{' '.join(command)}\n{detail}")
    return result.stdout.strip()


def release_body() -> tuple[str, str]:
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    section = release_check.extract_release_section(changelog)
    summary = section.split("### Summary", 1)[1].split("### Added", 1)[0].strip()
    body = (
        f"Released: {RELEASE_DATE}\n\n"
        f"Canonical changelog: https://github.com/{SLUG}/blob/main/CHANGELOG.md\n\n"
        "## Highlights\n\n"
        f"{summary}\n\n"
        "## Full Release Notes\n\n"
        f"{section}\n"
    )
    return body, hashlib.sha256(body.encode("utf-8")).hexdigest()


def remote_ref(ref: str) -> str | None:
    result = run(["git", "ls-remote", "origin", ref])
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "no command output"
        fail(f"remote inspection failed for {ref}: {detail}")
    line = next((line for line in result.stdout.splitlines() if line.endswith(f"\t{ref}")), None)
    return line.split("\t", 1)[0] if line else None


def local_tag_identity() -> dict[str, str | None]:
    tag_ref = f"refs/tags/{RELEASE_TAG}"
    exists = run(["git", "show-ref", "--verify", "--quiet", tag_ref]).returncode == 0
    if not exists:
        return {"tag_object": None, "peeled_commit": None, "tag_type": None}
    tag_object = output(["git", "rev-parse", tag_ref])
    peeled = output(["git", "rev-parse", f"{tag_ref}^{{}}"])
    tag_type = output(["git", "cat-file", "-t", tag_ref])
    return {"tag_object": tag_object, "peeled_commit": peeled, "tag_type": tag_type}


def tag_identity(head: str) -> dict[str, str | None]:
    return {
        "tag_object": remote_ref(f"refs/tags/{RELEASE_TAG}"),
        "peeled_commit": remote_ref(f"refs/tags/{RELEASE_TAG}^{{}}"),
        "expected_commit": head,
    }


def gh_release(*, required: bool = True) -> dict | None:
    result = run(["gh", "api", f"repos/{SLUG}/releases/tags/{RELEASE_TAG}"])
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "no command output"
        if not required and ("404" in detail or "not found" in detail.casefold()):
            return None
        fail(f"GitHub Release lookup failed\n{detail}")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        fail(f"GitHub Release response was not JSON: {exc}")


def latest_release_tag() -> str | None:
    result = run(["gh", "release", "list", "--repo", SLUG, "--limit", "100", "--json", "tagName,isLatest"])
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "no command output"
        fail(f"GitHub latest marker lookup failed\n{detail}")
    try:
        rows = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        fail(f"GitHub release list response was not JSON: {exc}")
    return next((row.get("tagName") for row in rows if row.get("isLatest")), None)


def attestation_status() -> dict[str, object]:
    result = run(["gh", "api", f"repos/{SLUG}/attestations"])
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip()
        if "404" in detail or "not found" in detail.casefold():
            return {
                "status": "not_applicable",
                "http_status": 404,
                "reason": "source-only release has no published artifact attestation endpoint record",
            }
        return {"status": "unknown", "reason": detail or "attestation endpoint unavailable"}
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError:
        return {"status": "unknown", "reason": "attestation endpoint did not return JSON"}
    return {
        "status": "observed",
        "count": len(payload.get("attestations", [])) if isinstance(payload, dict) else None,
        "artifact_trust_admission": False,
    }


def assert_release_surfaces() -> tuple[str, str, str, list[dict[str, str]]]:
    head, _section, artifacts = release_check.verify_release_candidate(prep=False)
    body, body_sha = release_body()
    return head, body, body_sha, artifacts


def annotated_tag_payload(tag_object: str) -> dict[str, object]:
    result = run(["gh", "api", f"repos/{SLUG}/git/tags/{tag_object}"])
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "no command output"
        fail(f"annotated tag object lookup failed\n{detail}")
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        fail(f"annotated tag object response was not JSON: {exc}")
    return payload


def postpublish(head: str | None = None) -> dict[str, object]:
    local_head, body, body_sha, artifacts = assert_release_surfaces()
    if head is not None and local_head != head:
        fail(f"HEAD changed during postpublish audit: {local_head} != {head}")
    head = local_head
    identity = tag_identity(head)
    if not identity["tag_object"] or identity["peeled_commit"] != head:
        fail(f"remote tag does not point to landed main: {identity}")
    tag_payload = annotated_tag_payload(str(identity["tag_object"]))
    tag_target = tag_payload.get("object") if isinstance(tag_payload.get("object"), dict) else {}
    release = gh_release(required=True)
    assert release is not None
    latest = latest_release_tag()
    checks = {
        "annotated_tag": tag_payload.get("tag") == RELEASE_TAG,
        "tag_object_targets_head": tag_target.get("sha") == head and tag_target.get("type") == "commit",
        "tag_name": release.get("tag_name") == RELEASE_TAG,
        "published": bool(release.get("published_at")) and not release.get("draft") and not release.get("prerelease"),
        "latest": latest == RELEASE_TAG,
        "body_matches_canonical": release.get("body") == body,
        "assets_empty": release.get("assets") == [],
    }
    if not all(checks.values()):
        fail(
            json.dumps(
                {
                    "checks": checks,
                    "release_url": release.get("html_url"),
                    "latest": latest,
                    "body_sha256": body_sha,
                    "assets": release.get("assets"),
                },
                sort_keys=True,
            )
        )
    return {
        "schema_version": "aoa_xda_connector_postpublish_v1",
        "repo": "aoa-xda-connector",
        "version": RELEASE_VERSION,
        "tag": RELEASE_TAG,
        "head": head,
        "tag_identity": identity,
        "release_url": release.get("html_url"),
        "published_at": release.get("published_at"),
        "latest_marker": latest,
        "body_sha256": body_sha,
        "assets": [],
        "package_artifacts": artifacts,
        "attestation": attestation_status(),
        "checks": checks,
        "source_only": True,
        "artifact_registry_promotion": False,
        "runtime_health": False,
        "proof": False,
        "acceptance": False,
        "passed": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--confirm", action="store_true")
    mode.add_argument("--postpublish", action="store_true")
    args = parser.parse_args()

    head, body, body_sha, artifacts = assert_release_surfaces()
    if args.postpublish:
        print(json.dumps(postpublish(head), sort_keys=True))
        return 0

    remote_identity = tag_identity(head)
    local_identity = local_tag_identity()
    existing_release = gh_release(required=False)
    if any(remote_identity[key] for key in ("tag_object", "peeled_commit")) or local_identity["tag_object"]:
        fail(
            "approved tag already exists; refusing to move or recreate it: "
            + json.dumps({"remote": remote_identity, "local": local_identity}, sort_keys=True)
        )
    if existing_release is not None:
        fail(f"GitHub Release already exists for {RELEASE_TAG}; refusing to overwrite it")

    plan = {
        "schema_version": "aoa_xda_connector_release_publish_plan_v1",
        "repo": "aoa-xda-connector",
        "version": RELEASE_VERSION,
        "tag": RELEASE_TAG,
        "head": head,
        "body_sha256": body_sha,
        "package_artifacts": artifacts,
        "source_only": True,
        "uploaded_assets": [],
        "actions": [
            "create annotated tag at exact verified main",
            "push only the approved tag",
            "create a non-draft latest GitHub Release from canonical changelog",
        ],
    }
    if args.dry_run:
        print(json.dumps(plan, sort_keys=True))
        return 0

    tag = run(["git", "tag", "-a", RELEASE_TAG, "-m", f"aoa-xda-connector {RELEASE_TAG}", head])
    if tag.returncode != 0:
        detail = tag.stderr.strip() or tag.stdout.strip() or "no command output"
        fail(f"annotated tag creation failed\n{detail}")
    push = run(["git", "push", "origin", f"refs/tags/{RELEASE_TAG}"])
    if push.returncode != 0:
        detail = push.stderr.strip() or push.stdout.strip() or "no command output"
        fail(f"tag push failed after local tag creation; preserve local tag and diagnose\n{detail}")
    release = run(
        [
            "gh",
            "release",
            "create",
            RELEASE_TAG,
            "--repo",
            SLUG,
            "--verify-tag",
            "--title",
            f"aoa-xda-connector {RELEASE_TAG}",
            "--notes-file",
            "-",
            "--latest",
        ],
        input_text=body,
    )
    if release.returncode != 0:
        detail = release.stderr.strip() or release.stdout.strip() or "no command output"
        fail(f"GitHub Release publication failed after tag push; preserve tag and retry postpublish\n{detail}")
    print(json.dumps(postpublish(head), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
