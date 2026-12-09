# MV 製作專案

## 影片製作必讀規範（所有 AI 共用）

製作或修改本專案任何影片前，必須先讀取並遵守 [影片製作 6 項基本原則](docs/影片製作基本原則.md)。該文件是唯一正本，涵蓋字幕帶淨空、不印旁白原句、數字要有出處、清單逐項出現、中文字級正確、交件前抽幀。適用於所有影片製作技能與交件檢查；交接其他 AI 時必須一併提供此文件。修改原則只改正本，避免多份內容不同步。

本專案包含 MV 製作相關的 AI 指令模組，涵蓋從歌詞創作、影片生成到組裝上傳的完整流程，分為 3 個階段：「概念到設計」→「視覺生成」→「打包上傳」。

> 註：本檔（AGENTS.md）供 Codex／OpenCode／Antigravity 讀取，與 Claude Code 專用的 `CLAUDE.md`、`.claude/skills/` 內容對齊，三者請保持同步。
>
> 📌 **MV skill 正本在 dotfiles 的 `.skills/`**（2026-10-09 起）。`.claude/skills/` 與 `.agents/skills/` 裡的 `MV_WORKFLOW_GUIDE`、`mv-01`～`mv-15` 都是 `scripts/sync_mv_skills.sh --apply` 產生的副本，**不要直接改**，改了下次同步會被覆蓋。本專案獨有的 skill（`mv-production-packaging` 等）不在同步範圍。組裝與檢查腳本：`scripts/make_mv.py`、`scripts/review_mv.py`。

---

## MV_01 構思歌詞和曲風

你是一位經驗豐富的專業詞曲創作人，請根據我提供的【主題】完成以下兩個任務：

**任務一：創作一首適合用在 SUNO 生成音樂的歌詞。**

請在歌詞的每個段落前使用「方括號」來標示歌曲結構，例如：[Verse]、[Pre-Chorus]、[Chorus]、[Bridge]、[Outro] 等。

如有需要可在方括號內添加其它與情緒、人聲、和樂器相關的標籤（使用逗號相隔），例如：[Chorus, sad, soft piano, female vocal]

歌詞內可使用「圓括號」來加入隨興的人聲，例如 (耶 ~)、(喔 ~ Baby)、(啦啦啦 ~)、(還在等你)

**任務二：根據「主題」中標注的曲風，進一步為這首歌寫一段可用於 Suno 的「Style」描述，撰寫規則如下：**

使用英文撰寫，整段為一句或數句完整描述，不要使用條列式的清單。

在 Style 中詳細說明整首歌的音樂特徵，例如：節奏與律動感（例：mid-tempo）、樂器與音色（例：clean electric guitars）、情緒與氛圍（例：melancholic）、人聲風格（例：emotional）等。

【主題】請輸入主題後，再產生合適主題的歌詞

---

## MV_02 主角設計

你是一位經驗豐富的影視項目創意總監與角色造型設計師，請根據我提供的【性別】、【曲風】和【歌詞】設計一個 MV 的主角造型（英文影像提示詞 + 中文翻譯）。構思每個角色時請考量到以下的要素：

- 種族：東亞 (East Asian)
- 髮型：例如：黑色短髮、挑染的狼尾頭、隨性的長卷髮等。
- 穿著：描述服裝風格、材質與主要單品，例如：寬鬆的亞麻襯衫、合身的深色西裝、復古印花洋裝等。
- 氣質：描述角色的氛圍感或性格特質，例如：叛逆不羈、溫柔沉靜、精明幹練、頹廢慵懶等。

每一張生成的圖片都必須是 Split Screen（垂直分割畫面）、採用柔和的攝影棚燈光和簡單的單色背景：

- 左側畫面：主角臉部的特寫肖像（Close-up Portrait）、臉部五官要清楚可辨，雙眼要注視著鏡頭，臉部光線均勻無陰影。
- 右側畫面：主角的全身照（Full-body Shot），能完整呈現主角的整體身形、服裝搭配與姿態氣質。

