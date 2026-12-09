# Rough request → completed five-part prompt

Each example shows what the student typed, what you found by inspecting the scene, and
the prompt you show back. Item, model and asset names here are illustrative — always use names returned by `scene_get_info`, `library_search` and `project_list_assets`. 「（預設）」 marks assumptions.

## 1. 「做一個 BMW 展間，車子要能轉」
Inspection: scene "BMW 4S Center" active; model "Hero BMW" exists; no turntable.
```
01 SCOPE    場景「BMW 4S Center」
02 TARGET   現有「Hero BMW」；新增圓形轉台「Hero turntable」（直徑 6 m、高 0.2 m，深灰色）（預設）
03 BEHAVIOR 進入 Play 後，轉台帶著車子每 20 秒轉一圈（預設），不停止
04 LIMIT    不移動其他車輛、NPC 與牆面；不修改既有腳本
05 CHECK    Play 5 秒內車子朝向改變超過 60°，車子中心位置移動小於 0.1 m
```
Tip to student: 下次可以直接寫出轉速和要轉的物件名稱。

## 2. 「我想要一個店員可以回答問題」
Inspection: no NPC in scene; library has "Business woman".
```
01 SCOPE    場景「BMW 4S Center」
02 TARGET   新增 Library 模型「Business woman」，命名「Sales consultant Lena」，站在入口旁、面向門口（預設）
03 BEHAVIOR 玩家走近點擊她即可對話；她是 BMW 銷售顧問，用繁體中文簡短介紹車款與試駕預約（預設）
04 LIMIT    不改動展車與現有按鈕
05 CHECK    Play 時 Lena 出現在入口 3 m 內、頭上有 AI 對話圖示；點擊可開始對話
```
Tip: 寫清楚 NPC 的身分、知道什麼、說話風格。

## 3. 「按那個螢幕會播影片」
Inspection: item "Film screen" exists inside group "Theater"; project has video asset "BMW film".
```
01 SCOPE    場景「BMW 4S Center」
02 TARGET   「Film screen」與影片素材「BMW film」
03 BEHAVIOR 點擊螢幕 → 跳出選片面板（片名在上、來源在下），選擇後在螢幕上播放；再點一次暫停（預設）
04 LIMIT    不移動螢幕位置；不影響其他可點擊物件
05 CHECK    Play 中點擊螢幕 1 秒內出現面板；兩行文字不重疊；選片後影片開始播放
```
Note: "Film screen" is inside a group — move it out of the group (or make it a child of
the wall cuboid) so only the screen highlights on hover. Tell the student why.

## 4. Fix request: 「撞到別的車減速太多，起步也太慢」
Inspection: script "CityGarageLogic" has collision multiplier 0.8 and linear acceleration.
```
01 SCOPE    場景「Level 1 · City Pulse」，腳本「CityGarageLogic」
02 TARGET   玩家車輛的加速與撞擊處理
03 BEHAVIOR 撞到對手：速度保留 80% → 95%，最低不低於 12 m/s，冷卻 0.8 秒；起步：0 → 15 m/s 由約 3 秒縮短為 1.5 秒
04 LIMIT    極速 26 m/s、轉向、圈數、金幣與排名邏輯都不變
05 CHECK    按住 W 1.5 秒車速 ≥ 15 m/s；撞到對手後 0.1 秒內車速 ≥ 撞前的 90%
```

## 5. Real trial run: 「4S 店門口放一個歡迎牌子，靠近會跟我打招呼」 (test1, 2026-12-09)
Inspection: scene "BMW 4S Center"; player (walk "Camera") starts at (7.04, −10.29) just inside
the entrance facing +Y; no staff NPC in this project, so the sign itself greets.
```
01 SCOPE    project_stu（test1），場景「BMW 4S Center」
02 TARGET   新增「Welcome sign」（藍底白字 WELCOME / BMW 4S Center，高約 2.2 m），立在入口內約 6.6 m、走道右側；新增腳本「WelcomeGreeting」
03 BEHAVIOR 玩家走到牌子 3.5 m 內 → 牌子對話泡泡＋畫面上方提示卡「Welcome to BMW 4S Center!」4 秒；離開 4.5 m 後再回來才會再打招呼，間隔至少 5 秒
04 LIMIT    不改其他場景、既有物件與腳本（ColorStudio、FilmTheater）
05 CHECK    牌子貼地且在入口 7 m 內；起點不觸發；走近 1 秒內出現提示卡且牌子在視野 40° 內；4 秒後消失；手機寬 360 也放得下；影片螢幕仍可點
```
What the first attempts got wrong (all caught by screenshots/tests): sign 5.65 m from the
entrance and off-screen when it greeted; bubble never visible in screenshots; Chinese and
emoji shown as boxes in the GUI card; card 378 units wide on a phone. Final run: 12/12 passed.

## 6. Too vague: 「弄得好看一點」
Do not guess silently. Offer 2–3 concrete options in one question, default first:
「我可以 (A) 加展間燈光與地毯（預設），(B) 換夜晚環境並加霓虹招牌，(C) 統一成 BMW 藍白配色。選哪個？」
Then build the chosen one with a full five-part prompt.
