# delighted_nova_skill

讓 AI 幫你在 Delightex Nova 建構 3D 場景的 skill。你只要用一句話描述想要的效果，Claude 就會先補成五段式 prompt（SCOPE／TARGET／BEHAVIOR／LIMIT／CHECK），再直接在你的 Nova 專案裡做出來並自動測試。

## 安裝（Claude 桌面 App，約 5 分鐘）

全部在 Claude 桌面 App 裡點選完成，不需要終端機或指令。

### 1. 下載 skill

點這個連結下載 **[delightex-nova.zip](https://github.com/NAKANO9331/delighted_nova_skill/releases/latest/download/delightex-nova.zip)**。

下載後**不要解壓縮**。

### 2. 上傳 skill 到 Claude

1. 打開 Claude 桌面 App，點左下角頭像 → **Settings → Capabilities**，確認 **Code execution and file creation** 是開啟的。
2. 到 **Customize → Skills**，按 **+ → Create skill → Upload a skill**。
3. 選剛才下載的 `delightex-nova.zip`。
4. 清單出現 **delightex-nova**，並確認開關是開啟的。

### 3. 連接 Nova

1. 用瀏覽器打開 [delightex.com/nova/mcp](https://www.delightex.com/nova/mcp)，在「Claude」分頁按 **Connect to Claude**。
2. Claude 會打開「新增自訂連接器」畫面，名稱 `Delightex Nova`、網址 `https://mcp.nova.delightex.com/mcp` 都已填好。其他選項保持預設，按 **Add**。
3. 在跳出的頁面登入 Nova 帳號，按同意。

### 4. 開新對話測試

在 Claude 的**一般對話（Chat）**開一個**新對話**，輸入：

> 我想讓車子會轉，先幫我寫 prompt 就好

Claude 回覆 01 SCOPE 到 05 CHECK 五行的 prompt，就代表安裝成功。

請使用一般對話（Chat），不要用 Code 分頁：Code 分頁讀不到你在 Customize 上傳的 skill。

## 更新 skill

老師更新後，重新下載 [delightex-nova.zip](https://github.com/NAKANO9331/delighted_nova_skill/releases/latest/download/delightex-nova.zip)，到 **Customize → Skills** 刪除舊的 delightex-nova，再上傳新的即可。

## 常見問題

| 狀況 | 解法 |
| --- | --- |
| 上傳時說找不到 skill | 不要自己解壓縮再壓縮，直接上傳下載的原始 zip |
| Claude 說沒有 Nova 工具或要求登入 | Customize → Connectors → Delightex Nova → Connect 重新登入，再開新對話 |
| 剛裝好卻沒反應 | 一定要開**新**對話，舊對話看不到新裝的東西 |
| 看不到 Add custom connector | 學校帳號可能要管理員先開放；免費方案最多只能加 1 個自訂連接器 |
| 畫面上的中文變成方塊 | Nova 的畫面文字目前不支援中文，skill 會自動改用英文 |
| 想還原 AI 改的東西 | 跟 Claude 說「刪掉剛剛新增的東西」；改動既有內容前，skill 會先備份場景 |

---

## 其他安裝方式（選用）

### ChatGPT

1. 下載上面的 zip，到 **Plugins → Skills → Add → Upload from your computer** 上傳。
2. **Plugins** → 搜尋「Delightex Nova」→ **Install plugin** 並登入 Nova。
3. 開新對話使用。

### Claude Code（終端機，需付費方案）

```
/plugin marketplace add NAKANO9331/delighted_nova_skill
/plugin install delightex-nova@nova-skills
```

這個 plugin 內建 Nova MCP 連線，裝完輸入 `/mcp` → nova 登入即可。若終端機找不到 `claude` 指令，請參考 [官方安裝說明](https://code.claude.com/docs/en/setup)。

## Repo 結構

```
delighted_nova_skill/
├── plugins/delightex-nova/
│   ├── .claude-plugin/plugin.json       Claude Code plugin 資訊
│   ├── .mcp.json                        內建的 Nova MCP 連線設定
│   └── skills/delightex-nova/           skill 本體（SKILL.md + references/）
├── .claude-plugin/marketplace.json      Claude Code marketplace 清單
├── .github/workflows/release.yml        推送版本標籤時自動打包並發佈 Release
└── scripts/build_zip.py                 打包並檢查（Actions 和本機都用它）
```

學生下載的 zip 不放在 repo 裡，而是由 GitHub Actions 自動產生，附在 [Releases](https://github.com/NAKANO9331/delighted_nova_skill/releases) 頁面。

## 發佈新版（維護者）

1. 修改 `plugins/delightex-nova/skills/delightex-nova/` 裡的檔案。
2. 把 `plugins/delightex-nova/.claude-plugin/plugin.json` 和 `.claude-plugin/marketplace.json` 的 `version` 都加一，例如 `1.0.0` → `1.0.1`。
3. （選用）本機先執行 `python scripts/build_zip.py` 檢查：description ≤ 200 字元、兩個版本號一致、引用的 references 檔案都存在。
4. commit 並推上 GitHub，再推一個和版本號相同的標籤：

```
git tag v1.0.1
git push origin main v1.0.1
```

Actions 會自動檢查標籤和版本號是否一致、打包 zip，並建立 Release。學生的下載連結 `releases/latest/download/delightex-nova.zip` 會自動指向最新版，不用改。打包失敗時，到 repo 的 **Actions** 分頁看錯誤訊息。
