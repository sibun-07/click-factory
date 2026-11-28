#!/bin/bash
mkdir -p /logs/verifier
cp /tests/test_task_5_option_conflict_rule.py /workspace/repo/tests/
if PYTHONPATH=/workspace/repo/src pytest /workspace/repo/tests/test_task_5_option_conflict_rule.py; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
