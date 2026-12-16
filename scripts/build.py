#!/usr/bin/env python3
"""Build markdown docs + data/tools.json + index.html from ../cursor, ../mcp, ../direct."""
import json, re, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "source")

def typ(s):
    if not isinstance(s, dict): return "any"
    for k in ("anyOf", "oneOf"):
        if k in s: return " | ".join(dict.fromkeys(typ(x) for x in s[k]))
    t = s.get("type", "any")
    if isinstance(t, list): t = " | ".join(t)
    if t == "array": t = typ(s.get("items", {})) + "[]"
    if "enum" in s: t += " (enum)"
    return t

def flatten(schema, prefix="", req_parent=None, out=None, depth=0):
    out = [] if out is None else out
    if not isinstance(schema, dict) or depth > 6: return out
    for k in ("anyOf", "oneOf"):
        if k in schema and "properties" not in schema:
            for x in schema[k]: flatten(x, prefix, None, out, depth)
            return out
    if schema.get("type") == "array" and "items" in schema and not prefix:
        return flatten(schema["items"], prefix, None, out, depth)
    props = schema.get("properties", {}) or {}
    req = set(schema.get("required", []) or [])
    for name, p in props.items():
        if not isinstance(p, dict): p = {}
        path = prefix + name
        extra = []
        for key in ("default", "minimum", "maximum", "minLength", "maxLength", "minItems", "maxItems", "pattern", "format"):
            if key in p: extra.append(f"{key}={p[key]}")
        out.append(dict(name=path, type=typ(p), required=name in req,
                        description=(p.get("description") or "").strip(),
                        enum=p.get("enum"), constraints=", ".join(extra)))
        sub = p
        if p.get("type") == "array" and isinstance(p.get("items"), dict):
            sub = p["items"]; path += "[]"
        if isinstance(sub, dict) and "properties" in sub:
            flatten(sub, path + ".", None, out, depth + 1)
    return out

groups = []  # (group, namespace, description, tools)
for grp, label in (("cursor", "Cursor namespaces"), ("mcp", "MCP servers")):
    for f in sorted(glob.glob(f"{SRC}/{grp}/*.json")):
        d = json.load(open(f))
        tools = [dict(name=t["tool"], description=(t.get("description") or "").strip(),
                      args=flatten(t.get("inputSchema", {}))) for t in d["tools"]]
        groups.append((grp, d["namespace"], d.get("namespaceDescription", ""), tools))

# core tools from markdown
core = []
txt = open(f"{SRC}/direct/core-tools.md").read()
for sec in re.split(r"^## ", txt, flags=re.M)[1:]:
    head, _, body = sec.partition("\n")
    desc = body.split("| Arg")[0].strip()
    args = []
    for line in body.splitlines():
        if line.startswith("|") and not line.startswith("| Arg") and not line.startswith("|---"):
            c = [x.strip().replace("\\|", "|") for x in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            if len(c) >= 4:
                args.append(dict(name=c[0], type=c[1], required=bool(c[2]), description=c[3] + (f" (required: {c[2]})" if c[2] not in ("*", "") else ""), enum=None, constraints=""))
    core.append(dict(name=head.strip(), description=desc, args=args))
groups.insert(0, ("direct", "core", "Core tools exposed directly to the parent agent (not via GetDynamicTools).", core))

flat = []
for g, ns, nd, tools in groups:
    for t in tools: flat.append(dict(group=g, namespace=ns, **t))
json.dump(dict(namespaces=[dict(group=g, namespace=ns, description=nd, count=len(t)) for g, ns, nd, t in groups], tools=flat),
          open(f"{ROOT}/data/tools.json", "w"), indent=1, ensure_ascii=False)

def esc(s): return s.replace("|", "\\|").replace("\n", " ").strip()
def oneline(s, n=160):
    s = re.sub(r"\s+", " ", s).strip()
    m = re.match(r"(.+?[.!?])(\s|$)", s)
    s = m.group(1) if m else s
    return s if len(s) <= n else s[:n-1] + "…"

os.makedirs(f"{ROOT}/docs", exist_ok=True)
for f in glob.glob(f"{ROOT}/docs/*.md"): os.remove(f)
for g, ns, nd, tools in groups:
    L = [f"# `{ns}` ({g})", ""]
    if nd: L += [nd, ""]
    L += [f"**{len(tools)} tools**", "", "| Tool | Summary |", "|---|---|"]
    L += [f"| [`{t['name']}`](#{re.sub(r'[^a-z0-9_-]', '', t['name'].lower())}) | {esc(oneline(t['description']))} |" for t in tools]
    for t in tools:
        L += ["", f"## {t['name']}", "", t["description"] or "_No description._", ""]
        if t["args"]:
            L += ["| Arg | Type | Req | Description |", "|---|---|:-:|---|"]
            for a in t["args"]:
                d = esc(a["description"])
                if a["enum"]: d += " Values: " + ", ".join(f"`{e}`" for e in a["enum"]) + "."
                if a["constraints"]: d += f" _({esc(a['constraints'])})_"
                L.append(f"| `{a['name']}` | {esc(a['type'])} | {'✅' if a['required'] else ''} | {d} |")
        else:
            L.append("_No arguments._")
    open(f"{ROOT}/docs/{g}-{ns}.md", "w").write("\n".join(L) + "\n")

R = ["# grok-deepdive", "",
     "Reference of every tool the agent can see: names, arguments, and descriptions.", "",
     "👉 **Browse & search:** open [`index.html`](index.html) (self-contained, works offline; also deployable on GitHub Pages).", "",
     f"**{len(flat)} tools across {len(groups)} namespaces.**", ""]
for g, label in (("direct", "Core (direct) tools"), ("cursor", "Cursor namespaces"), ("mcp", "MCP servers")):
    R += [f"## {label}", "", "| Namespace | Tools | Doc |", "|---|--:|---|"]
    for gg, ns, nd, tools in groups:
        if gg == g: R.append(f"| `{ns}` | {len(tools)} | [docs/{g}-{ns}.md](docs/{g}-{ns}.md) |")
    R.append("")
R += ["## Layout", "", "```", "index.html      searchable viewer (data embedded)", "docs/           one markdown file per namespace",
      "data/tools.json normalized flat data", "source/         raw schema dumps", "scripts/build.py regenerates docs, data and index.html", "```", "",
      "Rebuild: `python3 scripts/build.py`", ""]
open(f"{ROOT}/README.md", "w").write("\n".join(R))

html = open(f"{ROOT}/scripts/template.html").read()
data = open(f"{ROOT}/data/tools.json").read().replace("</", "<\\/")
open(f"{ROOT}/index.html", "w").write(html.replace("/*DATA*/null", data))
print(len(flat), "tools,", len(groups), "namespaces")
