# asi-checklist-mcp

Reference-only MCP server for the Security Misconfiguration / AI-LLM pentest workflow.
Exposes OWASP Top 10 for Agentic Applications 2026 (ASI01-10) and OWASP Top 10 for LLM
Applications 2026 (LLM01-10:2026) as queryable tools, with blackbox test-focus guidance
per category. Reference only — does not run any live scan/attack itself.

## Tools
- list_categories(framework) - "asi" or "llm", returns id/title/summary for all 10
- get_category(framework, id) - full detail incl. test_focus
- search(keyword) - search both frameworks

## Run
uv run asi-checklist-mcp
