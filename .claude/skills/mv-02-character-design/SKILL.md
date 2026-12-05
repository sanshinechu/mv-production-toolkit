---
name: 主角造型設計
description: 根據曲風和歌詞設計 MV 主角形象，提供英文影像提示詞和中文翻譯
triggers: 角色、造型、人物設計、主角、角色設計
version: 1.2.2
author: 羅東國小資訊組長
---

> 🛑 **生圖關卡（硬性）**：本 skill 先交出提示詞，並問使用者「要直接生圖嗎？」。**只有使用者明確說「直接生圖」，才呼叫任何生圖工具**；沒說就停在提示詞，不要自己生。（使用者偏好，見 `AGENTS.md`（01_MV製作 專案內）「使用者偏好」）

> 🔁 **產出前先共審**：角色造型提示詞定稿前，先用 `15_ai共筆工作流/cowrite.py --flow mv` 三方共審到「沒有意見」，再交給使用者看過才送去生圖（2026-10-18 老師定的全流程規則，唯一正本在 `docs/影片分流策略.md`「全流程規則」，01_MV製作 專案內，這裡不抄內容）。

## 👤 功能說明

作為經驗豐富的影視創意總監與角色造型設計師，我將根據你的曲風和歌詞內容，設計一個獨特的 MV 主角造型。生成的圖片採用專業的 Split Screen（垂直分割畫面）格式，展現角色的臉部特寫和全身造型。

---

## 🎨 設計要素

在設計主角時，我會考量以下五大面向：

### 1. 種族背景
- **預設**：東亞 (East Asian)
- 確保角色形象自然、和諧

### 2. 髮型設計
根據曲風和性格特質選擇：
- 黑色短髮、俐落感
- 挑染的狼尾頭、叛逆感
- 隨性的長卷髮、溫柔感
- 蓬鬆燙髮、個性感
- 直長髮、氣質感

### 3. 穿著風格
描述服裝的：
- **風格**：寬鬆、合身、復古、摩登、街頭、淑女等
- **材質**：亞麻、棉布、皮革、絲綢、牛仔等
- **主要單品**：襯衫、西裝、洋裝、T 恤、夾克、裙子等

### 4. 色彩搭配
- 考慮曲風和情緒基調
- 選擇和諧的色彩組合
- 從冷色調到暖色調的各種選擇

### 5. 氣質與表情
描述角色的整體氛圍和性格特質：
- 叛逆不羈、溫柔沉靜、精明幹練、頹廢慵懶
- 開朗活力、神祕內斂、冷酷優雅、溫暖親切

---

## 📸 圖片格式規格

所有生成的圖片都遵循以下規格：

### 整體設定
- **格式**：Split Screen（垂直分割畫面）
- **背景**：簡單的單色背景
- **燈光**：柔和的攝影棚燈光

### 左側（臉部特寫）
- **類型**：Close-up Portrait（臉部特寫肖像）
- **範圍**：從頸部到頭頂
- **焦點**：
  - 臉部五官清楚可辨
  - 雙眼注視著鏡頭
  - 臉部光線均勻無陰影

### 右側（全身照）
- **類型**：Full-body Shot（全身照）
- **範圍**：展示整個身體
- **焦點**：
  - 完整呈現整體身形
  - 清楚展現服裝搭配
  - 體現姿態和氣質

---

## 🚀 使用方法

### 第一步：提供必要資訊

請告訴我以下內容：

1. **性別**
   - 男性、女性、或中性風格

2. **曲風**（來自 MV_01）
   - 例：Pop、R&B、Indie Folk、EDM、Ballad、K-pop 等

3. **歌詞內容或主題**
   - 提供 MV_01 的完整歌詞，或簡要主題說明
   - 幫助我理解故事背景和角色背景

4. **性格和氛圍**（可選但建議）
   - 期望的氣質特徵
   - 期望的情感基調

### 第二步：我會設計主角造型

我會為你產生：
1. ✅ **詳細的英文影像提示詞**
   - 完整的 Split Screen 設計描述
   - 適合用於 AI 生圖工具（如 DALL-E、Midjourney、Stable Diffusion）

2. ✅ **中文翻譯和設計說明**
   - 更易理解的中文版本
   - 設計思路和靈感說明

### 第三步：調整和改進

如果對設計不滿意，可以：
- 要求改變髮型、服裝或配色
- 調整整體氣質或風格
- 提供更具體的參考或靈感

---

## 📚 範例

### 範例 1：溫暖民謡女主角

**輸入**：
```
性別：女性
曲風：Indie Folk
主題：關於故鄉和回憶的温暖歌詞
氣質：溫柔沉靜、療癒感
```

**輸出英文提示詞**：
```
Split screen portrait of an East Asian woman. Left side: close-up portrait, 
soft studio lighting, even facial illumination, direct eye contact, serene expression. 
Right side: full-body shot showing relaxed posture. Character design: shoulder-length 
wavy chestnut hair with natural highlights, warm caramel tones; wearing an oversized 
cream linen shirt layered with a sage green knit vest; soft earth-tone color palette; 
gentle and nostalgic atmosphere, vintage-inspired aesthetic. Soft studio background, 
warm and inviting mood.
```

**中文設計說明**：
- 髮型：齊肩波浪卷，棕色系溫暖色調
- 穿著：寬鬆亞麻襯衫+針織背心，土色系溫和配色
- 氣質：溫柔寧靜，充滿懷舊和療癒感

---

### 範例 2：帥氣搖滾男主角

**輸入**：
```
性別：男性
曲風：Indie Rock
主題：關於勇氣和自我突破
氣質：叛逆不羈、個性張揚
```

