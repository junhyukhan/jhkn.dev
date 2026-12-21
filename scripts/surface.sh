#!/usr/bin/env bash
# Real-surface check: build the site, serve the build with `astro preview` on a free
# loopback port, and fetch the home page plus one page from each top-level section.
# Saves fetched pages to $VERIFY_EVIDENCE if set. Deploys nothing.
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
out="${VERIFY_EVIDENCE:-$(mktemp -d)}/jhkn.dev"
mkdir -p "$out"
cleanup() {
  kill "$srv" 2>/dev/null || true
  wait "$srv" || true
}

npm run build
port="$(python3 -c 'import socket; s = socket.socket(); s.bind(("127.0.0.1", 0)); print(s.getsockname()[1])')"
node_modules/.bin/astro preview --host 127.0.0.1 --port "$port" > "$out/preview.log" 2>&1 &
srv=$!
trap cleanup EXIT
for _ in $(seq 100); do
  curl -fsS -o /dev/null "http://127.0.0.1:$port/" 2>/dev/null && break
  sleep 0.2
done

fail=0
check() { # path, evidence file name
  local code
  code="$(curl -sS -o "$out/$2" -w '%{http_code}' "http://127.0.0.1:$port$1" 2>/dev/null)" || code=000
  if [[ $code == 200 ]] && grep -qi '<title>' "$out/$2"; then
    echo "ok   $1"
  else
    echo "FAIL $1: HTTP $code"; fail=1
  fi
}

check / index.html
for dir in dist/*/; do
  page="$(find "$dir" -name 'index.html' | sort | sed -n 1p)"
  [[ -n $page ]] || continue
  rel="${page#dist}"
  check "${rel%index.html}" "$(basename -- "$dir").html"
done
exit "$fail"
