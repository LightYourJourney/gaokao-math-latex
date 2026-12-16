"""An erratum has its own immutable Git object without changing the inventory pin."""

import copy
import io
import json
import csv
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.test_source_manifest import ROOT, artifact_fixture, git_blob_oid, source_fixture, write_pdfinfo
from manifest import canonical_json
from manifest_csv import render_manifest_csv
from source_manifest import (
    FetchContext, cache_directory, fetch_blob, main, materialization_status, verify_fetched_bytes
)


OLD = b"%PDF-base\n"
NEW = b"%PDF-erratum\n"


def _override(commit):
    original = artifact_fixture(OLD)
    return {
        "commit": commit,
        "git_blob_oid": git_blob_oid(NEW),
        "base_sha256": original["sha256"],
        "base_size_bytes": original["size_bytes"],
        "issue_id": "ISSUE-1523",
    }


class SourceOverrideTests(unittest.TestCase):
    def test_inventory_cli_checks_original_and_effective_commit(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "upstream"
            path = repo / "普通高考/2010/Tianjin.pdf"
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            self.git(repo, "remote", "add", "origin", "https://example.invalid/upstream")
            path.parent.mkdir(parents=True)
            path.write_bytes(OLD)
            self.git(repo, "add", ".")
            self.git(repo, "-c", "user.name=Test", "-c", "user.email=t@example.invalid",
                     "commit", "-qm", "original")
            base = self.git(repo, "rev-parse", "HEAD")
            path.write_bytes(NEW)
            self.git(repo, "-c", "user.name=Test", "-c", "user.email=t@example.invalid",
                     "commit", "-qam", "erratum")
            effective = self.git(repo, "rev-parse", "HEAD")
            path_to_manifest = Path(tmp) / "source-manifest.json"
            command = ["inventory", "--repo", str(repo), "--commit", base,
                       "--expect-total", "1", "--expect-root", "regular=1",
                       "--expect-root", "spring=0"]
            self.assertEqual(main(command + ["--output", str(path_to_manifest)]), 0)
            manifest = json.loads(path_to_manifest.read_text(encoding="utf8"))
            override = _override(effective)
            source = manifest["sources"][0]
            source.update(upstream_override=override, source_state="ready", artifact=artifact_fixture(NEW))
            path_to_manifest.write_text(canonical_json(manifest), encoding="utf8")
            self.assertEqual(main(command + ["--check", str(path_to_manifest)]), 0)
            check = copy.deepcopy(manifest)
            check["sources"][0]["upstream_override"]["git_blob_oid"] = git_blob_oid(b"%PDF-other\n")
            path_to_manifest.write_text(canonical_json(check), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "勘误.*blob"):
                main(command + ["--check", str(path_to_manifest)])
            self.assertEqual(path_to_manifest.read_text(encoding="utf8"), canonical_json(check))

    def test_fallback_reads_effective_commit_and_checks_effective_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "upstream"
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            source = source_fixture(OLD, upstream_override=_override("d" * 40),
                                    source_state="ready", artifact=artifact_fixture(NEW))
            context = FetchContext(commit="c" * 40, pdfinfo=write_pdfinfo(tmp), sleep=lambda _: None)
            urls = []

            def download(url, destination, limit, ctx):
                urls.append(url)
                destination.write_bytes(NEW if "/" + "d" * 40 + "/" in url else OLD)

            with mock.patch("source_manifest._download_http_to", side_effect=download):
                payload = fetch_blob(repo, source, cache_directory(repo), context).read_bytes()
            self.assertEqual(payload, NEW)
            self.assertEqual(len(urls), 1)
            self.assertIn("/" + "d" * 40 + "/", urls[0])
            self.assertEqual(verify_fetched_bytes(source, payload)["sha256"], artifact_fixture(NEW)["sha256"])
            with self.assertRaisesRegex(RuntimeError, "OID"):
                verify_fetched_bytes(source, OLD)

    def test_csv_exposes_original_pin_and_effective_version(self):
        source = source_fixture(OLD, upstream_override=_override("d" * 40),
                                source_state="ready", artifact=artifact_fixture(NEW))
        manifest = {"upstream": {"commit": "c" * 40}, "sources": [source]}
        row, = csv.DictReader(io.StringIO(render_manifest_csv(manifest)))
        self.assertEqual(row["inventory_commit"], "c" * 40)
        self.assertEqual(row["inventory_git_blob_oid"], git_blob_oid(OLD))
        self.assertEqual(row["effective_commit"], "d" * 40)
        self.assertEqual(row["effective_git_blob_oid"], git_blob_oid(NEW))
        self.assertEqual(row["source_sha256"], artifact_fixture(NEW)["sha256"])
        self.assertEqual(row["override_issue_id"], "ISSUE-1523")

    @staticmethod
    def git(repo, *arguments):
        return subprocess.check_output(["git", "-C", str(repo), *arguments], text=True).strip()
