import click
from click.core import set_group_hook_state


def test_task_3_group_hook_state_feature():
    cmd = click.Command("demo")
    ctx = click.Context(cmd)
    result = set_group_hook_state(ctx, "mode", "fast")
    assert result == "fast"
    assert ctx.obj == {"mode": "fast"}
