"""Tests for Lean Agent Skills manifest and template token budget."""

import os
import yaml

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def test_manifest_validity():
    manifest_path = os.path.join(REPO_ROOT, "manifest.yaml")
    assert os.path.exists(manifest_path)
    with open(manifest_path, "r", encoding="utf-8") as fp:
        data = yaml.safe_load(fp)
    assert data["name"] == "lean-agent-skills"
    assert "targets" in data
    assert "sources" in data
    source_repos = [s["repo"] for s in data["sources"]]
    assert "tmolavi/mcp-agent-skills-hub" in source_repos

def test_agents_template_token_budget():
    template_path = os.path.join(REPO_ROOT, "templates", "AGENTS.md")
    assert os.path.exists(template_path)
    with open(template_path, "r", encoding="utf-8") as fp:
        content = fp.read()
    # Approx 4 characters per token: template must stay under 250 tokens (~1000 chars)
    assert len(content) < 1000, f"Template too long ({len(content)} chars), violates lean token budget"
    assert "Doubt-Driven" in content
    assert "Anti-rationalization" in content
