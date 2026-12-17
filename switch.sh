#!/bin/bash
# usage: bash switch.sh green   (or blue)
cd "$(dirname "$0")"
if docker exec proxy wget -qO- -T 2 "http://$1:5000/health" | grep -q '"status":"ok"'; then
  sed -i "s#http://[a-z]*:5000#http://$1:5000#" deploy/default.conf
  docker exec proxy nginx -s reload > /dev/null 2>&1
  echo "switched to $1"
else
  echo "health check failed: keep current target"
  exit 1
fi