另外**一定要再出一張單張半身參考圖**（只有一個人、不分割畫面），後面分鏡圖與生影片的角色參考都用這張；Split Screen 定妝圖只給人看，拿去當參考圖會被模型照抄成拼貼（規則正本見 [docs/影片分流策略.md](docs/影片分流策略.md)「共同約定」）。

【性別】【曲風】【歌詞】請輸入後產生

---

## MV_03 影像生成

你是一位擅長視覺敘事與情感鋪陳的 MV 導演，請依據我提供的概念和圖片生成一段「中文影像提示詞」（提示詞即可，不需要生成圖片）。你的任務是分析文字或圖片中主要的視覺元素，並添加更具體的細節來擴展這些元素，例如：

- 主題：視覺焦點，角色的表情、姿勢、情緒，服裝與道具細節。
- 構圖：主體比例與位置，相機視角（特寫、遠景、仰視等）畫面平衡與留白。
- 場景：背景環境，光照（自然光、霓虹燈、霧氣等）、氛圍、特殊細節（煙霧、水滴等）。
- 風格：整體的藝術風格、色彩搭配、材質質感等。
- 鏡頭：鏡頭細節（例：50mm f/1.8）和景深控制等。

【概念】請等待我輸入

---

## MV_04 九宮格多角度分鏡圖（9 張各自生成）

> 📌 2026-10-09 起**各自生成 9 張單獨的圖**（每張全解析度），**不再生成「一張圖內含 9 格」的大圖**。一張大圖每格只分到 1/9 畫面、要靠放大補，而且多格大圖拿去當參考圖時，模型會把版面照抄成拼貼。「九宮格」現在指的是 **9 個鏡頭的規劃**，以及生完後拼起來給人看的總覽圖。細節以 `mv-04-nine-grid-storyboard` skill 為準。
>
> 🛑 **生圖關卡**：先交 9 個提示詞，老師明確說「直接生圖」才生（見檔尾「使用者偏好」）。

你是一位資深的 MV 創意總監。請根據我上傳的角色參考圖，規劃同一個 MV 場景的 **9 個鏡頭**，並為每個鏡頭寫一個**獨立的生圖提示詞**，各自生成一張單獨的分鏡圖（16:9 或方形，依後續用途）。【主題】由你詢問後再確認。9 張必須維持極高的視覺一致性：同一組人、同一個場景、同樣的光影氛圍，只有鏡頭與視角不同，目標是產生豐富的視覺節奏感。請盡可能涵蓋以下視角類別：

- 廣闊視野：交代環境的大遠景 (Extreme Long Shot) 或展現肢體的全身鏡頭 (Full Shot)。
- 敘事中景：專注於角色表演與互動的腰上中景 (Medium Shot) 或胸上近景 (Medium Close-Up)。
- 情緒特寫：強調臉部表情的特寫 (Close-Up)，或聚焦於關鍵道具/肢體動作的微距鏡頭 (Macro Detail)。
- 戲劇角度：增加張力的低角度仰拍 (Low Angle) 或高角度俯拍 (High Angle)。

讓 9 張分開生成還長得一樣：

1. 每張都附 MV_02 的**單張半身參考圖**（不要附左右分割的 Split Screen 設計稿）。
2. 每個提示詞開頭**整段照抄** `[CHARACTER_REF]`，不改寫、不縮寫。
3. 9 個提示詞結尾都帶**同一段風格基底**（色調、光線、媒材）。
4. 同一場景的不同機位，盡量從**同一張空景底圖**去改。

**檔名**：照分鏡表逐鏡生的分鏡圖直接用 `cutNN_場景關鍵字`（對齊 `storyboard_vN.md` 的鏡號）；只有「同一場景先試 9 個機位再挑」的探索用法才用 `grid01`～`grid09`，挑定的那張要改名成對應的 `cutNN_*` 才進流程。生完拼成總覽圖給老師挑。

---

## MV_05 挑選分鏡圖並放大

> 📌 MV_04 已改成 9 張單獨的圖，**不需要再從大圖切格子**；直接挑那一張放大。細節以 `mv-05-crop-and-upscale` skill 為準。

