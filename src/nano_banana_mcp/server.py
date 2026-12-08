"""stdio MCP server for the currently live Nano Banana Pro routes on Muapi."""

import json
import os
from typing import Any

import httpx
from mcp.server.mcpserver import MCPServer


BASE_URL = os.getenv("MUAPI_API_BASE_URL", "https://api.muapi.ai/api/v1").rstrip("/")
mcp = MCPServer("Nano Banana on Muapi", version="0.1.0")


def _headers() -> dict[str, str]:
    api_key = os.getenv("MUAPI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("Set MUAPI_API_KEY in the MCP server environment.")
    return {"x-api-key": api_key}


def _request(method: str, path: str, *, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    with httpx.Client(timeout=120) as client:
        response = client.request(
            method,
            f"{BASE_URL}/{path.lstrip('/')}",
            headers=_headers(),
            json=payload,
        )
        response.raise_for_status()
        return response.json()


@mcp.tool()
def nano_banana_generate(
    prompt: str,
    aspect_ratio: str = "1:1",
    resolution: str = "1k",
) -> str:
    """Submit a Nano Banana Pro text-to-image job through Muapi.

    Returns the asynchronous request response. Use muapi_prediction_result to
    retrieve the generated image when the job finishes. This request can spend
    Muapi credits.
    """
    result = _request(
        "POST",
        "nano-banana-pro",
        payload={"prompt": prompt, "aspect_ratio": aspect_ratio, "resolution": resolution},
    )
    return json.dumps(result, ensure_ascii=False)


@mcp.tool()
def nano_banana_edit(
    prompt: str,
    images_list: list[str],
    aspect_ratio: str = "1:1",
    resolution: str = "1k",
) -> str:
    """Submit a Nano Banana Pro Edit job using 1–8 public image URLs.

    Returns the asynchronous request response. Use muapi_prediction_result to
    retrieve the edited image when the job finishes. This request can spend
    Muapi credits.
    """
    if not 1 <= len(images_list) <= 8:
        raise ValueError("images_list must contain between 1 and 8 image URLs")
    result = _request(
        "POST",
        "nano-banana-pro-edit",
        payload={
            "prompt": prompt,
            "images_list": images_list,
            "aspect_ratio": aspect_ratio,
            "resolution": resolution,
        },
    )
    return json.dumps(result, ensure_ascii=False)


@mcp.tool()
def muapi_prediction_result(request_id: str) -> str:
    """Read the current status and output for an asynchronous Muapi request."""
    result = _request("GET", f"predictions/{request_id}/result")
    return json.dumps(result, ensure_ascii=False)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
