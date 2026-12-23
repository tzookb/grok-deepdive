#!/usr/bin/env python3
"""Build markdown docs, data/*.json and index.html from source/ (Grok Bot: cursor, mcp, direct. Claude: claude)."""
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

# Claude: one file per namespace, plus skills
def tidy(s, defs=None):
    """Display form of a schema: inline $ref, fold "X or null" into X, and merge string enums. source/ keeps the original."""
    if isinstance(s, list): return [tidy(x, defs) for x in s]
    if not isinstance(s, dict): return s
    defs = s.get("$defs", defs)
    if "$ref" in s: s = {**defs[s["$ref"].split("/")[-1]], **{k: v for k, v in s.items() if k != "$ref"}}
    s = {k: ({n: tidy(v, defs) for n, v in v.items()} if k == "properties" else tidy(v, defs)) for k, v in s.items() if k != "$defs"}
    if s.get("default", 0) is None: del s["default"]
    if "anyOf" in s:
        outer = {k: v for k, v in s.items() if k != "anyOf"}
        opts = [o for o in s["anyOf"] if o.get("type") != "null"]
        if len(opts) == 1: return {**opts[0], **outer}
        if all(o.get("type") == "string" and ("enum" in o or "const" in o) for o in opts):
            return dict(type="string", enum=[e for o in opts for e in o.get("enum", [o.get("const")])], **outer)
    return s

def item_enums(schema, args):
    """flatten() drops enums that sit on array items, so put them back."""
    for a in args:
        s = schema
        for part in a["name"].split("."):
            s = s["properties"][part.removesuffix("[]")]
            if part.endswith("[]"): s = s["items"]
        if s.get("type") == "array" and not a["enum"]: a["enum"] = s.get("items", {}).get("enum")
    return args

ORDER = ["core", "claude_ai", "Claude_Docs", "claude-artifacts", "claude-code-remote", "claude-in-chrome",
         "memory", "remote-browser", "visualize", "widgets", "skills"]
claude = []
for f in sorted(glob.glob(f"{SRC}/claude/*.json"), key=lambda f: (ORDER + [os.path.basename(f)[:-5]]).index(os.path.basename(f)[:-5])):
    d = json.load(open(f))
    tools = []
    for t in d["tools"]:
        schema = tidy(t["inputSchema"])
        x = dict(name=t["tool"], fullName=t["fullName"], description=t["description"],
                 args=item_enums(schema, flatten(schema)))
        if t.get("skill"): x["load"] = f'Skill({{ skill: "{t["fullName"]}" }})'
        elif t["deferred"]: x["load"] = f'ToolSearch({{ query: "select:{t["fullName"]}" }})'
        tools.append(x)
    g = "skill" if d["namespace"] == "skills" else "builtin" if d["namespace"] == "core" else "mcp"
    claude.append((g, d["namespace"], d["namespaceDescription"], tools))
cflat = [dict(group=g, namespace=ns, **t) for g, ns, nd, tools in claude for t in tools]
json.dump(dict(namespaces=[dict(group=g, namespace=ns, description=nd, count=len(t)) for g, ns, nd, t in claude], tools=cflat),
          open(f"{ROOT}/data/claude.json", "w"), indent=1, ensure_ascii=False)

def esc(s): return s.replace("|", "\\|").replace("\n", " ").strip()
def oneline(s, n=160):
    s = re.sub(r"\s+", " ", s).strip()
    m = re.match(r"(.+?[.!?])(\s|$)", s)
    s = m.group(1) if m else s
    return s if len(s) <= n else s[:n-1] + "…"

