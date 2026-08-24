#!/usr/bin/env python3
"""Run the owner-local source-release gate for aoa-xda-connector."""

from __future__ import annotations

import hashlib
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RELEASE_VERSION = "0.1.0"
RELEASE_TAG = f"v{RELEASE_VERSION}"
RECONCILIATION_START_COMMIT = "0901eb59ad7815689f156134ed7bf083f732e4be"
MIN_FIRST_PARENT_COMMIT_COUNT = 17
KAG_TAG = "v0.5.0"
KAG_COMMIT = "f46f146cc79a26fa81ad0f400b9c5774df293e57"
KAG_ACTION_COMMIT = "f46f146cc79a26fa81ad0f400b9c5774df293e57"
KAG_ACTION_BLOB_SHA1 = "70df507f883dd6bf669aaa15d0808a623eccb6b4"
KAG_ACTION_CONTENT_SHA256 = "4f6e18947e00a818d6c2efcd93381c7eb710aa5481933deeb399c300e9a8a8d5"
STATS_TAG = "v0.2.0"
STATS_COMMIT = "88ff38b1b38eef939f2c5b4541cbe8363a05fc8d"
FIRST_PARENT_SCOPE = f"{RECONCILIATION_START_COMMIT}..HEAD"
RELEASE_HEADINGS = (
    "### Summary",
    "### Added",
    "### Changed",
    "### Fixed",
    "### Deprecated",
    "### Removed",
    "### Security",
    "### Validation",
    "### Notes",
    "### First-Parent Reconciliation",
)


def run(
    command: list[str],
    *,
    input_text: str | None = None,
    extra_env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
    source_path = str(ROOT / "src")
    env["PYTHONPATH"] = source_path + os.pathsep + env.get("PYTHONPATH", "")
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        command,
        cwd=ROOT,
        env=env,
        input=input_text,
        capture_output=True,
        text=True,
    )


def fail(message: str) -> None:
    raise SystemExit(f"release_check: FAIL: {message}")


def output(command: list[str], *, extra_env: dict[str, str] | None = None) -> str:
    result = run(command, extra_env=extra_env)
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "no command output"
        fail(f"{' '.join(command)}\n{detail}")
    return result.stdout.strip()


def load_version() -> str:
    with (ROOT / "pyproject.toml").open("rb") as handle:
        return str(tomllib.load(handle)["project"]["version"])


