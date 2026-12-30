import json
from importlib.resources import files
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("asi-checklist")

def _load(name: str):
    return json.loads(files("asi_checklist_mcp.data").joinpath(name).read_text())

_DATA = {
    "asi": _load("asi_top10.json"),
    "llm": _load("llm_top10.json"),
}

@mcp.tool()
def list_categories(framework: str) -> list:
    """List all categories for a framework: 'asi' (OWASP Top 10 for Agentic Applications 2026)
    or 'llm' (OWASP Top 10 for LLM Applications 2026). Returns id, title, summary for each."""
    items = _DATA.get(framework.lower())
    if items is None:
        return [{"error": f"unknown framework '{framework}', use 'asi' or 'llm'"}]
    return [{"id": i["id"], "title": i["title"], "summary": i["summary"]} for i in items]

@mcp.tool()
def get_category(framework: str, id: str) -> dict:
    """Get full detail (summary + blackbox test_focus guidance) for one category id,
    e.g. framework='asi', id='ASI01' or framework='llm', id='LLM01:2026'."""
    items = _DATA.get(framework.lower())
    if items is None:
        return {"error": f"unknown framework '{framework}', use 'asi' or 'llm'"}
    for i in items:
        if i["id"].lower() == id.lower():
            return i
    return {"error": f"no category '{id}' in framework '{framework}'"}

@mcp.tool()
def search(keyword: str) -> list:
    """Search both ASI01-10 and LLM01-10:2026 categories by keyword in title/summary/test_focus."""
    keyword = keyword.lower()
    hits = []
    for fw, items in _DATA.items():
        for i in items:
            blob = f"{i['title']} {i['summary']} {i['test_focus']}".lower()
            if keyword in blob:
                hits.append({"framework": fw, **i})
    return hits

def main():
    mcp.run()

if __name__ == "__main__":
    main()
