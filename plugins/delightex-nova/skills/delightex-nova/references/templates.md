# Nova code templates

Verify any signature you are unsure of with `docs_read` before using it.

## Scene-builder: idempotent compound object

`ItemHandle.getByName(name)` returns a non-null handle (a missing name fails the run), so
check existence with `scene_get_info` first. If the object already exists, run a separate
one-line script `ItemHandle.getByName("info_kiosk").delete();` before rebuilding.

```ts
const NAME = "info_kiosk";
const SPOT = new Vector3(0, 5, 0.01); // bottom slightly above the floor to avoid z-fighting
const BASE_H = 1.0;

export async function buildScene(): Promise<void> {
  const root = ItemHandle.create({ type: "group", name: NAME });
  const base = ItemHandle.create({ type: "cuboid", name: `${NAME}_base`, width: 1.2, depth: 0.6, height: BASE_H, color: "1C2A39" });
  root.addChild(base);
  base.moveTo(base.normalizedPivotInObb({ z: -1 }), SPOT);

  const label = ItemHandle.create({ type: "text", name: `${NAME}_label`, text: "BMW i4" /* other text options: api-declarations */ });
  base.addChild(label);
  label.moveTo(label.normalizedPivotInObb({ z: -1 }), SPOT.add(new Vector3(0, 0, BASE_H + 0.05)));
}
```

Editing an existing item: `const car = ItemHandle.getByName("Hero BMW"); car.moveBy(new Vector3(0, 2, 0)); car.setPartColor("Default", "1C69D4");`

## Scene-builder: library model + AI NPC

```ts
export async function buildScene(): Promise<void> {
  const guide = await LibraryItemHandle.create("Regular man", { name: "sales_consultant" }); // exact library name from library_search
  guide.root.moveTo(guide.root.normalizedPivotInSubtreeObb({ z: -1 }), new Vector3(2, 6, 0));
  guide.root.setNpcPrompt("You are a friendly BMW sales consultant. Answer briefly in Traditional Chinese.");
  guide.root.setNpcVoice("coral");
}
```

## Play-mode: continuous driving controls

```ts
const car = Scene.getItem("Player car") as BaseItem;
const TOP = 26, ACCEL_LOW = 14, ACCEL_HIGH = 6, BRAKE = 30, COAST = 4, TURN = 1.6;
const HIT_KEEP = 0.95, HIT_FLOOR = 12, HIT_COOLDOWN = 0.8;
let speed = 0, lastHit = -10, clock = 0;

Time.scheduleRepeating(dt => {
  clock += dt;
  if (Input.isKeyDown("w")) speed += (speed < TOP * 0.6 ? ACCEL_LOW : ACCEL_HIGH) * dt; // quick launch, taper near top
  else if (Input.isKeyDown("s")) speed -= BRAKE * dt;
  else speed -= Math.sign(speed) * Math.min(Math.abs(speed), COAST * dt);
  if (Input.isKeyDown("space")) speed -= Math.sign(speed) * Math.min(Math.abs(speed), BRAKE * dt);
  speed = Math.max(-8, Math.min(TOP, speed));
  const steer = (Input.isKeyDown("a") ? 1 : 0) - (Input.isKeyDown("d") ? 1 : 0);
  if (Math.abs(speed) > 0.5) car.transform.rotateLocal(new Vector3(0, 0, 1), steer * TURN * dt * Math.sign(speed));
  car.transform.translateLocal(new Vector3(0, speed * dt, 0));
});

car.onCollisionEnter(other => {
  if (!other.hasTag("rival") || clock - lastHit < HIT_COOLDOWN) return;
  lastHit = clock;
  speed = Math.max(Math.min(speed, HIT_FLOOR), speed * HIT_KEEP); // mild slowdown, never a dead stop
});
```

## Play-mode: clickable item + HUD panel

```ts
const screen = Scene.getItem("Film screen") as Cuboid;   // must not have a group ancestor
screen.input.onHover(h => { screen.color = h ? new Color("#FFD966") : new Color("#FFFFFF"); });
screen.input.onClick(() => {
  const panel = GUI.HUD.showInfoPanel({ title: "BMW Films", text: "Choose a film.", onHide: () => Debug.log("closed") });
  Time.schedule(() => panel.dispose(), 8);
});
```

