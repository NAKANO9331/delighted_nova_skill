# Nova pitfalls (observed in real sessions)

## Tool level (current MCP: projectId + sceneId, no sessionId)
| Symptom | Cause | Fix |
|---|---|---|
| nova tools missing / `needs_auth` | Sign-in expired | Student types `/mcp` → nova → sign in. Claude can't produce a login link |
| `Invalid tool arguments: Field 'X' is required` | Old call shape | Read the tool schema; scripts use `creates:[{name,content}]` / `updates:[{scriptId,content}]`; scenes use `action:"set_active"` etc. |
| `TS2345 … missing the following properties` in a builder script | Builder API added required fields (e.g. text needs `width`, `height`, `lineHeight`) | Read `/scene-builder/api-declarations` fresh before writing builder code |
| `Property 'startPlay' does not exist on type …TestRuntime` | Test API moved to `Player` | `Player.startPlay/getSingleItemByName/pressKey/currentCamera/views/takeScreenshot`; `TestRuntime` only for waits |
| `ItemHandle.getByName` on a missing name | It returns a non-null handle and fails the run | Check `scene_get_info` first |
| Timeout on a heavy call | Big scene / long test | Check whether it landed before retrying |

## Visible feedback (learned in the 2026-12-09 trial run)
- `speech` / `setSpeech` bubbles are **not drawn in screenshots** (editor or play test), so a
  greeting shown only as a bubble cannot be verified. For any "it says / it greets / it
  tells me" request, also show a GUI card (top-center label) — tests can find it with
  `Views.withClass(...)` and screenshots show it.
- GUI labels render Chinese and emoji as empty boxes. Use English for GUI text (or verify
  in the live app before promising Chinese), and tell the student why.
- Check the student can actually see the response: trigger proximity effects when the
  object is within ~40° of the view direction, not when it is already beside the player.
  Test it with the angle between `Player.currentCamera.forwardDirection` and the object.
- GUI view handle `posX/posY` in tests are relative to the parent, not the screen.
- Cards must fit a 360-unit phone screen: set `maxWidth` (~320) and `label.multiline = true`;
  test with `Player.views.resizeScreen(360, 640)` before `startPlay()`.

## Uploads
- `uploadHandle` is single-use; prepare → PUT → import → confirm, one file at a time.
- Parallel imports: only the first registers, the rest are silently dropped.
- Re-importing identical bytes returns no asset (deduplication). Change the file (e.g. one
  extra silent sample for audio) if a previous import was lost.
- HTTP 403 on PUT = account not allowed to upload that media type. Do not keep retrying.

## Scene-builder
- Coordinates: +X right, +Y forward, +Z up, meters; floor at z=0. Front of objects is local +Y.
- Item names must be unique; re-running a creation script duplicates/conflicts. Write
  idempotent scripts: look up with `ItemHandle.getByName` and delete/update first.
- A floor slab exactly at z=0 z-fights with the default ground — offset it (e.g. top at 0.01).
- Clickable items (buttons, screens) must **not** have a group ancestor: the whole top group
  lights up on hover, and a handler on an enclosing group swallows child clicks. Make them
  root items or children of a non-group item (e.g. the panel cuboid).
- Model recolor only via listed colored parts (`Default` = main color). A single `color` on a
  model may be invalid.
- Never invent library names, part names, slot names, animation names.
- Default camera is `walk` (eye height 1.7 m, falls if placed elsewhere). Use `fly` or
  fixed for other heights; raise movement speed (~10) for large scenes.

## Play-mode scripts
- No `console`, `window`, `document`. Use `Debug.log`.
- Imports between scripts: `import { x } from "./ScriptName"` (relative). Bare names fail.
- Never `as any`; cast to the concrete type (`as Cuboid`, `as AnimatedItem`, `as CameraItem`).
- Never wrap API calls in empty try/catch.
- `Input.onKeyDown(key, …)` is one handler per key — a second registration overwrites the
  first, possibly in another script. Prefer `Input.isKeyDown` inside one
  `Time.scheduleRepeating` loop for continuous controls.
- A script handler for `left_mouse_button`/`primary` blocks **all** item `onClick`s. Pointer-lock
  camera recipes register one — use a crosshair + raycast for interaction then.
- Avoid `item.physics` unless the user asks for real physics; if physics is on, move only
  through `physics.*`, not `transition.*`/transform.
- Camera transitions on a `walk` camera may not animate: set `camera.movement = "fly"` before
  `transition.lookAt` / `Camera.blendTo`, restore `walk` in `onFinish`. A `SpringArm` camera
  must stay `fixed`.
- `setProperty` stores strings — JSON.stringify/parse structured state. Tags are not synced
  in multiplayer.
- GUI: a view shows only after it is attached to `GUI.Screen.root`. Multi-line buttons (title +
  subtitle): put two labels in a vertical `GUI.StackLayout` inside the button, otherwise the
  lines overlap or clip. Check that UI fits a ~360 px-wide phone screen.
- Many point lights (dozens) make play/test simulation very slow. Prefer emissive colors or a
  few lights.

## Vehicle / racing feel (tuning lessons)
- Feels sluggish from a stop → use a higher acceleration at low speed (e.g. reach ~60% of top
  speed in ~1.5 s), then taper toward top speed.
- Collisions that cut speed hard (e.g. ×0.8 per hit) feel punishing with repeated contact;
  use a mild multiplier (~0.95), a speed floor, and a cooldown (~0.8 s) so one contact
  triggers once.
- Road edges: slow down gently and push back along the curb instead of stopping the car.

## Tests (`scene_run_test`)
- Only `Tests`, `TestRuntime`, `Views` exist — no `Scene`, `Time`, `Input`.
- ≤10 tests per run, each on a fresh copy starting in the current scene.
- `await Player.startPlay()` first; await every wait; time advances only during waits
  (0.05 s steps). `waitUntil(seconds, predicate)` for conditions.
- Assertion order: `(id, mustBe, actual, condition)` — always pass the measured `actual`.
- Keys: `pressKey("w")` … `await wait(s)` … `releaseKey("w")`.
- Slow scenes: keep simulated time short (≤10 s) and split scenarios across runs.
