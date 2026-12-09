# Five-part prompt card (for students)

Copy the whole block below into Claude, ChatGPT or Dexi and fill in the [brackets]. If you don't know what to put in a slot, write "you decide".

```
Please make the following change in Delightex Nova:

01 SCOPE    Project [project name], scene [scene name]
02 TARGET   Use / add [item name or description, e.g. a blue welcome sign next to the entrance]
03 BEHAVIOR When the player [does what, e.g. walks within 3 m / clicks / presses E]
            then [what happens, e.g. a welcome message appears at the top of the screen for 4 s]
04 LIMIT    Do not change [what to protect, e.g. other scenes, the existing cars and NPCs, existing scripts]
05 CHECK    After it's done, in Play I should see [a checkable result, e.g. the message appears within 1 s of walking up and disappears after 4 s]

When you're done, test the CHECK and tell me whether each item passed.
```

## Tips for each part
| Part | Vague | Clear |
|---|---|---|
| SCOPE | "in the game" | "scene BMW 4S Center" |
| TARGET | "that car" | "the Hero BMW on the turntable" |
| BEHAVIOR | "the car should spin" | "after Play starts, one full turn every 20 s" |
| LIMIT | (left out) | "don't touch the other cars or the NPC" |
| CHECK | "looks good" | "within 5 s of Play the car's facing has changed" |

## Reminders
- One feature at a time. Build it, test it, then add the next.
- Numbers beat adjectives: meters, seconds, speed, color codes.
- Write on-screen text (buttons, pop-ups) in English. Chinese and emoji can show up as empty boxes.
- If the project is already shared (Publish), publish again after changes so the shared link updates.
