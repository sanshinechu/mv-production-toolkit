# 01_MV製作（mv-production-toolkit）

AI MV 製作工具箱：15 支 MV skill 的專案副本、三方共審接點、Colab H3／Google Flow／Magnific 影片分流、組裝與檢查腳本。

## 現行流程（2026-10）

```
新專案       python scripts/new_mv.py "<MV名>"  → outputs/<MV名>/（照裡面 README 的進度檢核做）
企劃～影片提示詞  15_ai共筆工作流 cowrite --flow mv（影片提示詞為審核模式，三家「無意見」）
           實際順序：企劃 → 歌詞曲風 → 老師 SUNO 生歌 → 主角造型 → 分鏡表 → 分鏡圖 → 影片提示詞
分鏡表       mv-11 → outputs/<MV名>/storyboard_vN.md（開頭一句導演任務＋每鏡「感覺」欄；所有腳本共用；先定分鏡表再生分鏡圖，2026-11-01 老師定）
分鏡圖       mv-03 寫提示詞 → mv-12 照分鏡表逐鏡生，檔名 cutNN_*（老師說「直接生圖」才生）
           mv-04 選用：同一場景先試 9 個機位再挑；mv-05 挑重點放大
影片分流 🅰  Colab H3：--flow mv-h3 審核 → h3_specs_from_review.py → %run h3_guard.py（一定用 %run，!python 放不掉 GPU；守護會自己叫 h3_batch.py；三家皆可經 colab_bridge.py 代跑，但橋接分頁放不掉 GPU、跑完要老師手動中斷）
         🅱  Google Flow：--flow mv-flow 審核 → flow_auto.py run jobs.json（預演）→ 老師說直接生影片 → run jobs_hardest.json --project <預演網址> --go（最難一鏡）→ 老師看過 → run jobs.json（拿掉已生的鏡）--project <同網址> --go（三家皆可代跑；該台先 login 一次）
         🅲  Magnific／🅳 Kling.ai：三家皆可經 MCP 代跑（細節見分流文件）
收片檢查     collect_videos.py（1920×1080、24 fps、秒數、缺鏡）
組裝         make_mv.py --videos --storyboard --size 1920x1080 → review_mv.py
⛔ 三家抽幀  Claude／Codex／Antigravity 各自看 review/ 兩張圖都說 OK 才算完成 → 打包上傳
```

- **影片路線唯一依據**：[docs/影片分流策略.md](docs/影片分流策略.md)（其他文件只連過去，不抄）
- **三種影片怎麼分、各自的流程**：[三種影片工作流（總覽圖）](../../工作筆記本/專案紀錄/影片工作流總覽/三種影片工作流.png)（MV／自己素材／程式模擬教學影片；放在工作筆記本，不進 git，原始檔是同資料夾的 .html）
- 畫面規範：[docs/影片製作基本原則.md](docs/影片製作基本原則.md)
- Flow 對白混音：[docs/Flow對白音軌銜接.md](docs/Flow對白音軌銜接.md)（只保留指定鏡頭與秒段，沿用歌曲閃避與字幕避讓）
- **Flow 角色固定語音（MV_15）**：[docs/Flow角色固定語音.md](docs/Flow角色固定語音.md)（定妝後選音色、雙鏡聽審、後續換台詞重用同一個語音資源；聲音師→影像師→後製師）
- 單一 MV 範本：[MV專案範本/](MV專案範本/)
- MV skill 正本在 dotfiles `.skills/`，同步方式見 [CLAUDE.md](CLAUDE.md)「MV skill 的正本與同步」
- 想用「AI 製片廠」8 個角色（編劇師／導演師／美術師／影像師／聲音師／後製師／品管師／製片指揮師）稱呼現有 skill，見 `ai-production-studio`（純對照與路由層，流程細節仍看本節與 `MV_WORKFLOW_GUIDE`）
- 外部教材的比對與落地紀錄：[docs/參考比對_DSLab研習.md](docs/參考比對_DSLab研習.md)（2026-10-30，含當天落地的放大分流、資產狀態表、🅰 第 3.5 步、Omni 嘴型查證）、[docs/參考比對_山獅霸工作流.md](docs/參考比對_山獅霸工作流.md)（2026-10-09 分析，**H3 那幾節已於 2026-10-30 依「🅰 Colab H3 是主路線」翻案**）、[docs/參考比對_山獅霸Colab工作流.md](docs/參考比對_山獅霸Colab工作流.md)（2026-10-31，Colab 版；audio.fixed 已測過並接進 🅰 唱歌鏡）、[docs/參考比對_阿亮AI電影感短片.md](docs/參考比對_阿亮AI電影感短片.md)（2026-11-01，入門講義；11-01 已落地：mv-11 導演任務／「感覺」欄／景別規則、畫面欄剪輯接點提示（動作切／形狀對接）；mv-06 運鏡位置待實測；工具來源擱置）
- 舊流程（10 步、第二版、12 步、舊專案範本、九宮格大圖、Wan 本機、舊交接與 skill 對照）都在 [docs/_歷史/](docs/_歷史/)，**不要照著做**