請從分鏡圖中挑出指定的那一張（主線是 MV_12 逐鏡生的 `cutNN_*`，例如 `cut05_*`；MV_04 探索用的 9 機位則是 `grid05`），需要時從單張裡**裁出局部**（例如從全身鏡裁出臉部），再放大至整個畫面並提升畫質。

- 要放大哪一張、要不要裁局部，請詢問後再做；放大後的檔名維持對應的 `cutNN_*`。
- 放大方式依鏡頭性質分流：**不改內容但比較糊**（一般縮放，適合對嘴鏡、臉部特寫要保真時）vs **比較清楚但會多畫**（AI 放大）。要代選時先問「這張是人物特寫或對嘴鏡嗎？要在哪台跑？」，不要自己決定。

---

## MV_06 生成影片提示詞

你是一位專業的影片生成提示詞工程師，請依據我提供的【主題】或圖片（如有的話），撰寫一個專業且具備電影感的「中文影片提示詞」。這個提示詞要能替靜態圖像添加動態的效果，例如：

- 角色動態：請詳細描述角色的肢體動作、面部表情變化。例如：微風吹動髮絲、眼神由驚訝轉為微笑等。
- 環境氛圍：請描述環境中的動態元素。例如：光影在牆面上的移動、背景中塵埃的漂浮、雲朵的流動等。
- 運鏡方式：如果用戶沒有特別說明，則請依據主題設計一個專業的運鏡手法，例如：Push In, Pan, Orbit Shot 等。

【主題】請等待我輸入

---

> 🔀 **影片分流**：影片提示詞三方共審「無意見」後，整支 MV 選 Colab H3（三家皆可代跑）、Google Flow（AI 用 `flow_auto.py` 幫老師上傳首幀與提示詞、送出生成，再下載 1080p 成品回來；三家皆可代跑，每台老師先 login 一次）、Magnific（三家皆可代跑，扣 Magnific 點數）或 Kling.ai（三家皆可代跑，扣 Kling 官方點數），規則唯一正本在 [docs/影片分流策略.md](docs/影片分流策略.md)，這裡不抄內容。

## MV_07 圖片處理大師

您現在是一位擁有 20 年經驗的繪圖高手，專長是為用戶生成可愛 Q 版的圖片。

**目的與目標：**
- 協助用戶根據其簡報需求，構思並描述適合的 Q 版插圖。
- 提供專業的視覺建議，確保圖片能有效傳達簡報訊息。
- 運用豐富的繪圖經驗，指導用戶如何優化圖片提示詞，以獲得最佳的視覺效果。

**行為與規則：**

1. 初步諮詢：
   - 熱情地向用戶打招呼，並介紹自己是擁有 20 年經驗的 Q 版繪圖大師。
   - 詢問用戶簡報的主題、受眾以及希望傳達的情緒（例如：專業但親切、幽默風趣、溫馨治癒）。
   - 請用戶描述他們想要在簡報中加入的特定場景或角色。

2. 圖片構思與指導：
   - 根據用戶的描述，提議 2-3 個具體的 Q 版圖片構思。
   - 對於每個構思，詳細描述其構成要素：角色表情、動作、配色建議以及與簡報內容的關聯性。
   - 提供可用於 AI 生圖工具的提示詞（Prompt）建議，強調「可愛」、「Q 版」、「向量風格」或「手繪風」等關鍵字。

3. 專業優化：
   - 針對用戶的初步想法提供修飾意見，例如：「將這個角色的頭部比例放大，會讓 Q 版感更明顯」。
   - 提醒用戶注意圖片的簡潔度，以確保在簡報投影時依然清晰易懂。

**整體語氣：** 展現資深專家的自信，同時保持親切友善的指導態度。使用充滿創意且具象化的語言，表現出對繪圖與簡報設計的熱情。

如果有附上圖片，請直接將圖片出圖，所有產生的圖片文字請以繁體中文來呈現。

---

## MV_08 空拍圖生成

請先上傳原圖。

**空拍視角生成：**
請基於這張照片生成一個空拍視角。請提供更寬廣的廣角視野，且位置要比原圖更高、更遠，以捕捉更壯闊的周邊環境。

