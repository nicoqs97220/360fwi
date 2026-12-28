#!/usr/bin/env bash
# Cloudflare Pages : ne met en ligne que le site. Les notes internes, outils et copies de programmes restent privés.
# Réglage Cloudflare : commande « bash outils/preparer-site.sh », dossier de sortie « site-public ».
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf site-public && mkdir site-public
git ls-files -z | while IFS= read -r -d '' f; do
  case "$f" in
    *.md|outils/*|wix-velo/*|CNAME|.*) continue ;;
  esac
  mkdir -p "site-public/$(dirname "$f")"
  cp -- "$f" "site-public/$f"
done
echo "$(find site-public -type f | wc -l) fichiers prêts"
