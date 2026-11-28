import click
from click.core import validate_mutually_exclusive
from click.testing import CliRunner

def test_validate_mutually_exclusive():
    @click.command()
    @click.option("--fast", is_flag=True)
    @click.option("--safe", is_flag=True)
    @click.pass_context
    def run_cmd(ctx, fast, safe):
        validate_mutually_exclusive(ctx, ["fast", "safe"])
        click.echo("OK")

    runner = CliRunner()
    ok = runner.invoke(run_cmd, ["--fast"])
    assert ok.exit_code == 0

    bad = runner.invoke(run_cmd, ["--fast", "--safe"])
    assert bad.exit_code != 0
    assert "mutually exclusive" in bad.output
