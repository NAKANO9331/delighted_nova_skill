# Student words → Nova concepts → defaults

Use this to fill TARGET and BEHAVIOR when the student is vague. Defaults are starting
values; mark them 「（預設）」 when shown to the student.

| Student says | Means in Nova | Surface | Default values when unstated |
|---|---|---|---|
| 放一台車 / 加一個人 / 擺沙發 | Library model (`library_search`) placed on the floor | builder | Within 10 m of the camera, facing the camera, on z = 0 |
| 做一個牆/台子/招牌 | Primitives (cuboid, cylinder, text) in a group | builder | Real-world size (wall 3 m high, stage 0.3 m) |
| 換顏色 / 變成 BMW 藍 | `setColor` (primitive) / `setPartColor` (model colored part) | builder | BMW blue `1C69D4`, white `FFFFFF`, dark `1C2A39` |
| 會講話 / 可以問問題 / 店員 / 導覽員 | AI NPC: `setNpcPrompt` + `setNpcVoice` on a model root | builder | Friendly, short answers, student's language, voice `coral` (female) / `echo` (male) |
| 頭上有字 / 說一句話 | Static speech bubble `setSpeech` | builder | — |
| 會轉 / 會動 / 來回移動 | Repeating motion in play script (`transition` or `Time.scheduleRepeating`) | play | Turntable: 1 turn per 20 s; back-and-forth: 2 m over 3 s |
| 可以開 / 開車 / 賽車 | Vehicle controller in play script, camera following | play | W/S throttle/brake, A/D steer, Space brake, top 26 m/s, 15 m/s within 1.5 s, collision keeps 95% speed with 0.8 s cooldown |
| 走路 / 第三人稱 / 角色 | Third-person controller (`CharacterController` + `SpringArm`) | play | WASD, mouse look |
| 點一下 / 按按鈕 | `item.input.onClick` (item must not be inside a group) | play (+ builder for the button) | Hover highlight; response within 0.5 s |
| 跳出視窗 / 顯示說明 / 問答 | `GUI.HUD.showInfoPanel` / `showChoicePanel` / `showQuizPanel` | play | Closes on click or after 8 s; panel text in English (GUI shows Chinese as boxes) |
| 分數 / 金幣 / 星星 / 計時 | HUD view + state variables, `Time.schedule` | play | Top-center counter, large font |
| 播影片 / 放廣告 | Video asset (`AssetItemHandle`) on a screen + click to play | builder + play | 16:9 screen 3 m wide |
| 音效 / 背景音樂 | Sound asset loaded by name in play script | play | Volume moderate; upload may need the student to import |
| 切換場景 / 下一關 | Scene navigation (`/play-mode/typescript/state-and-navigation`) | play | Triggered by reaching a goal or a button |
| 鏡頭移過去 / 特寫 | Camera transition (`movement = "fly"` first) | play | 1.2 s ease in-out, return to walk after |
| 天空 / 晚上 / 環境 | `setEnvironment` with an id from `scene_list_environments` | builder | — |
| 燈光 / 打亮 | Point or spot light items | builder | ≤ 5 lights per scene (many lights slow Play) |
| 不要動到其他的 / 其他正常 | LIMIT | — | Always include, even if unstated |
| 弄好看一點 | Ambiguous → ask one question or propose 2–3 concrete changes | — | — |

## Default LIMIT lines (pick those that apply)
- 不修改其他場景。
- 不刪除或移動 TARGET 以外的物件。
- 不改動既有腳本，除非 TARGET 指名該腳本。
- 保留目前的相機與操作方式。
- 保留已能運作的 NPC 對話、按鈕與計分。

## Turning CHECK into tests
| CHECK wording | Test pattern |
|---|---|
| X 出現在 Y 旁邊 | `scene_get_item_details` distance, screenshot |
| 按 W 後車子前進 | `pressKey("w")`, `wait(1.5)`, distance > threshold |
| 點了會跳出面板 | `item.click()`, `waitUntil(2, () => Views…visible)` (see `/play-mode/typescript/testing/ui`) |
| 會轉 | rotation/forward vector changes while position stays within 0.1 m |
| NPC 可以對話 | builder check: NPC prompt set (can't test conversation in a test script) — screenshot + tell the student to try it in Play |