os.makedirs(f"{ROOT}/docs", exist_ok=True)
for f in glob.glob(f"{ROOT}/docs/*.md"): os.remove(f)
for g, ns, nd, tools in groups + [("claude", ns, nd, t) for _, ns, nd, t in claude]:
    L = [f"# `{ns}` ({g})", ""]
    if nd: L += [nd, ""]
    L += [f"**{len(tools)} tools**", "", "| Tool | Summary |", "|---|---|"]
    L += [f"| [`{t['name']}`](#{re.sub(r'[^a-z0-9_-]', '', t['name'].lower())}) | {esc(oneline(t['description']))} |" for t in tools]
    for t in tools:
        L += ["", f"## {t['name']}", "", t["description"] or "_No description._", ""]
        if t.get("load"): L += [f"Load first: `{t['load']}`", ""]
        if t["args"]:
            L += ["| Arg | Type | Req | Description |", "|---|---|:-:|---|"]
            for a in t["args"]:
                d = esc(a["description"])
                if a["enum"]: d += " Values: " + ", ".join(f"`{e}`" for e in a["enum"]) + "."
                if a["constraints"]: d += f" _({esc(a['constraints'])})_"
                L.append(f"| `{a['name']}` | {esc(a['type'])} | {'✅' if a['required'] else ''} | {d} |")
        elif ns != "skills":
            L.append("_No arguments._")
    open(f"{ROOT}/docs/{g}-{ns}.md", "w").write("\n".join(L) + "\n")

R = ["# grok-deepdive", "",
     "Reference of every tool the agent can see: names, arguments, and descriptions. Covers Grok Bot and Claude.", "",
     "👉 **Browse & search:** open [`index.html`](index.html) (self-contained, works offline; also deployable on GitHub Pages).", "",
     f"**Grok Bot: {len(flat)} tools across {len(groups)} namespaces.**", "",
     f"**Claude: {sum(t['group'] != 'skill' for t in cflat)} tools and {sum(t['group'] == 'skill' for t in cflat)} skills across {len(claude)} namespaces.**", "",
     "# Grok Bot", ""]
for g, label in (("direct", "Core (direct) tools"), ("cursor", "Cursor namespaces"), ("mcp", "MCP servers")):
    R += [f"## {label}", "", "| Namespace | Tools | Doc |", "|---|--:|---|"]
    for gg, ns, nd, tools in groups:
        if gg == g: R.append(f"| `{ns}` | {len(tools)} | [docs/{g}-{ns}.md](docs/{g}-{ns}.md) |")
    R.append("")
R += ["# Claude", "", "Full tool descriptions and schemas, as Claude receives them. The raw schemas are in `source/claude`. "
      "Deferred tools appear to Claude by name only until `ToolSearch` loads their schema. Third-party connectors are left out. "
      "Skills show the full description Claude sees.", "",
      "| Namespace | Tools | Deferred | Doc |", "|---|--:|--:|---|"]
for g, ns, nd, tools in claude:
    n = "" if g == "skill" else sum("load" in t for t in tools)
    R.append(f"| `{ns}` | {len(tools)} | {n} | [docs/claude-{ns}.md](docs/claude-{ns}.md) |")
R.append("")
R += ["## Layout", "", "```", "index.html      searchable viewer (data embedded)", "docs/           one markdown file per namespace",
      "data/tools.json normalized flat data (Grok Bot)", "data/claude.json normalized flat data (Claude)", "source/         raw schema dumps", "scripts/build.py regenerates docs, data and index.html", "```", "",
      "Rebuild: `python3 scripts/build.py`", ""]
open(f"{ROOT}/README.md", "w").write("\n".join(R))

html = open(f"{ROOT}/scripts/template.html").read()
data = json.dumps(dict(claude=json.load(open(f"{ROOT}/data/claude.json")), grok=json.load(open(f"{ROOT}/data/tools.json"))),
                  indent=1, ensure_ascii=False).replace("</", "<\\/")
open(f"{ROOT}/index.html", "w").write(html.replace("/*DATA*/null", data))
print("grok:", len(flat), "tools,", len(groups), "namespaces")
print("claude:", len(cflat), "entries,", len(claude), "namespaces")