---

> 🗄️ **以下到檔尾都是舊版網頁介面（12 步導覽）的說明**，跟上面的「現行流程」不同步；做新 MV 照上面，不要照下面的步驟與命名。

## 網頁介面（舊版 12 步導覽，仍可用）

這是一個 AI MV 製作流程指南專案，目前包含 Markdown 指南與靜態網頁介面。

## 使用方式

舊的 12 步導覽頁現在是 `index.html.backup`（改名成 .html 再開）；`index.html` 自 2026-10-18 起改成直接跳到工作筆記本的「三種影片工作流」總覽圖（2026-11-01 起只留那一份正本）。不需要安裝套件，也不需要啟動伺服器。

網頁功能包含：

- MV 製作 12 步（Step 1 到 Step 12）步驟導覽
- 每個步驟的目的、輸入、工具、產出
- 可直接複製的 AI 指令
- 常用設定表單，可快速組合 Prompt
- Firebase Google 登入
- 儲存與讀取自己的 MV 專案設定
- 生成前檢查清單
- 常見修正方向

## Firebase

- Firebase project ID：`dancing-and-music-mv-115`
- 資料庫：**Realtime Database**（網頁實際使用；規則見 `database.rules.json`）
- 登入方式：Google 登入
- 資料路徑：`users/{uid}/mvProjects/{projectId}`

安全規則限制每位登入使用者只能讀寫自己的資料。

> 註：專案也設定了 Firestore（`firestore.rules`、`firestore.indexes.json`、ID `mv-projects`、位置 `asia-east1`），但目前前端網頁未使用，保留作為日後擴充的備用。

## 主要檔案

- `index.html`：跳轉到工作筆記本的總覽圖；舊網頁主畫面在 `index.html.backup`
- `styles.css`：網頁樣式
- `script.js`：步驟資料、切換與複製功能
- `firebase-config.js`：前端 Firebase SDK 設定
- `firebase.json`：Firebase 專案設定
- `database.rules.json`：Realtime Database 安全規則（網頁實際使用）
- `firestore.rules`：Firestore 安全規則（備用，前端未使用）
- `firestore.indexes.json`：Firestore 索引設定（備用）
- 舊版指南已移到 `docs/_歷史/`

## MV 素材命名建議（舊網頁版；新專案改用 `MV專案範本/` 的結構）

- `01_歌詞與曲風.md`
- `02_主角設計_prompt.md`
- `03_主角參考圖.png`
- `04_九宮格分鏡.png`
- `05_分鏡放大_01.png`
- `06_影片提示詞_01.md`
- `07_角色風格變體_01.png`
- `08_空拍圖_01.png`
- `09_Flow_首尾幀提示詞_01.md`
- `10_電影感打光指令_01.md`
- `output_Flow_成品片段_01.mp4`

## 建議下一步（舊網頁版當時的規劃）

- 補一組「從主題到成品」的完整示範
- 依實際使用情境微調各步驟 Prompt
- 若要對外分享，再視需求啟用 GitHub Pages
