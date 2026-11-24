#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "$0")" && pwd)"
repo_root="$(cd "$script_dir/.." && pwd)"

python3 "$script_dir/build-multiversion.py" \
	--version latest \
	--gettext-only \
	--output "$repo_root/build"

sphinx-intl update \
	-p "$repo_root/build/gettext/latest" \
	-l zh_CN \
	-d "$repo_root/locale"

printf 'Updated Simplified Chinese catalogs in %s/locale/zh_CN/LC_MESSAGES\n' "$repo_root"
