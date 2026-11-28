#!/bin/bash
mkdir -p /logs/verifier
cp /tests/test_task_4_output_formatter_flag.py /workspace/repo/tests/
if PYTHONPATH=/workspace/repo/src pytest /workspace/repo/tests/test_task_4_output_formatter_flag.py; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