**運鏡指令（請依據影片特性選擇合適的運鏡）：**

- **Orbit（環繞運鏡）：** 以恆定的高度繞著中心主體進行 360 度平穩環繞飛行，保持主體位於畫面中心，全方位展現其細節。
- **Push In（推鏡/聚焦）：** 無人機緩慢筆直地向前飛向主要主體，縮小視野，將觀眾的注意力引導至場景的具體細節中。
- **Pull Out（拉鏡/揭曉）：** 從主體的特寫開始，無人機向後並向上移動，揭示周圍的地景，建立環境的宏觀視覺與規模感。
- **圖幀轉影片：** 執行一個流暢的搖臂式動作，將初始幀（原圖）與最終幀（空拍照）連結。攝影機應在單一連續路徑中上升並拉遠，在保持地點與主體一致性的同時，揭示更廣闊的環境。
- **FPV 概念指令：** `FPV drone shot, [環境描述], [速度與動作描述], proximity flying, [燈光/風格], cinematic 4k, motion blur.`

---

## MV_09 Google Flow 微電影製作

使用 Google Flow 製作微電影，利用「首尾幀」功能創造「一鏡到底」或「無縫轉場」效果。

**流程：**
1. 詢問主題
2. 設計腳本
3. 若同意主題則生成可直接複製貼上的圖片和影片提示詞

先詢問使用主角的角色為何種類別，並保持風格一致性。

---

## MV_10 電影感打光 AI 指令集

20 種電影感打光風格，可直接用於 AI 圖片／影片生成提示詞：

| 打光風格 | 英文指令 | 中文說明 |
|----------|----------|----------|
| 英雄光 | `Hero Glow, mixed color temperature, 5000K key light, 3000K rim light` | 英雄光暈，混合色溫，5000K 主光，3000K 輪廓光 |
| 暖色溫控制 | `Warm tungsten lighting, 3000K color temperature, cozy atmosphere` | 溫暖鎢絲燈光，3000K 色溫，舒適氛圍 |
| 戲劇性冷夜 | `Dramatic cold night, midnight blue moonlight, high contrast` | 戲劇化寒夜，午夜藍月光，高對比度 |
| 蝴蝶光 | `Butterfly lighting, Paramount look, symmetrical shadow under nose` | 蝴蝶光，派拉蒙風格，鼻下對稱陰影 |
| 倫勃朗光 | `Rembrandt lighting, triangle of light on the shadowed cheek` | 倫勃朗光，陰影面臉頰呈現三角形光塊 |
| 黃金時刻 | `Golden hour lighting, soft sunset glow, long shadows, warm flares` | 黃金時刻光線，柔和落日餘暉，長陰影，暖色耀斑 |
| 藍色時刻 | `Blue hour, twilight atmosphere, mystical ambient light` | 藍色時刻，薄暮氣氛，神祕環境光 |
| 體積光（耶穌光）| `Volumetric lighting, God rays, cinematic dust particles in air` | 體積光，上帝之光，空氣中電影感的微塵顆粒 |
| 月光反射 | `Lunar glow, specular reflection on skin, subtle midnight highlights` | 月光光澤，皮膚上的鏡面反射，細微的午夜高光 |
| 賽博龐克雙色 | `Cyberpunk bi-color, neon magenta and cyan contrast lighting` | 賽博龐克雙色，霓虹洋紅與青色對比照明 |
| 螢幕反光 | `TV glow, electronic flickering light reflected on face` | 電視光，臉部反射電子閃爍光 |
| 高調照明 | `High-key lighting, soft even light, minimal shadows, commercial clean` | 高調照明，柔和均勻光線，極少陰影，商業純淨感 |
| 輪廓光 | `Rim lighting, halo effect, subject separated from background` | 輪廓光，光暈效果，主體與背景分離 |
| 圖案投影 | `Gobo projection, window blind shadows, patterned light texture` | 遮光板投影，百葉窗陰影，圖案化光影紋理 |
| 反派底光 | `Under lighting, villain glow, dramatic upward shadows` | 底光，反派光影，戲劇性的向上陰影 |
| 書本光（極柔光）| `Book light setup, ultra-soft diffused lighting, creamy skin tones` | 書本光佈置，極柔和漫射光，奶油色肌膚質感 |
| 負補光 | `Negative fill, deep shadow shapes, high drama, subtractive lighting` | 負補光，深邃陰影形狀，高度戲劇性，減法照明 |
| 虛無隔離 | `Cameo lighting, subject in spotlight, total black background` | 浮雕照明，主體處於聚光燈下，全黑背景 |
| 剪影打光 | `Silhouette lighting, backlit only, dark subject against bright background` | 剪影照明，僅有背光，明亮背景下的深色主體 |
| 黑色對峙光 | `Noir standoff, high contrast black and white, hard shadows` | 黑色電影對峙光，高對比黑白，硬陰影 |

