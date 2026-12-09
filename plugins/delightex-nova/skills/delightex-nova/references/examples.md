# Rough request → completed five-part prompt

Each example shows what the student typed, what you found by inspecting the scene, and
the prompt you show back. Item, model and asset names here are illustrative — always use names returned by `scene_get_info`, `library_search` and `project_list_assets`. "(default)" marks assumptions.

## 1. "Make a BMW showroom where the car spins"
Inspection: scene "BMW 4S Center" active; model "Hero BMW" exists; no turntable.
```
01 SCOPE    Scene "BMW 4S Center"
02 TARGET   Existing "Hero BMW"; new round turntable "Hero turntable" (6 m diameter, 0.2 m high, dark grey) (default)
03 BEHAVIOR After Play starts, the turntable carries the car one full turn every 20 s (default), without stopping
04 LIMIT    Don't move other cars, NPCs or walls; don't edit existing scripts
05 CHECK    Within 5 s of Play the car's facing changes by more than 60°, and its center moves less than 0.1 m
```
Tip to student: next time, state the spin speed and the exact item to rotate.

## 2. "I want a salesperson who can answer questions"
Inspection: no NPC in scene; library has "Business woman".
```
01 SCOPE    Scene "BMW 4S Center"
02 TARGET   New library model "Business woman", named "Sales consultant Lena", standing by the entrance facing the door (default)
03 BEHAVIOR The player walks up and clicks her to chat; she is a BMW sales consultant who briefly introduces models and test-drive booking, in the student's language (default)
04 LIMIT    Don't change the display cars or existing buttons
05 CHECK    In Play, Lena is within 3 m of the entrance with the AI chat icon above her head; clicking starts a conversation
```
Tip: say clearly who the NPC is, what they know, and how they talk.

## 3. "Clicking the screen plays a video"
Inspection: item "Film screen" exists inside group "Theater"; project has video asset "BMW film".
```
01 SCOPE    Scene "BMW 4S Center"
02 TARGET   "Film screen" and video asset "BMW film"
03 BEHAVIOR Click the screen → a picker panel opens (title on top, source below); choosing plays it on the screen; clicking again pauses (default)
04 LIMIT    Don't move the screen; don't affect other clickable items
05 CHECK    In Play, clicking the screen shows the panel within 1 s; the two text lines don't overlap; the video starts after choosing
```
Note: "Film screen" is inside a group — move it out of the group (or make it a child of
the wall cuboid) so only the screen highlights on hover. Tell the student why.

## 4. Fix request: "Hitting other cars slows me down too much, and it starts too slowly"
Inspection: script "CityGarageLogic" has collision multiplier 0.8 and linear acceleration.
```
01 SCOPE    Scene "Level 1 · City Pulse", script "CityGarageLogic"
02 TARGET   Player car acceleration and collision handling
03 BEHAVIOR Hitting a rival: keep 80% → 95% of speed, never below 12 m/s, 0.8 s cooldown; start: 0 → 15 m/s in 1.5 s instead of about 3 s
04 LIMIT    Top speed 26 m/s, steering, laps, coins and ranking logic stay the same
05 CHECK    Holding W for 1.5 s reaches ≥ 15 m/s; within 0.1 s after hitting a rival, speed is ≥ 90% of the speed before the hit
```

## 5. Real trial run: "Put a welcome sign at the showroom entrance that greets me when I get close" (test1, 2026-12-09)
Inspection: scene "BMW 4S Center"; player (walk "Camera") starts at (7.04, −10.29) just inside
the entrance facing +Y; no staff NPC in this project, so the sign itself greets.
```
01 SCOPE    project_stu (test1), scene "BMW 4S Center"
02 TARGET   New "Welcome sign" (blue with white text WELCOME / BMW 4S Center, about 2.2 m tall), about 6.6 m inside the entrance on the right of the aisle; new script "WelcomeGreeting"
03 BEHAVIOR Player within 3.5 m of the sign → speech bubble on the sign + pop-up at the top of the screen "Welcome to BMW 4S Center!" for 4 s; greets again only after leaving 4.5 m and coming back, at least 5 s apart
04 LIMIT    Don't change other scenes, existing items or scripts (ColorStudio, FilmTheater)
05 CHECK    Sign stands on the floor within 7 m of the entrance; not triggered at the start point; pop-up appears within 1 s of walking up with the sign within 40° of view; disappears after 4 s; fits a 360-wide phone screen; the video screen is still clickable
```
What the first attempts got wrong (all caught by screenshots/tests): sign 5.65 m from the
entrance and off-screen when it greeted; bubble never visible in screenshots; Chinese and
emoji shown as boxes in the GUI card; card 378 units wide on a phone. Final run: 12/12 passed.

## 6. Too vague: "Make it look nicer"
Do not guess silently. Offer 2–3 concrete options in one question, default first:
"I can (A) add showroom lighting and carpet (default), (B) switch to a night environment with a neon sign, or (C) restyle everything in BMW blue and white. Which one?"
Then build the chosen one with a full five-part prompt.
