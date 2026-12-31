#!/bin/sh
set -eu
usage() {
  echo 'Usage: sh install.sh /path/to/existing-project [skill-name]' >&2
  exit 2
}
[ "$#" -ge 1 ] && [ "$#" -le 2 ] && [ -d "$1" ] || usage
license=$(CDPATH='' cd -P "$(dirname "$0")" && pwd)/LICENSE
test -f "$license" && test -r "$license" || { echo 'Missing LICENSE' >&2; exit 1; }
src=$(CDPATH='' cd -P "$(dirname "$0")" && pwd)/skills
project=$(CDPATH='' cd -P "$1" && pwd)
dest="$project/.agents/skills"
for parent in "$project/.agents" "$dest"; do
  if [ -L "$parent" ]; then
    echo "Refusing symlinked directory: $parent" >&2
    exit 1
  fi
done
if [ "$#" -eq 2 ]; then
  case "$2" in
    rf-github-readme-polish|rf-hidden-page|rf-macos-app-icon|rf-svg-site-assets) set -- "$2" ;;
    *) usage ;;
  esac
else
  set -- rf-github-readme-polish rf-hidden-page rf-macos-app-icon rf-svg-site-assets
fi
files() {
  case "$1" in
    rf-github-readme-polish) printf '%s\n' SKILL.md ;;
    rf-hidden-page) printf '%s\n' SKILL.md agents/openai.yaml assets/hidden-page.js ;;
    rf-macos-app-icon) printf '%s\n' SKILL.md agents/openai.yaml references/icns.md ;;
    rf-svg-site-assets) printf '%s\n' SKILL.md agents/openai.yaml scripts/generate_site_assets.py ;;
  esac
}

# Check the whole selection before copying anything.
for name do
  if [ -e "$dest/$name" ] || [ -L "$dest/$name" ]; then
    echo "Already exists: $dest/$name" >&2
    exit 1
  fi
  for file in $(files "$name"); do
    test -f "$src/$name/$file" && test -r "$src/$name/$file" || {
      echo "Missing $name/$file" >&2
      exit 1
    }
  done
done
mkdir -p "$dest"
for name do
  mkdir "$dest/$name"
  for file in $(files "$name"); do
    mkdir -p "$dest/$name/$(dirname "$file")"
    cp "$src/$name/$file" "$dest/$name/$file"
  done
  cp "$license" "$dest/$name/LICENSE"
  printf 'Installed %s\n' "$dest/$name"
done
