"""Comprueba que el servidor MCP de DuckDB, configurado como en .mcp.json.example,
lee la base y RECHAZA cualquier escritura.

Uso:
    uv run scripts/check_mcp.py

Escribe el resultado en results/mcp_solo_lectura.txt.
"""

import asyncio
import json
import os

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from common import DATABASE_PATH, RESULTS_DIR, ROOT


async def main():
    if not DATABASE_PATH.exists():
        raise SystemExit("Falta la base. Ejecuta antes: uv run scripts/prepare.py")
    cfg = json.loads((ROOT / ".mcp.json.example").read_text(encoding="utf-8"))["mcpServers"]["duckdb"]
    # env completo: el cliente MCP pasa por defecto un entorno mínimo y uvx puede perder
    # la configuración de red (proxy, certificados) del sistema.
    params = StdioServerParameters(command=cfg["command"], args=cfg["args"], cwd=str(ROOT), env=dict(os.environ))
    lines = []
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = [t.name for t in (await session.list_tools()).tools]
            lines.append(f"herramientas: {', '.join(tools)}")
            res = await session.call_tool("execute_query", {"sql": "SELECT count(*) AS n FROM reviews"})
            n = json.loads(res.content[0].text)["rows"][0][0]
            lines.append(f"lectura: SELECT count(*) FROM reviews -> {n}")
            res = await session.call_tool("execute_query", {"sql": "DELETE FROM reviews WHERE stars = 1"})
            rechazada = getattr(res, "is_error", False) or "read-only" in res.content[0].text
            lines.append(f"escritura: DELETE -> {'RECHAZADA (solo lectura)' if rechazada else 'ACEPTADA (¡mal!)'}")
    (RESULTS_DIR / "mcp_solo_lectura.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    if not rechazada:
        raise SystemExit(1)


if __name__ == "__main__":
    asyncio.run(main())