def extract_release_section(changelog: str, version: str = RELEASE_VERSION) -> str:
    pattern = re.compile(rf"^## \[{re.escape(version)}\] - \d{{4}}-\d{{2}}-\d{{2}}\s*$", re.M)
    match = pattern.search(changelog)
    if match is None:
        fail(f"CHANGELOG.md is missing a dated [{version}] section")
    next_heading = re.search(r"^## \[", changelog[match.end() :], re.M)
    end = match.end() + next_heading.start() if next_heading else len(changelog)
    return changelog[match.start() : end].strip()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_release_surfaces() -> str:
    version = load_version()
    if version != RELEASE_VERSION:
        fail(f"pyproject.toml version is {version!r}, expected {RELEASE_VERSION!r}")

    init_text = (ROOT / "src" / "aoa_xda_connector" / "__init__.py").read_text(encoding="utf-8")
    if not re.search(rf'^__version__\s*=\s*["\']{re.escape(RELEASE_VERSION)}["\']\s*$', init_text, re.M):
        fail("src/aoa_xda_connector/__init__.py is not synchronized to the release version")

    manifest = (ROOT / "connector" / "manifests" / "connector_manifest.yaml").read_text(encoding="utf-8")
    if f"release_version: {RELEASE_VERSION}" not in manifest or f"release_tag: {RELEASE_TAG}" not in manifest:
        fail("connector manifest is missing the exact release version and tag")

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if "## [Unreleased]" not in changelog:
        fail("CHANGELOG.md must retain [Unreleased]")
    section = extract_release_section(changelog)
    for heading in RELEASE_HEADINGS:
        if heading not in section:
            fail(f"release section is missing {heading}")
    if not re.search(r"^### Summary\s*\n\s*- \S", section, re.M):
        fail("release section must contain a Summary bullet")
    if f"Campaign first-parent base: `{RECONCILIATION_START_COMMIT}^`" not in section:
        fail("release section does not identify the campaign first-parent base")
    if f"First-parent range: `{RECONCILIATION_START_COMMIT}..HEAD` (inclusive start)" not in section:
        fail("release section does not identify the current first-parent range")
    start_commit = run(["git", "rev-parse", RECONCILIATION_START_COMMIT])
    if start_commit.returncode != 0 or start_commit.stdout.strip() != RECONCILIATION_START_COMMIT:
        observed = start_commit.stdout.strip() or start_commit.stderr.strip()
        fail(f"campaign first-parent start commit is unavailable: {observed}")
    range_count = run(["git", "rev-list", "--first-parent", "--count", FIRST_PARENT_SCOPE])
    if range_count.returncode != 0 or not range_count.stdout.strip().isdigit():
        detail = range_count.stdout.strip() or range_count.stderr.strip()
        fail(f"release range first-parent count is unavailable: {detail}")
    first_parent_count = int(range_count.stdout.strip()) + 1
    if first_parent_count < MIN_FIRST_PARENT_COMMIT_COUNT:
        fail(
            f"release range has fewer than {MIN_FIRST_PARENT_COMMIT_COUNT} first-parent commits: "
            f"{first_parent_count}"
        )

    banner = f"> Current release: `{RELEASE_TAG}`. See [CHANGELOG](CHANGELOG.md) for release notes."
    if banner not in (ROOT / "README.md").read_text(encoding="utf-8"):
        fail("README.md is missing the exact current-release banner")

    releasing = (ROOT / "docs" / "RELEASING.md").read_text(encoding="utf-8")
    if "source-only GitHub Release" not in releasing:
        fail("docs/RELEASING.md must declare the source-only route")

    source_module = (ROOT / "src" / "aoa_xda_connector" / "sources" / "__init__.py").read_text(encoding="utf-8")
    if 'ACCESS_MODES = {"public"}' not in source_module or 'MEDIA_POLICIES = {"none"}' not in source_module:
        fail("source module is not closed to public-only and media-free operation")

    route_policy = (ROOT / "connector" / "manifests" / "route_allowlist.yaml").read_text(encoding="utf-8")
    if "access_modes:\n  - public" not in route_policy or "media_policies:\n  - none" not in route_policy:
        fail("route allowlist is missing the machine-readable public/none boundary")

    workflow = (ROOT / ".github" / "workflows" / "validate.yml").read_text(encoding="utf-8")
    declarations = {
        "AOA_KAG_PROVIDER_TAG": KAG_TAG,
        "AOA_KAG_PROVIDER_COMMIT": KAG_COMMIT,
        "AOA_KAG_ACTION_COMMIT": KAG_ACTION_COMMIT,
        "AOA_KAG_ACTION_BLOB_SHA1": KAG_ACTION_BLOB_SHA1,
        "AOA_KAG_ACTION_CONTENT_SHA256": KAG_ACTION_CONTENT_SHA256,
        "AOA_STATS_PROVIDER_TAG": STATS_TAG,
        "AOA_STATS_PROVIDER_COMMIT": STATS_COMMIT,
    }
    for name, value in declarations.items():
        if f"{name}: {value}" not in workflow:
            fail(f"CI is missing the exact {name} declaration")
    if f"8Dionysus/aoa-kag/.github/actions/repo-local-kag-index@{KAG_ACTION_COMMIT}" not in workflow:
        fail("CI is not pinned to the separate exact aoa-kag action source commit")
    if f"ref: {STATS_COMMIT}" not in workflow:
        fail("CI is not pinned to the exact published aoa-stats provider commit")
    if "6a79e62c7d20b6b11406dee78f409ada4a51bb3f" in workflow:
        fail("CI retains the stale aoa-kag action pin")

    return section


def build_distribution() -> list[dict[str, str]]:
    with tempfile.TemporaryDirectory(prefix="aoa-xda-release-") as temporary:
        output_dir = Path(temporary)
        result = run(
            [
                sys.executable,
                "-m",
                "build",
                "--no-isolation",
                "--wheel",
                "--sdist",
                "--outdir",
                str(output_dir),
            ]
        )
        if result.returncode != 0:
            detail = result.stderr.strip() or result.stdout.strip() or "no command output"
            fail(f"local wheel/sdist build failed\n{detail}")
        artifacts = []
        for path in sorted(output_dir.iterdir()):
            if path.suffix not in {".whl", ".gz"}:
                continue
            artifacts.append({"name": path.name, "sha256": sha256_file(path), "bytes": str(path.stat().st_size)})
        if not any(item["name"].endswith(".whl") for item in artifacts):
            fail("local build did not produce a wheel")
        if not any(item["name"].endswith(".tar.gz") for item in artifacts):
            fail("local build did not produce an sdist")
        return artifacts


