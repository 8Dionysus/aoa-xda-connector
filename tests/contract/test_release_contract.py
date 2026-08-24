import importlib.util
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]


def load_release_check_module():
    path = REPO_ROOT / "scripts" / "release_check.py"
    spec = importlib.util.spec_from_file_location("release_check", path)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_release_contract_names_exact_provider_and_separate_action() -> None:
    release_check = load_release_check_module()
    workflow = (REPO_ROOT / ".github" / "workflows" / "validate.yml").read_text(
        encoding="utf-8"
    )

    assert release_check.RELEASE_VERSION == "0.1.0"
    assert release_check.RECONCILIATION_START_COMMIT == "0901eb59ad7815689f156134ed7bf083f732e4be"
    assert release_check.KAG_TAG == "v0.5.0"
    assert release_check.KAG_COMMIT == "f46f146cc79a26fa81ad0f400b9c5774df293e57"
    assert release_check.STATS_TAG == "v0.2.0"
    assert release_check.STATS_COMMIT == "88ff38b1b38eef939f2c5b4541cbe8363a05fc8d"
    assert (
        "8Dionysus/aoa-kag/.github/actions/repo-local-kag-index@"
        + release_check.KAG_ACTION_COMMIT
    ) in workflow
    assert f"AOA_KAG_PROVIDER_COMMIT: {release_check.KAG_COMMIT}" in workflow
    assert f"AOA_KAG_ACTION_BLOB_SHA1: {release_check.KAG_ACTION_BLOB_SHA1}" in workflow
    assert f"AOA_KAG_ACTION_CONTENT_SHA256: {release_check.KAG_ACTION_CONTENT_SHA256}" in workflow
    assert f"AOA_STATS_PROVIDER_COMMIT: {release_check.STATS_COMMIT}" in workflow