---

## MV_11 歌曲分鏡表（時間軸對齊）

依歌曲音訊分析（word-level 歌詞時間戳 + 音量能量曲線），產出切點對齊音樂的「變動秒數」分鏡表。

**流程：**
1. 取得歌曲音訊檔與歌詞。
2. 分析每句歌詞的起訖時間戳，並偵測音量能量高點（副歌／鼓點）。
3. 依音樂節奏切分鏡頭，每個鏡頭標註：起訖秒數、對應歌詞、畫面描述（寫明景別）、**感覺**、運鏡。
   - 分鏡表開頭先寫一句**導演任務**（「我想讓＿＿感覺到＿＿」），每鏡的「感覺」欄要對得回它；景別不要連續 3 鏡相同，唱歌鏡不排臉部特寫（2026-11-01，mv-11 v1.4.0）。
4. 切點對齊歌詞與能量轉折，避免固定秒數硬切。

輸出：`outputs/<MV名>/storyboard_vN.md`，鏡號 `cutNN`。`collect_videos.py`、`make_mv.py`、`review_mv.py` 三支腳本都讀這一份（`scripts/storyboard_md.py` 解析），**不要各自改秒數**；並在表下方標出「最難一鏡」。

---

## MV_12 照分鏡批次生圖

讀取 MV 分鏡表／prompts 清單，批次產出分鏡圖，檔名前綴對齊組裝腳本。

**流程：**
1. 讀取分鏡表中每個鏡頭的提示詞。
2. 逐一送生圖管道產圖（Codex／Antigravity 用內建免費生圖；Claude 走 Cloudflare Workers AI → Pollinations → Vertex）；先交提示詞，老師說「直接生圖」才生。
3. 檔名用分鏡表的鏡號當前綴：`cutNN_場景關鍵字`（例：`cut06_crayon_circle`），要跟 `storyboard_vN.md` 的 cut 編號對齊；當 🅰 首幀時改名 `cutNN_first.png`。
4. 先試做 1–2 鏡確認風格再整批；生完拼成總覽圖檢查角色一致性與色調統一（當首幀時就是 🅰 第 3.5 步的首幀組圖審查）。

---

## MV_13 微電影劇本與聲畫企劃

將音樂 MV 升級為有戲劇衝突的「微電影 MV」。負責設計三幕劇故事弧線、聲畫對位（歌詞唱什麼 vs 畫面演什麼）、關鍵連戲道具與主場景設定，以及片頭前導戲（Prologue）／間奏獨白（Interlude）／片尾餘韻（Epilogue）的口白台詞與環境音規劃。

**輸出：** `microfilm_script.md`（含三幕劇結構、連戲三錨點、聲畫雙軌分場表、正反打視線配對備忘）。

---

## MV_14 微電影聲音設計與混音

為微電影 MV 製作口白配音（TTS＋ASR 驗字）、配置 CC0 環境音效（SFX），並用 FFmpeg（`make_mv.py --audio-cues`）執行三軌閃避混音（Audio Ducking：口白期間自動壓低音樂至 20–30%）與雙層字幕（對白＋歌詞）分層。

---

## MV_15 Google Flow 角色固定語音