def stats_root() -> Path:
    explicit = os.environ.get("AOA_STATS_ROOT")
    candidates = [Path(explicit).expanduser()] if explicit else [ROOT / ".deps" / "aoa-stats"]
    for candidate in candidates:
        if (candidate / "scripts" / "validate_stats_protocol.py").is_file():
            provider_head = run(["git", "-C", str(candidate), "rev-parse", "HEAD"])
            if provider_head.returncode != 0 or provider_head.stdout.strip() != STATS_COMMIT:
                observed = provider_head.stdout.strip() or provider_head.stderr.strip()
                fail(f"AOA_STATS_ROOT is not the exact published {STATS_TAG} commit: {observed}")
            return candidate
    fail(f"exact aoa-stats provider checkout is unavailable; set AOA_STATS_ROOT to {STATS_TAG}")


def worktree_status() -> str:
    raw = output(["git", "status", "--porcelain", "--untracked-files=all"])
    allowed_dependency_prefix = "?? .deps/aoa-stats"
    return "\n".join(
        line for line in raw.splitlines() if not line.startswith(allowed_dependency_prefix)
    )


def run_owner_validators() -> None:
    commands = [
        [sys.executable, "-B", "scripts/validate_connector.py"],
        [sys.executable, "-B", "scripts/validate_local_stats_port.py"],
        [sys.executable, "-B", "-m", "pytest", "-q"],
        [sys.executable, "-B", "-m", "aoa_xda_connector.cli", "doctor"],
        [sys.executable, "-B", "-m", "aoa_xda_connector.cli", "policy", "check"],
        ["git", "diff", "--check"],
    ]
    provider = stats_root()
    for command in commands:
        result = run(command)
        if result.returncode != 0:
            detail = result.stderr.strip() or result.stdout.strip() or "no command output"
            fail(f"{' '.join(command)}\n{detail}")


def verify_clean_synced_main(*, prep: bool) -> str:
    status = worktree_status()
    if status:
        fail(f"tracked or untracked worktree changes remain:\n{status}")
    fetch = run(["git", "fetch", "--tags", "origin"])
    if fetch.returncode != 0:
        detail = fetch.stderr.strip() or fetch.stdout.strip() or "no command output"
        fail(f"origin fetch failed\n{detail}")
    head = output(["git", "rev-parse", "HEAD"])
    if prep:
        ancestor = run(["git", "merge-base", "--is-ancestor", "refs/remotes/origin/main", head])
        if ancestor.returncode != 0:
            fail(f"release-prep HEAD is not based on current origin/main: {head}")
        return head
    branch = output(["git", "branch", "--show-current"])
    if branch != "main":
        fail(f"release gate must run on main, found {branch!r}")
    origin_main = output(["git", "rev-parse", "refs/remotes/origin/main"])
    if head != origin_main:
        fail(f"main is not synchronized with origin/main: {head} != {origin_main}")
    return head


def verify_release_candidate(*, prep: bool) -> tuple[str, str, list[dict[str, str]]]:
    section = verify_release_surfaces()
    head = verify_clean_synced_main(prep=prep)
    run_owner_validators()
    artifacts = build_distribution()
    final_status = worktree_status()
    if final_status:
        fail(f"owner validators left worktree drift:\n{final_status}")
    return head, section, artifacts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release-prep", action="store_true", help="allow a clean branch descendant of origin/main")
    args = parser.parse_args()
    head, section, artifacts = verify_release_candidate(prep=args.release_prep)
    print(
        json.dumps(
            {
                "schema_version": "aoa_xda_connector_release_check_v1",
                "repo": "aoa-xda-connector",
                "version": RELEASE_VERSION,
                "tag": RELEASE_TAG,
                "head": head,
                "changelog_section_sha256": hashlib.sha256(section.encode("utf-8")).hexdigest(),
                "package_artifacts": artifacts,
                "provider_refs": {
                    "aoa-kag": {
                        "tag": KAG_TAG,
                        "commit": KAG_COMMIT,
                        "action": {
                            "source_commit": KAG_ACTION_COMMIT,
                            "blob_sha1": KAG_ACTION_BLOB_SHA1,
                            "content_sha256": KAG_ACTION_CONTENT_SHA256,
                        },
                    },
                    "aoa-stats": {"tag": STATS_TAG, "commit": STATS_COMMIT},
                },
                "reconciliation": {
                    "start_commit": RECONCILIATION_START_COMMIT,
                    "first_parent_scope": FIRST_PARENT_SCOPE,
                    "minimum_first_parent_commits": MIN_FIRST_PARENT_COMMIT_COUNT,
                },
                "source_only": True,
                "artifact_registry_promotion": False,
                "runtime_health": False,
                "proof": False,
                "acceptance": False,
                "passed": True,
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
