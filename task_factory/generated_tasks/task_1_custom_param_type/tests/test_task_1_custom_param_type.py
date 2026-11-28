import click
from click.testing import CliRunner
from click.types import EvenIntParamType

def test_even_int_param_type():
    @click.command()
    @click.option("--num", type=EvenIntParamType())
    def cmd(num):
        click.echo(f"OK:{num}")

    runner = CliRunner()
    res_ok = runner.invoke(cmd, ["--num", "4"])
    assert res_ok.exit_code == 0
    assert "OK:4" in res_ok.output

    res_bad = runner.invoke(cmd, ["--num", "3"])
    assert res_bad.exit_code != 0
    assert "not an even integer" in res_bad.output