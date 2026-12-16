#!/usr/bin/env bash
# Runs every script in order against a local MySQL 8 and stores the result of each in ./output
# Usage: ./run_all.sh [mysql user] [extra mysql args...]     e.g. ./run_all.sh root -p
cd "$(dirname "$0")"
USER_NAME=${1:-root}; shift
for f in sql/*.sql; do
  name=$(basename "$f" .sql)
  echo "Running $name ..."
  mysql -u "$USER_NAME" "$@" --table < "$f" > "output/${name}_output.txt" 2>&1 || { echo "FAILED: $f"; cat "output/${name}_output.txt"; exit 1; }
done
echo "Done. See ./output"
