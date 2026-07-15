#!/bin/bash

# Ensure verifier log directory exists
mkdir -p /logs/verifier

# Run tests and output the CTRF report
pytest /tests/test_outputs.py --ctrf /logs/verifier/ctrf.json -rA
EXIT_CODE=$?

# Write the final scalar reward (1 or 0) based on exit status
if [ $EXIT_CODE -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit $EXIT_CODE
