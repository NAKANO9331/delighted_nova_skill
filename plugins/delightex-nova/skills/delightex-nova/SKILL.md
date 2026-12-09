---
name: delightex-nova
description: Turn a student's rough idea for a Delightex Nova 3D scene into a 5-part prompt (SCOPE/TARGET/BEHAVIOR/LIMIT/CHECK), then build and test it with the Nova MCP.
---

# Delightex Nova: from a student's rough idea to a working scene

Use this whenever someone mentions Delightex, Nova, Dexi, a nova.delightex.com project, or
asks for a 3D/VR scene, NPC, showroom or game to be built or changed — even in one vague
sentence and even if they never say "prompt" or "MCP".

Students know what they want to *see*, not how Nova works. They write "make a BMW showroom where the car spins"
and leave out where, which objects, what triggers it, what must not break, and how to tell
it worked. Fill those gaps with sensible defaults, show the completed prompt so they learn
the pattern, then build it and prove it works.

## How to talk to students
- Reply in the student's language (English by default; Traditional Chinese with Taiwan wording if they write Chinese).
- Short sentences, no code in replies unless asked. Say "object" not "item handle", "script"
  not "play-mode script". Nova UI words (Play, Scene, Publish) stay in English.
- Never paste raw tool output or long logs; summarize what it means for their scene.
- One decision question at most per reply, with your recommended option first.

## The five-part prompt (the course pattern)

| # | Part | Question it answers | Typical gap |
|---|---|---|---|
| 01 | **SCOPE** | Which project and scene? | No scene named |
| 02 | **TARGET** | Which items to use or create? | Vague nouns ("the car") instead of exact names |
| 03 | **BEHAVIOR** | Visitor action → response | No trigger, numbers or timing |
| 04 | **LIMIT** | What must stay unchanged? | Never stated; AI rewrites working parts |
| 05 | **CHECK** | What must happen in Play? | Never stated; nobody knows when it is done |

## Workflow

### Step 0 — Make sure Nova is connected
If no Nova tools are available or they report an auth error, you cannot sign in for the
student or produce a login link. Tell them where to connect, in one line for their app
(details in `references/mcp-workflow.md`), and meanwhile do Steps 2–3 so their time isn't wasted:
- Claude (web/desktop): Customize → Connectors → Delightex Nova → Connect, then start a new chat.
- ChatGPT: Plugins → search "Delightex Nova" → Install / Connect, then start a new chat.
- Claude Code: type `/mcp` → nova → sign in.

### Step 1 — Look before you ask
`project_list` → `project_get_info` → `scene_get_info` → `script_list` (all by `projectId` +
`sceneId`). If the student named no project, list their 5 most recent projects and pick
the one matching their words; ask only if two are equally likely. Real item names, scenes
and scripts answer most gaps without bothering the student.

### Step 2 — Translate the rough idea
Map their words with `references/vocabulary.md` ("can talk" → AI NPC, "drivable" → WASD driving
script, "click and something pops up" → click + panel). Fill all five parts:
- **SCOPE**: the scene whose name matches their words, else the active one.
- **TARGET**: exact names from `scene_get_info`; new objects get a library model or
  primitives with a proposed unique English name.
- **BEHAVIOR**: trigger + response + numbers. Use `vocabulary.md` defaults when none given.
- **LIMIT**: protect other scenes, existing scripts, items outside TARGET, camera and controls.
- **CHECK**: 2–4 Play results a person can see and a test can measure, including one that
  the student can actually *see* it (on screen, in view).

If the request contains several features ("add a car, a salesperson, and scoring"), split it: one five-part
prompt per feature, build them one at a time, test each before the next.

### Step 3 — Show the prompt, ask at most what matters
Show the five-row block, marking assumptions "(default)":
```
01 SCOPE    Scene "BMW 4S Center"
02 TARGET   "Hero BMW" and turntable "Hero turntable top"
03 BEHAVIOR After Play starts, the turntable slowly rotates the car, one turn every 20 s (default)
04 LIMIT    Don't touch other scenes, the existing NPC, the camera or existing scripts
05 CHECK    Within 5 s of Play the car stays in place but its facing changes; the NPC can still chat
```
Ask **one** question only if an assumption changes the result a lot (which scene, delete
vs keep, which of two cars). Otherwise say you'll build with these defaults and go ahead.

### Step 4 — Build safely
- **Safety net first.** Nova MCP has no undo. Before deleting, moving or restyling existing
  items, or editing an existing script, duplicate the scene with
  `scene_apply_action {action:"duplicate", name:"<scene> backup <date>"}` (or `script_read` and keep
  the old script text). Pure additions don't need a backup.
- Static layout with `scene_builder_run`, behavior with `script_create_or_update`, smallest
  change that satisfies the prompt. LIMIT is binding.
- Keep a list of every item and script you create, so the student can ask to remove them.
- Read `references/pitfalls.md` before writing scripts, cameras, GUI or tests; reuse
  `references/templates.md`. Always read `/scene-builder/api-declarations` fresh before
  builder code — required fields change.
- On-screen text: GUI labels show Chinese and emoji as empty boxes, so write GUI text in
  English and tell the student why.

### Step 5 — Prove the CHECK
Turn each CHECK line into a `scene_run_test` assertion and take a screenshot from the
player's eye. Look at the screenshots, not only the numbers: speech bubbles are not drawn in
screenshots, GUI shows Chinese as boxes, an object beside the player is off-screen. When a
screenshot contradicts a passing CHECK, fix it and add an assertion that would have caught it.
If fixing changed a default (position, radius, language), say so.

### Step 6 — Teach back (keep it short)
1. Result: one or two plain sentences on what changed, plus the screenshot.
2. CHECK table: each line ✅/❌ with the measured value.
3. Final prompt: the five-part prompt with the real values, ready to reuse.
4. Next time, write it like this: one tip on which part their request was missing.
5. What you need to do yourself: e.g. press Play to try it, **Publish again** if the project is shared
   (edits don't update a published link), import a blocked upload.
6. What was added: the created items/scripts and the backup scene name, so they can undo.

## Fix requests ("crashing slows me down too much", "the button is broken")
TARGET is the existing script/item; BEHAVIOR states *before → after* with numbers
("after a crash keep 80% → 95% of speed"). `script_read` first, change only the relevant lines, and make
CHECK compare against the old behavior.

## Prompt-only requests ("write me a prompt for Dexi" / no Nova connection)
Do Steps 2–3 and stop: the five-part prompt ready to paste, plus the tip. Use
`references/student-prompt-card.md` if they want a blank template to fill in themselves.

## Undo requests ("delete what you just added", "undo")
Delete exactly the items/scripts you listed as created (`scene_builder_run` with
`ItemHandle.getByName(name).delete()`; `script_delete`), or point to the backup scene and
offer to make it active. Never delete anything you did not create without asking.

## Examples
`references/examples.md` — rough requests and their completed prompts, including a real
trial run with the problems it hit.