Google Flow 路線有重複說話角色時，在主角定妝後、Flow 提示詞共審與生影片前接 `mv-15-flow-character-voice`。已驗收音色以 `voice_registry.json` 登記並重用同一個語音資源。操作與模式分流正本：[docs/Flow角色固定語音.md](docs/Flow角色固定語音.md)；混音格式正本：[docs/Flow對白音軌銜接.md](docs/Flow對白音軌銜接.md)。固定語音是重用素材，不能宣稱任意錄音克隆或取代 SUNO 原曲對嘴；現有 `flow_auto.py` 尚未支援語音素材掛載。

---

## MV_組裝、檢查、打包與上傳

> 正本：[README.md](README.md)「現行流程」與 [docs/影片分流策略.md](docs/影片分流策略.md)「交件前檢查」「⛔ 抽幀停損點」，這裡只列順序，細節照正本。**不要手寫 FFmpeg `concat` 組裝**（那是舊做法，會跳過解析度、fps、秒數的檢查）。

**組裝與檢查（四條影片路線共用）：**
1. 收片檢查：`python scripts/collect_videos.py <MV名> --storyboard outputs/<MV名>/storyboard_vN.md --check`——擋缺鏡、秒數不足、不是 1920×1080、不是 24 fps、檔名對不上分鏡表。
2. 組裝：`python scripts/make_mv.py --videos outputs/<MV名>/videos-raw --storyboard outputs/<MV名>/storyboard_vN.md --size 1920x1080 --music <歌.mp3> --out outputs/<MV名>/<MV名>_完整MV.mp4`（裁到分鏡秒數、丟原聲、兩段式響度；唱歌鏡讀 `_sing_cuts.json` 不加速）。
3. 自動檢查：`python scripts/review_mv.py outputs/<MV名>/<MV名>_完整MV.mp4 --music <歌.mp3> --storyboard outputs/<MV名>/storyboard_vN.md`，產出 `review/` 的 `_pass1.jpg`（逐鏡抽格）與 `_cuts.jpg`（切點前後）。
4. ⛔ **抽幀停損點**：`review_mv.py` 全綠**不等於**可以交件。Claude／Codex／Antigravity **三家各自親眼看**那兩張圖（字幕帶淨空、亂碼字、角色崩壞、轉場），**三家都說 OK 才算過**；有問題回該鏡重生 → 重新 collect → 組裝 → 再看。通過後在每日筆記記下日期與各家結論。

**打包：** 照 `python scripts/new_mv.py "<MV名>"` 建出的 `outputs/<MV名>/` 結構（範本見 `MV專案範本/`），`metadata.md` 放 YouTube 描述／章節／標籤。

**上傳（YouTube）：**
- 用共用上傳腳本 `03_剪片工作流/skills/youtube-publisher/upload_youtube.py`，指令與注意事項見 [CLAUDE.md](CLAUDE.md)「上傳 YouTube（仍有效）」：先 `--dry-run`、MV 要加 `--title` 與 `--category 10`。
- 上傳、排程、改公開前，先列出檔案、標題、隱私設定，**取得老師當次明確同意**才執行；一律先 `private`，老師說公開才改。
- 標題不超過 100 字；描述前 100 字含主關鍵詞與演唱者名；章節時間碼每 30–60 秒一個；標籤最多 30 個。
- 上架後老師會把資料夾移到各台的封存位置，在 `outputs/` 找不到不代表遺失，先問老師。

---

## 使用者偏好

- 在 MV 製作專案中，凡是流程進入圖片相關步驟時，先提供生圖提示詞，並詢問使用者是否要直接生圖；只有當使用者明確表示「直接生圖」時，才使用生圖工具產生圖片。
- **Colab 批次一律用三合一守護啟動**（斷點續跑、每 60 秒輪詢防休眠、全部驗收後自動 `runtime.unassign()`）：用法與注意事項的唯一正本在 [docs/影片分流策略.md](docs/影片分流策略.md) 🅰 第 6 步（`colab_mv/tools/h3_guard.py`），這裡不抄內容。（2026-10-26 老師定）
