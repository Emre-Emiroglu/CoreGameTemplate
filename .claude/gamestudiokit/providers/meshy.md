# Provider: Meshy

3D models (text/image/multi-image to 3D), texturing, remeshing, resizing, rigging and animation, plus
images. Use Meshy's **hosted MCP server**; download files with the **Meshy CLI**. (The local npm MCP
package `@meshy-ai/meshy-mcp-server` stops working on 15 March 2027 — do not set it up.)

## Setup (Head of Studio)

- Any Meshy plan can connect; generation spends credits.
- `claude mcp add --transport http --scope project meshy https://mcp.meshy.ai/mcp` (China:
  `https://mcp.meshy.cn/mcp`), then sign in with `/mcp` in Claude Code (OAuth, no key stored). A client
  without OAuth sends `Authorization: Bearer <key>` from the environment, never written to the repository.
- Downloads: `npm install -g meshy-cli`, signed in as its `--help` describes.

## Use

Hosted tools: `text_to_3d_preview` → `text_to_3d_refine` (texture), `image_to_3d`, `multi_image_to_3d`
(2–4 views, front first), `texture_model`, `remesh_model`, `resize_model`, `check_rigging`, `rig_model`
(`skeleton_template`, e.g. `unity_humanoid`), `list_animations`, `animate_model`, `text_to_motion`,
`text_to_image`, `image_to_image`, `create_upload` (send a local file), `get_task` (`wait_seconds` ≤ 45),
`list_tasks`, `download_model`, `get_balance`, `get_account`.

- **Cost**: `get_balance` returns the balance and the price of every operation — use it for the batch
  estimate. Preview first; refine (texture) only the previews the art lead accepts.
- **Retries**: every create call takes a `request_id` — a new UUID per requested generation, the same one
  when retrying that call (not charged twice for 30 days).
- **Real size**: `auto_size` and `origin_at: bottom` give models their real-world height in metres
  (Unity units), pivot at the feet.
- **Download** into staging: `meshy download <task-id> -o <staging folder>`; prefer **FBX** for Unity
  (imports natively); GLB needs the glTFast package.
- Topology: ask for a polycount that fits `Studio/Technical/budgets.md`; use `remesh_model` to reduce.
