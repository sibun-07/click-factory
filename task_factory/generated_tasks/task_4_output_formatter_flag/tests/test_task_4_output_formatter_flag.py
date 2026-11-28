from click.formatting import format_output_payload


def test_task_4_output_formatter_flag_feature():
    data = {"b": 2, "a": 1}
    assert format_output_payload(data, as_json=True) == '{"a": 1, "b": 2}'
    assert format_output_payload(data, as_json=False) == "b=2, a=1"
