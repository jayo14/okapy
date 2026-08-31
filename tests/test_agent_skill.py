from pathlib import Path


def test_okepy_skill_structure_and_files():
    skill_dir = Path("skills/okepy")
    assert skill_dir.exists() and skill_dir.is_dir()

    skill_md = skill_dir / "SKILL.md"
    assert skill_md.exists()
    content = skill_md.read_text(encoding="utf-8")
    assert "name: okepy" in content
    assert "description:" in content
    assert "okepy create" in content
    assert "okepy doctor" in content
    assert "okepy init" in content
    assert "okepy add" in content
    assert "okepy diff" in content
    assert "okepy apply" in content
    assert "okepy context" in content

    refs_dir = skill_dir / "references"
    assert refs_dir.exists() and refs_dir.is_dir()
    assert (refs_dir / "overview.md").exists()
    assert (refs_dir / "detection-scaffolding.md").exists()
    assert (refs_dir / "feature-management.md").exists()
    assert (refs_dir / "declarative-state.md").exists()
    assert (refs_dir / "health-doctor.md").exists()
    assert (refs_dir / "agent-safety-verification.md").exists()