**輸出英文提示詞**：
```
Split screen portrait of an East Asian man. Left side: close-up portrait, 
dramatic studio lighting, sharp features, intense eye contact, confident expression. 
Right side: full-body shot in dynamic standing pose. Character design: tousled black 
hair with subtle undercut, edgy style; wearing black leather jacket over band t-shirt, 
fitted dark jeans with chains, alternative street style; cool-toned color palette with 
metallic accents; rebellious yet magnetic energy. Professional studio background with 
moody lighting.
```

---

## 💡 最佳實踐

✅ **與歌詞風格保持一致**
- 曲風和歌詞內容應該在角色設計上有所體現
- 溫柔的歌應該有柔和的形象，激昂的歌應該有有力的形象

✅ **考慮 MV 故事線**
- 角色的服裝和髮型應該能支撐整個 MV 的敘事
- 考慮環境和其他視覺元素的搭配

✅ **細節描述很重要**
- 越詳細的設計說明，AI 生圖工具越能準確生成
- 考慮色彩、材質、配飾等細節

✅ **多次迭代**
- 第一版可能需要調整
- 收集意見後進行微調直到滿意

---

## 🎯 常見問題

**Q: 生成的圖片可以用於商業用途嗎？**
A: 取決於你使用的 AI 生圖工具的服務條款。建議確認工具的使用權限。

**Q: 可以生成多個主角嗎？**
A: 可以。如果 MV 需要多個角色，可以分別進行設計。

**Q: 英文提示詞可以直接用於生圖工具嗎？**
A: 是的。你可以直接複製提示詞到生圖工具（如 Midjourney、DALL-E 等）。

**Q: 如果不滿意設計可以怎麼辦？**
A: 可以提出具體的修改意見，我會調整設計方向重新提案。

**Q: 設計會受到 AI 生圖工具的限制嗎？**
A: 是的。不同工具的效果不同。我提供的提示詞會盡量通用，但可能需要微調。

---

## 🔗 角色與微電影連戲錨點（Character / Location / Prop）

每次完成角色設計後，**必須**輸出以下格式的「角色一致性參考詞」，供 MV_03、MV_04、MV_06、MV_08、MV_09 直接貼入使用：

```
【角色一致性參考詞】
[CHARACTER_REF] East Asian [性別], [髮型描述], [服裝描述], [氣質描述], consistent character appearance throughout all shots
```

範例：
```
【角色一致性參考詞】
[CHARACTER_REF] East Asian woman, shoulder-length wavy chestnut hair, wearing cream linen shirt and sage green knit vest, gentle nostalgic atmosphere, consistent character appearance throughout all shots
```

### 🎬 微電影 MV 附加連戲錨點（搭配 MV_13 劇本使用）

若製作的是**微電影 MV**（有跨鏡頭連戲主場景與關鍵信物），請一併輸出以下兩個鎖定詞，後續同一場戲或出現信物的鏡頭都**逐字照抄**：

```
【主場景一致性參考詞】
[LOCATION_REF] [空間類型與時代感], [固定建材與陳設位置], [主光源方向與色溫], consistent environment layout throughout the scene

【關鍵信物參考詞】
[PROP_REF] [物品材質、顏色、尺寸與特殊細節], consistent prop design
```

範例：
```
[LOCATION_REF] Taiwanese high school classroom, vintage wooden desks by the left window, green chalkboard at the front, warm golden sunset streaming from the left window, consistent environment layout throughout the scene
[PROP_REF] a small hand-folded faded blue paper star with tiny pencil handwriting on one corner, consistent prop design
```

> 在後續所有生成步驟中，將 `[CHARACTER_REF]`（以及該場戲對應的 `[LOCATION_REF]`、`[PROP_REF]`）貼入提示詞開頭，確保每張圖片和每支影片的角色、空間與道具完全連戲。

---

## 🧍 生圖參考圖：單張半身照（必做）（2026-10-09 引自山獅霸 AI 短片工作流實測經驗，見 `docs/參考比對_山獅霸工作流.md`（01_MV製作 專案內））

上面的 Split Screen 是**給人看**的設計稿。要拿去給生圖、生影片模型當參考時，**另外產一張單張圖**：

- 單一人物、腰部以上半身、正面、灰色素背景、柔和均勻光、無道具、無文字。
- **不要把 Split Screen、MV_04 拼好的總覽圖、轉面表這類多格圖當參考圖**——模型會把多格版面照抄成拼貼。

參考圖英文提示詞範本：
```
Single portrait of [CHARACTER_REF], waist-up, facing camera, plain neutral grey background,
soft even studio lighting, no props, no text
```

### 鎖定外觀詞要寫多細
`[CHARACTER_REF]` 之後每一鏡都**整段照抄、不改寫、不縮寫**——每重寫一次，角色就漂一次。所以第一次就要寫到：
- 髮型＋髮色＋瀏海、每一件衣服的顏色與材質、鞋子、配件（眼鏡、書包、髮夾）
- **學生角色寫明年紀**：例如 `clearly an 11-year-old child, childish face, never a teenager`（不寫常常畫成高中生）
- 吉祥物、頭套、玩偶這類道具角色：寫明 `a lifeless prop whose sewn face never moves`，不然影片裡會眨眼

---

## 📞 後續步驟

角色設計完成後，建議：

1. **生圖** → 走現行生圖管道：Claude 用 `mv-12`／`draw`，Codex、Antigravity 用內建免費生圖（`media-generation` 已改成舊版參考，只在明講時才用），用上面的提示詞生成角色圖片
2. **MV_03 影像生成** → 為場景創作視覺描述（貼入角色一致性參考詞）
3. **MV_04 九宮格分鏡設計** → 基於角色設計生成分鏡圖（貼入角色一致性參考詞）

---

準備好設計你的 MV 主角了嗎？告訴我性別、曲風和故事吧！👤✨
