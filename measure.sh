#!/bin/bash
# usage: bash measure.sh 주소
fail=0
for i in $(seq 1 50); do
  code=$(curl -s -o /dev/null -m 1 -w "%{http_code}" "$1")
  printf '%s ' "$code"
  if [ "$code" != 200 ]; then fail=$((fail+1)); fi
  sleep 0.2
done
echo
echo "total=50 fail=$fail"
