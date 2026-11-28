from click.core import resolve_env_precedence

def test_resolve_env_precedence(monkeypatch):
    monkeypatch.setenv("FIRST_VAR", "")
    monkeypatch.setenv("SECOND_VAR", "from_second")
    assert resolve_env_precedence(["FIRST_VAR", "SECOND_VAR"], default="fallback") == "from_second"
    assert resolve_env_precedence(["MISSING_VAR"], default="fallback") == "fallback"
