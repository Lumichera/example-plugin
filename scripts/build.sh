#!/usr/bin/env bash
# 构建 Maizer ZIP 与 release-assets.json（与 CI 工作流共用同一逻辑）
set -euo pipefail
cd "$(dirname "$0")/.."
VERSION=$(python3 -c "import json;print(json.load(open('src/manifest.json'))['version'])")
OUT="dist"
ZIP_NAME="example-plugin-${VERSION}-linux-amd64.zip"
mkdir -p "$OUT/pkg"
cp src/manifest.json src/server.py src/icon.png "$OUT/pkg/"
chmod 755 "$OUT/pkg/server.py"
rm -f "$OUT/$ZIP_NAME"
(cd "$OUT/pkg" && zip -q -X "../$ZIP_NAME" manifest.json server.py icon.png)
python3 - "$VERSION" "$ZIP_NAME" <<'PYEOF'
import json, sys
version, zip_name = sys.argv[1], sys.argv[2]
assets = [{
    "file": zip_name,
    "os": "linux",
    "arch": "amd64",
    "min_service_version": None,
    "max_service_version": None,
}]
json.dump(assets, open("dist/release-assets.json", "w"), indent=2)
print("built", zip_name, "version", version)
PYEOF
rm -rf "$OUT/pkg"