## Play-mode: camera move on a walk camera

```ts
const cam = Scene.getItem("Camera") as CameraItem;
cam.movement = "fly";
cam.transition.lookAt({ position: new Vector3(4, -6, 3), target: new Vector3(0, 0, 1), duration: 1.2 })
  .setEase(Easing.easeInOutCubic)
  .onFinish(() => { cam.movement = "walk"; });
```

## Test: drive like a player and measure

```ts
Tests.defineTest("car launches quickly", async () => {
  await Player.startPlay();
  const car = Player.getSingleItemByName("Player car");
  Tests.assertThat("car", "Scene has one Player car", null, car !== null);
  const start = car!.position;
  Player.pressKey("w");
  await TestRuntime.wait(1.5);
  const d = car!.position.dist(start);
  Tests.assertThatAndContinue("launch", "Car covers > 10 m in the first 1.5 s", d.toFixed(1), d > 10);
  Player.releaseKey("w");
});
```

## Proximity greeting (verified in test1, 2026-12-09)

Builder — sign (text items need width/height/lineHeight):
```ts
const SPOT = new Vector3(9.0, -5.0, 0.02);
export async function buildScene(): Promise<void> {
  const root = ItemHandle.create({ type: "group", name: "Welcome sign" });
  const post = ItemHandle.create({ type: "cuboid", name: "Welcome sign post", width: 0.1, depth: 0.1, height: 1.2, color: "C0C6CC" });
  root.addChild(post); post.moveTo(post.normalizedPivotInObb({ z: -1 }), SPOT);
  const board = ItemHandle.create({ type: "cuboid", name: "Welcome sign board", width: 1.8, depth: 0.08, height: 1.0, color: "1C69D4" });
  root.addChild(board); board.moveTo(board.normalizedPivotInObb({ z: -1 }), SPOT.add(new Vector3(0, 0, 1.1)));
  const title = ItemHandle.create({ type: "text", name: "Welcome sign title", text: "WELCOME", color: "FFFFFF", width: 1.6, height: 0.4, lineHeight: 0.34 });
  board.addChild(title); title.moveTo(title.obbCenter, SPOT.add(new Vector3(0, -0.06, 1.76))); // just in front of the -Y face
}
```

Play script — greet once per approach, bubble + testable GUI card:
```ts
const board = Scene.getItem("Welcome sign board") as BaseItem;
const player = Scene.getItem("Camera") as BaseItem;          // walk camera = player
const GREET_R = 3.5, RESET_R = 4.5, SHOW = 4, GAP = 5;
const GREETING = "Welcome to BMW 4S Center!";              // English: GUI shows CJK as boxes

const cls = new GUI.ViewClass("welcome-toast");
GUI.Screen.stylesheet.select().ofClass(cls).rule(r => {
  r.insets = new GUI.Insets(12, 20, 12, 20); r.maxWidth = 320; r.cornerRadius = 12;
  r.backgroundColor = new ColorWithAlpha("#E61C69D4"); r.contentColor = Color.white.withAlpha(); r.fontSize = 24;
});
const overlay = new GUI.AbsLayout(), row = new GUI.StackLayout(), card = new GUI.StackLayout(), label = new GUI.Label();
row.lineStretch = true; row.lineAlignment = "center";
card.addViewClasses(cls); label.multiline = true; label.text = GREETING;
card.addLast(label); row.addLast(card); overlay.addLast(row);
overlay.setLeft(row, 0); overlay.setRight(row, 0); overlay.setTop(row, 90);   // below the top button bar
GUI.Screen.root.addLast(overlay); card.visible = false;

let armed = true, clock = 0, last = -GAP;
Time.scheduleRepeating(dt => {
  clock += dt;
  const p = player.transform.position, c = board.center;
  const d = Math.hypot(p.x - c.x, p.y - c.y);
  if (armed && d < GREET_R && clock - last >= GAP) {
    armed = false; last = clock; board.speech = GREETING; card.visible = true;
    Time.schedule(() => { board.speech = null; card.visible = false; }, SHOW);
  } else if (d > RESET_R) armed = true;
});
```
