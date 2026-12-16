#!/usr/bin/env bash
# Puts public/index.html on the members-only website (Cloudflare Workers with Cloudflare Access).
# The stories go online only while Cloudflare asks visitors to sign in. If it doesn't, they see an empty page.
set -euo pipefail
cd "$(dirname "$0")"

if [ -z "${CLOUDFLARE_API_TOKEN:-}" ] || [ -z "${CLOUDFLARE_ACCOUNT_ID:-}" ]; then
  echo "::notice::The website isn't set up yet. The digest is on the front page of this repository."
  exit 0
fi

account=$(curl -sSf -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  "https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/workers/subdomain" | jq -er .result.subdomain)
site="https://research-digest.$account.workers.dev/"

members_only() {
  [[ "$(curl -sS -o /dev/null -w '%{redirect_url}' "$site")" =~ ^https://[a-z0-9-]+\.cloudflareaccess\.com/ ]]
}

if ! members_only; then # always so on the very first day, when the site doesn't exist yet
  mkdir -p ../empty
  echo '<!DOCTYPE html><html lang="en"><title>Research digest</title><p>This page is only for lab members.</p></html>' > ../empty/index.html
  npx --yes wrangler@4 deploy --assets ../empty
  sleep "${WAIT:-30}"
  if ! members_only; then
    echo "::error::Not published, because anyone could open $site. Turn on Cloudflare Access for all traffic, then run this again."
    exit 1
  fi
fi

npx --yes wrangler@4 deploy
echo "The new page is online for lab members: $site"
