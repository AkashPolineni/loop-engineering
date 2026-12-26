"""Which plugins the build runner knows, and whether they are connected."""
import json
import re
import subprocess

# name: (what it is for, arguments that add it)
KNOWN = {
    "notion": ("project page with architecture and build stages", "https://mcp.notion.com/mcp"),
    "linear": ("one ticket per feature", "https://mcp.linear.app/mcp"),
    "figma": ("reading a design file", "https://mcp.figma.com/mcp"),
    "sentry": ("runtime errors", "https://mcp.sentry.dev/mcp"),
    "context7": ("current library docs", "https://mcp.context7.com/mcp/oauth"),
    "playwright": ("using the product in a real browser", ["npx", "-y", "@playwright/mcp@latest"]),
}
# These hold project records, so only the record keeper may use them.
RECORDS = {"notion", "linear"}


def connect_commands(agent, name):
    """Commands that add a known plugin, or [] when the human must do it."""
    if name not in KNOWN:
        return []
    target = KNOWN[name][1]
    if isinstance(target, list):
        return [[agent, "mcp", "add", name, "--", *target]]
    if agent == "codex":
        return [["codex", "mcp", "add", name, "--url", target], ["codex", "mcp", "login", name]]
    return [["claude", "mcp", "add", "--transport", "http", name, target], ["claude", "mcp", "login", name]]


def parse_codex(text, name):
    start = text.find("[")
    for server in json.loads(text[start:]) if start >= 0 else []:
        if name in server["name"].lower() and server.get("enabled"):
            status = str(server.get("auth_status") or "").lower()
            return None if "not" in status and "log" in status else server["name"]
    return None


def parse_claude(text, name):
    for line in text.splitlines():
        label, _, rest = line.partition(": ")
        if name in label.lower() and "connected" in rest.lower() and "fail" not in rest.lower():
            return label.strip()
    return None


def connected(agent, name, cwd):
    """The server's configured name, or None if it is missing or signed out."""
    command = ["codex", "mcp", "list", "--json"] if agent == "codex" else ["claude", "mcp", "list"]
    try:
        text = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=120).stdout
        return (parse_codex if agent == "codex" else parse_claude)(text, name)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def access_flags(agent, servers):
    """Let one agent session use these servers without a prompt nobody could answer."""
    if agent == "codex":
        return [x for s in servers for x in ("-c", f'mcp_servers.{s}.default_tools_approval_mode="approve"')]
    names = ["mcp__" + re.sub(r"[^A-Za-z0-9_-]", "_", s) for s in servers]
    return ["--allowedTools", ",".join(names)] if names else []
