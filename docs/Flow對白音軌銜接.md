# Flow 對白音軌銜接

`make_mv.py --audio-cues` 支援 `flow_dialogue`：從 `--videos` 裡實際用於組裝的同一支影片，取指定秒段當作口白混音。沿用分鏡表的累加時間、歌曲閃避、字幕避讓與響度處理。沒有列入清單的影片原聲仍全部丟棄。

## 設定

```json
{
  "prologue_sec": 35,
  "epilogue_sec": 40,
  "music_duck_volume": 0.22,
  "flow_dialogue": [
    {"cut": "cut02", "in": 0.5, "out": 3.5, "text": "知道，前面就到了。", "gain_db": 0}
  ],
  "vo": [],
  "sfx": []
}
```

這是格式示例，`in/out` 必須在影片生成後實聽決定，不能把提示詞要求的秒數當成實際落點。

- `cut` 對應分鏡鏡號與 `videos-raw/cutNN_*.mp4`，同鏡有多支影片會拒絕；不用另填來源檔案，避免畫面重生後還混入舊版聲音。
- `in/out` 是該鏡原片內秒數。成片位置自動算成「該鏡在分鏡的開始時間＋in」，例如前一鏡 6 秒，這段從成片 6.5 秒開始。
- `out` 不可超過該鏡分鏡秒數或原片長度；同一鏡可取多段，但不可重疊。
- 來源沒有音軌、鏡號不存在或影片短於分鏡時，直接停止。
- 對白鏡不自動套用首尾幀加速；明列於 `--fit` 或 `--stretch` 也會拒絕。原片比鏡長長時，原速從頭裁到分鏡秒數，先確認尾幀和台詞都在保留範圍內。
- 這是保留整段原聲，包含該段的環境音；**不會自動分離人聲**。生成時應禁止配樂；若有雜音、錯字或其他人插話，先驗收處理，不能只靠程式判定。
- `vo` 可同時放獨立畫外音，`sfx` 放另配音效。不要再將同段 Flow 台詞重複加入 `vo`。
- `--sub-dialog` 仍使用成片時間軸的 SRT；不會自動轉錄或校正台詞。

## 執行

```powershell
python scripts/make_mv.py --videos "outputs/<MV名>/videos-raw" --storyboard "outputs/<MV名>/storyboard_v1.md" --size 1920x1080 --music "<歌.mp3>" --audio-cues "outputs/<MV名>/audio_cues.json" --sub-dialog "outputs/<MV名>/dialog.srt" --out "outputs/<MV名>/<MV名>_完整MV.mp4"
```

仍須先 `collect_videos.py --check`，組裝後跑 `review_mv.py`，並實聽台詞、看嘴型與完成三家抽幀；自動測試通過只代表程式銜接正確，不代表聲音或畫面已通過驗收。

## 固定聲音雙鏡測試

兩鏡必須掛載相同的角色素材與同一個已儲存的自訂語音資源，不以提示詞重複描述聲音取代素材綁定。先測兩句不同台詞，聽音色、年齡感、口音、咬字與節奏，再決定是否擴充正式對白鏡。測試不修改已定案的正式分鏡或生成規格。

測試紀錄在 `outputs/平交道的合奏/fixed_voice_test/README.md`。模型、點數及功能以當次 Flow 介面為準，不沿用舊值。

2026-12-07 實測：兩鏡共用同一個自訂語音素材、Omni 1.2 Flash 素材模式，老師聽審確認「像同一個人，這個音色可用」。本次使用 Flow UI 完成，`flow_auto.py` 尚未加入角色／語音素材操作，不能直接將固定語音測試當成批次腳本也已升級。
