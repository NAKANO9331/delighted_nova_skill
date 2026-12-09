# Nova MCP workflow (technical)

Verified against the live MCP on 2026-12-09. The MCP changes over time: if a tool rejects
arguments or code fails to compile, trust the tool schema and `docs_read` over this file.

## Connect
0. Server URL: `https://mcp.nova.delightex.com/mcp` (OAuth sign-in with the Nova account).
   If the nova tools are missing or report an auth error, the assistant cannot sign in for
   the student or produce a login link. Point them to their app's connector screen:
   - Claude web/desktop: Customize → Connectors → Add custom connector (or the one-click
     "Connect to Claude" button on delightex.com/nova/mcp) → keep "Sign in now" and
     "Register automatically" → Add → sign in → start a **new** chat.
   - ChatGPT: Plugins → search "Delightex Nova" → Install plugin → sign in → new chat.
   - Claude Code: `claude mcp add --transport http nova https://mcp.nova.delightex.com/mcp`,
     then `/mcp` → nova → sign in.
   - Other MCP apps: paste "Please add a new MCP server via https://mcp.nova.delightex.com/mcp
     and complete the authorization."
   Meanwhile do Steps 2–3 (the five-part prompt) with any known item names.
1. Find the project: `project_list {query}` → `project_get_info {projectId}` gives the scene
   list (`id`, `name`, `active`).
2. Scene, script, screenshot and test tools take **`projectId` + `sceneId`** and work on the
   saved project directly — no browser tab or `sessionId` needed. Any scene can be edited
   without making it active.
3. Only to show the student the live editor: `app_create_browser_url {placeUrl:"/projects/<id>"}`
   and open the returned link (or give it to them). Keep that tab visible.

## Pick the surface
| Five-part need | Tool | API globals |
|---|---|---|
| New/moved/recolored objects, NPC prompt, environment, camera placement | `scene_builder_run {projectId, sceneId, content}` (not saved as a script; edits the scene now) | `ItemHandle`, `LibraryItemHandle`, `AssetItemHandle`, `Pivot`, `Vector3`, `setEnvironment` |
| Anything during Play (keys, clicks, proximity, timers, UI, score, movement) | `script_create_or_update {projectId, sceneId, creates:[{name, content}], updates:[{scriptId, content}]}` | `Scene`, `Time`, `Input`, `GUI`, `Camera`, `Debug`… |
| CHECK | `scene_run_test {projectId, sceneId, content}` + `scene_take_screenshot` | `Tests`, `Player`, `TestRuntime`, `Views` |

The three APIs do not mix. Read docs first (`references/docs-map.md`); for builder code
always read `/scene-builder/api-declarations` fresh — required fields change (e.g. `text`
items now need `width`, `height`, `lineHeight`).

## Loop
1. Inspect: `scene_get_info {projectId, sceneId, maxItems}` (pass `rootName` to expand a
   collapsed group), `scene_get_item_details {names:[≤20]}` for positions and sizes. Copy names exactly.
2. Scenes: `scene_apply_action {projectId, action:"set_active"|"create"|"duplicate"|"rename"|"reorder", sceneId?, name?, targetIndex?}`.
3. Scripts: `script_list` → `script_read` before changing; updates send the **full** content.
   Related scripts in one call (they compile together; none applies if one fails).
4. Library models: `library_search` → `library_get_item_details` (≤10 names in one call).
5. Verify with `scene_take_screenshot {camera:{position,target}}` from the player's eye
   (main camera position, z ≈ 1.7) and `scene_run_test`.

## Test API (current)
```ts
Tests.defineTest("name", async () => {
  await Player.startPlay();
  const item = Player.getSingleItemByName("Exact name");   // read-only handle: position, center, speech, forwardDirection…
  const cam = Player.currentCamera!;                        // the player's view (walk camera = player position)
  Player.pressKey("w"); await TestRuntime.waitUntil(6, () => /* condition */ true); Player.releaseKey("w");
  const card = Player.views.findSingle(Views.descendant(Views.withClass("my-class")));
  Tests.assertThatAndContinue("id", "what must be true", measuredValue, condition);
  await Player.takeScreenshot("label", { maxSize: 900 });   // ≤5 per run, includes GUI
});
```
`Player.views.resizeScreen(360, 640)` before `startPlay` tests a phone layout. Max 10 tests,
30 s each, 50 s per call. AI NPC conversations cannot be tested.

## Timeouts
A timeout does not prove failure. Check whether it landed (`scene_get_info`, `script_read`)
before re-running; re-running a creation script duplicates items.

## Uploads
`media_upload_prepare` → PUT bytes to `uploadUrl` (curl `-T file -H "Content-Type: …"`) →
`scene_import_media {uploadHandle, assetName}` → `project_list_assets`. One file at a time;
handles are single-use; identical bytes are deduplicated; HTTP 403 means the account can't
upload — hand the file to the student to import manually.
