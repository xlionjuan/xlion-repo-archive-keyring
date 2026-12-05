#!/bin/bash

set -euo pipefail
cd "$(dirname "$0")/.."

name=xlion-repo-archive-keyring
version=$(awk 'NR == 1 {gsub(/[()]/, "", $2); print $2; exit}' debian/changelog)

topdir=$(mktemp -d)
trap 'rm -rf "$topdir"' EXIT
mkdir -p "$topdir/SOURCES" "$topdir/$name-$version"
cp -r LICENSE pubkeys "$topdir/$name-$version/"
tar -czf "$topdir/SOURCES/$name-$version.tar.gz" -C "$topdir" "$name-$version"

rpmbuild -bb \
    --define "_topdir $topdir" \
    --define "keyring_version $version" \
    --define '_rpmformat 4' \
    --define '_binary_payload w9.gzdio' \
    rpm/xlion-repo-archive-keyring.spec

mv "$topdir/RPMS/noarch/$name-$version-1.noarch.rpm" .
