set -eu
d=$(mktemp -d)
export CODEX_HOME=$d/home
mkdir -p "$CODEX_HOME" "$d/store/.agents/plugins" "$d/store/plugins/tsyss-standard"
unzip -q tsyss-standard-1.0.0.zip -d "$d/store/plugins/tsyss-standard"
echo '{"name":"tsyss-test","plugins":[{"name":"tsyss-standard","source":{"source":"local","path":"./plugins/tsyss-standard"},"policy":{"installation":"AVAILABLE","authentication":"ON_INSTALL"},"category":"Developer Tools"}]}' > "$d/store/.agents/plugins/marketplace.json"
codex plugin marketplace add "$d/store"
codex plugin add tsyss-standard@tsyss-test
installed="$CODEX_HOME/plugins/cache/tsyss-test/tsyss-standard/1.0.0"
for f in plugin.json assets/*.svg skills/tsyss-wiring/SKILL.md skills/tsyss-wiring/references/*.md; do
    cmp "$f" "$installed/$f"
done
echo "Installed files match source."
