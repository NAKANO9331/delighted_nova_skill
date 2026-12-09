# Student words → Nova concepts → defaults

Use this to fill TARGET and BEHAVIOR when the student is vague. Defaults are starting
values; mark them "(default)" when shown to the student.

| Student says | Means in Nova | Surface | Default values when unstated |
|---|---|---|---|
| "put a car" / "add a person" / "place a sofa" | Library model (`library_search`) placed on the floor | builder | Within 10 m of the camera, facing the camera, on z = 0 |
| "make a wall / stage / sign" | Primitives (cuboid, cylinder, text) in a group | builder | Real-world size (wall 3 m high, stage 0.3 m) |
| "change the color" / "make it BMW blue" | `setColor` (primitive) / `setPartColor` (model colored part) | builder | BMW blue `1C69D4`, white `FFFFFF`, dark `1C2A39` |
| "can talk" / "answers questions" / "salesperson" / "tour guide" | AI NPC: `setNpcPrompt` + `setNpcVoice` on a model root | builder | Friendly, short answers, student's language, voice `coral` (female) / `echo` (male) |
| "text above the head" / "says one line" | Static speech bubble `setSpeech` | builder | — |
| "spins" / "moves" / "goes back and forth" | Repeating motion in play script (`transition` or `Time.scheduleRepeating`) | play | Turntable: 1 turn per 20 s; back-and-forth: 2 m over 3 s |
| "drivable" / "drive a car" / "racing" | Vehicle controller in play script, camera following | play | W/S throttle/brake, A/D steer, Space brake, top 26 m/s, 15 m/s within 1.5 s, collision keeps 95% speed with 0.8 s cooldown |
| "walk around" / "third person" / "character" | Third-person controller (`CharacterController` + `SpringArm`) | play | WASD, mouse look |
| "click it" / "press a button" | `item.input.onClick` (item must not be inside a group) | play (+ builder for the button) | Hover highlight; response within 0.5 s |
| "pop-up" / "show info" / "quiz" | `GUI.HUD.showInfoPanel` / `showChoicePanel` / `showQuizPanel` | play | Closes on click or after 8 s; panel text in English (GUI shows Chinese as boxes) |
| "score" / "coins" / "stars" / "timer" | HUD view + state variables, `Time.schedule` | play | Top-center counter, large font |
| "play a video" / "show an ad" | Video asset (`AssetItemHandle`) on a screen + click to play | builder + play | 16:9 screen 3 m wide |
| "sound effect" / "background music" | Sound asset loaded by name in play script | play | Volume moderate; upload may need the student to import |
| "switch scene" / "next level" | Scene navigation (`/play-mode/typescript/state-and-navigation`) | play | Triggered by reaching a goal or a button |
| "move the camera there" / "close-up" | Camera transition (`movement = "fly"` first) | play | 1.2 s ease in-out, return to walk after |
| "sky" / "night" / "environment" | `setEnvironment` with an id from `scene_list_environments` | builder | — |
| "lighting" / "make it brighter" | Point or spot light items | builder | ≤ 5 lights per scene (many lights slow Play) |
| "don't touch anything else" / "keep the rest working" | LIMIT | — | Always include, even if unstated |
| "make it look nicer" | Ambiguous → ask one question or propose 2–3 concrete changes | — | — |

## Default LIMIT lines (pick those that apply)
- Don't change other scenes.
- Don't delete or move items outside TARGET.
- Don't edit existing scripts unless TARGET names that script.
- Keep the current camera and controls.
- Keep working NPC dialogue, buttons and scoring.

## Turning CHECK into tests
| CHECK wording | Test pattern |
|---|---|
| "X appears next to Y" | `scene_get_item_details` distance, screenshot |
| "pressing W moves the car forward" | `pressKey("w")`, `wait(1.5)`, distance > threshold |
| "clicking opens a panel" | `item.click()`, `waitUntil(2, () => Views…visible)` (see `/play-mode/typescript/testing/ui`) |
| "it spins" | rotation/forward vector changes while position stays within 0.1 m |
| "the NPC can chat" | builder check: NPC prompt set (can't test conversation in a test script) — screenshot + tell the student to try it in Play |
