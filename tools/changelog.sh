#!/bin/sh
# Changelogs of the modules of this repository, with towncrier (one towncrier.toml per module).
#
#   tools/changelog.sh new <module> <type> "<text>"   add a news fragment to <module>/changelog.d/ (<module> is "."
#                                                      when the module is the repository itself)
#                                                      (type: feature, bugfix, removal, doc, misc)
#   tools/changelog.sh build <module> [--draft]       write the fragments into <module>/doc/changelog.rst under the
#                                                      version of the module's manifest, and delete them
#   tools/changelog.sh build-all [--draft]            the same for every module with fragments
#
# Add a fragment with every change; build when the module version is bumped for a release. towncrier runs in a
# python container (no local install needed).
set -e
REPO=$(cd "$(dirname "$0")/.." && pwd)
TYPES="feature bugfix removal doc misc"

# a module's directory: the repository itself when the module is at its root, else <repo>/<module>
moddir() { if [ -f "$REPO/__manifest__.py" ] && { [ -z "$1" ] || [ "$1" = "$(basename "$REPO")" ] || [ "$1" = . ]; }; then echo "$REPO"; else echo "$REPO/$1"; fi; }
version() { grep -o "[\"']version[\"'] *: *[\"'][^\"']*" "$(moddir "$1")/__manifest__.py" | head -1 | sed "s/.*[\"']//"; }

build() {
    mod=$1; shift
    dir=$(moddir "$mod")
    [ -f "$dir/towncrier.toml" ] || { echo "no towncrier.toml in $dir"; exit 1; }
    if ! ls "$dir/changelog.d" | grep -qv '^\.gitkeep$'; then echo "$mod: no fragments"; return 0; fi
    v=$(version "$mod")
    docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$dir:/mod" -w /mod python:3.14-slim sh -c \
        "pip install -q --disable-pip-version-check --target /tmp/tc towncrier >/dev/null 2>&1 && \
         PYTHONPATH=/tmp/tc python -m towncrier build --config towncrier.toml --version $v --yes $*"
}

case "$1" in
    new)
        mod=$2; type=$3; text=$4
        dir=$(moddir "$mod")
        [ -d "$dir/changelog.d" ] || { echo "unknown module $mod"; exit 1; }
        echo " $TYPES " | grep -q " $type " || { echo "type must be one of: $TYPES"; exit 1; }
        [ -n "$text" ] || { echo "missing text"; exit 1; }
        slug=$(echo "$text" | tr 'A-Z' 'a-z' | tr -cs 'a-z0-9' '-' | cut -c1-40 | sed 's/-$//')
        file="$dir/changelog.d/+$slug.$type.rst"
        printf '%s\n' "$text" > "$file"
        echo "$file"
        ;;
    build) build "$2" "$3" ;;
    build-all)
        if [ -f "$REPO/towncrier.toml" ]; then build . "$2"; fi
        for t in "$REPO"/*/towncrier.toml; do [ -f "$t" ] && build "$(basename "$(dirname "$t")")" "$2"; done ;;
    *) sed -n '2,12p' "$0"; exit 1 ;;
esac
