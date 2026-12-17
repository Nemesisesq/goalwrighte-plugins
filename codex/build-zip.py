"""Build the ZIP for OpenAI's plugin portal.

OpenAI needs the MCP server's OAuth block (extensions.com.openai.auth), and
the Claude directory refuses that block inside the plugin folder. So the
plugin folder keeps the plain .mcp.json, and this swaps in codex/mcp.json.

Run from the repository root: python3 codex/build-zip.py
"""
import pathlib, subprocess, sys, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
plugin = root / "plugins/goalwrighte"
out = root / "goalwrighte-codex.zip"
files = subprocess.run(["git", "ls-files", "plugins/goalwrighte"], cwd=root,
                       capture_output=True, text=True, check=True).stdout.split()
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        name = str(pathlib.Path(f).relative_to("plugins/goalwrighte"))
        src = root / "codex/mcp.json" if name == ".mcp.json" else root / f
        z.write(src, name)
assert '"com.openai"' in zipfile.ZipFile(out).read(".mcp.json").decode(), "OAuth block missing"
print(out)
