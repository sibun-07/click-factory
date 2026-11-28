#!/bin/bash
mkdir -p /logs/verifier
cp /tests/test_task_1_custom_param_type.py /workspace/repo/tests/
if PYTHONPATH=/workspace/repo/src pytest /workspace/repo/tests/test_task_1_custom_param_type.py; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
