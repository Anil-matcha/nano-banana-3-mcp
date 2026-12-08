# Nano Banana MCP for Muapi

A small stdio MCP server for generating and editing images with [Muapi](https://muapi.ai)'s currently available Nano Banana Pro routes. The Nano Banana 3 page is a watchlist: Nano Banana 3 is unconfirmed, has no Muapi endpoint, and is not called by this project. The server will need a verified route and schema update before it can support Nano Banana 3.

## Related Projects

- [Nano Banana 3 API watchlist](https://muapi.ai/nano-banana-3) — current status and confirmed availability.
- [Nano Banana API](https://muapi.ai/nano-banana-api) — available Nano Banana models and API details.
- [Nano Banana 3 API examples](https://github.com/Anil-matcha/Nano-Banana-3-API) — Python, JavaScript, and cURL examples for the live Pro routes.
- [Nano Banana ComfyUI nodes](https://github.com/Anil-matcha/nano-banana-3-comfyui) — visual image workflows.
- [Nano Banana n8n nodes](https://github.com/Anil-matcha/nano-banana-3-n8n) — automation workflows.
- [Muapi MCP setup](https://muapi.ai/docs/mcp) — the general-purpose Muapi MCP server.

## Available tools

| Tool | Description |
| --- | --- |
| `nano_banana_generate` | Submit a text-to-image request to `nano-banana-pro`. |
| `nano_banana_edit` | Submit an edit to `nano-banana-pro-edit` using 1–8 public image URLs. |
| `muapi_prediction_result` | Fetch the result for an asynchronous Muapi request. |

The generation tools submit jobs and return a `request_id`; call `muapi_prediction_result` until the status is `completed` or `failed`. Requests can spend Muapi credits.

## Install

Requires Python 3.10+.

```bash
git clone https://github.com/Anil-matcha/nano-banana-3-mcp.git
cd nano-banana-3-mcp
python -m venv .venv
source .venv/bin/activate
pip install -e .
export MUAPI_API_KEY="your_muapi_api_key"
```

## Connect an MCP client

For an MCP client that launches local stdio servers, add a server entry like this and replace the path with the absolute path to this checkout:

```json
{
  "mcpServers": {
    "nano-banana-muapi": {
      "command": "/absolute/path/nano-banana-3-mcp/.venv/bin/nano-banana-mcp",
      "env": {
        "MUAPI_API_KEY": "your_muapi_api_key"
      }
    }
  }
}
```

Keep the API key in the MCP client's secret or environment settings where available. Do not commit it to this repository.

## Tools and routes

| Tool | Route | Required input |
| --- | --- | --- |
| `nano_banana_generate` | `POST /api/v1/nano-banana-pro` | `prompt` |
| `nano_banana_edit` | `POST /api/v1/nano-banana-pro-edit` | `prompt`, `images_list` |
| `muapi_prediction_result` | `GET /api/v1/predictions/{request_id}/result` | `request_id` |

Image-edit URLs must be publicly reachable by Muapi. Upload local files through the [Muapi file upload endpoint](https://muapi.ai/docs/api-reference) first. The accepted aspect ratios and resolutions are documented on the [Nano Banana API page](https://muapi.ai/nano-banana-api).

## License

MIT
