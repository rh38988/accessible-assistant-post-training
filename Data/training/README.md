# Data/training（Ryan 提供給評估端）

日期：2026-12-02。內容取自 `data-v2` branch（commit 80a4cfb）與 `grounded-sft-500` branch（commit ff3595e），檔案原樣複製，沒有修改。每個檔案的 sha256 在 `SHA256SUMS`。

## 1. 哪個 adapter 用了哪份資料

| Adapter（評估用名稱） | 訓練檔 | 筆數 | sha256 | 狀態 |
|---|---|---|---|---|
| SFT v2（`train-v2-ready-981-3ep-resume-…`，第一輪的 sft_v2、sft_v2_rag、v6） | `train_v2_en_ready.jsonl` | 981 | `000f85584125bf8e…abce5` | 檔案與 19 筆排除紀錄在 Shirley 手上，**本資料夾沒有**。母檔是 v2.1（見下行），不是 v2.2。 |
| （上行的母檔） | `v2/train_v2_en.v2.1.jsonl` | 1,000 | `1cb5d0d9cdf60c5e…` | 已核對 sha256 與 handoff 記錄一致 |
| Grounded SFT（`grounded_ep3_rag`，11/17 dev13 比較） | 推測含 `grounded_sft_500/grounded_sft_500.jsonl` | 500 | `76270874350bf86f…` | **訓練檔組成需 Shirley 確認**（是否另外合併 v2 資料、用哪一版） |

`v2/train_v2_en.v2.2.jsonl` 是最新版（Shirley 抽查的 15 筆修正），**沒有任何 adapter 用過**。重疊檢查請把 v2.1、v2.2、reserve 與 grounded 500 都放進去（v2.1 涵蓋 981 筆）。

## 2. 檔案清單

### `v2/`（1,000 筆英文訓練資料）

| 檔案 | 內容 |
|---|---|
| `train_v2_en.v2.0.jsonl` + manifest | AI review 定版（11/13） |
| `train_v2_en.v2.1.jsonl` + manifest | Ryan 抽查 15 筆後修 7 筆；**981 筆訓練檔的母檔** |
| `train_v2_en.v2.2.jsonl` + manifest | Shirley 抽查 50 筆後修 15 筆（11/16） |
| `train_v2_reserve.jsonl` | 57 筆通過 review 但沒放進訓練的備用資料 |
| `train_v2_index.csv` | 每筆一列：final_status、task、情境、AI 決定、review 輪數、是否改過文字、來源、抽查標記（含沒進最終集的 204 筆候選） |
| `ai_reviews/*.jsonl` | 每批每輪 AI reviewer 的原始紀錄（keep / revise / reject、理由、證據） |
| `spot_check_v2.csv` | 50 筆人工抽查：Ryan 15 筆（8 keep、7 fix）、Shirley 50 筆（35 keep、15 fix） |
| `human_fixes/` | 修改前後文字與 hash（v2.1、v2.2），`changes_v2.2.md` 是可讀版 |
| `RULE_SCAN_SUMMARY_v2.2.md`、`RULE_SCAN_v2.2.csv` | 用抽查發現的 14 條規則掃描其他 950 筆的結果（只列出，沒修改） |
| `SUMMARY_v2.md` | 資料漏斗與分布 |
| `HANDOFF_v2.md` | 版本歷程 |
| `data_rules/` | 資料 rubric、生成規格、reviewer 與 reviser 指示、抽查規則 |

### `grounded_sft_500/`（500 筆 source-grounded 資料）

| 檔案 | 內容 |
|---|---|
| `grounded_sft_500.jsonl` | 500 筆（rag-system-v1 格式） |
| `grounded_sft_500.manifest.json` | 版本、筆數、分布、每筆 hash |
| `grounded_sft_500.ai_reviews.jsonl` | 每筆最終版本的獨立 AI review |
| `grounded_sft_500.provenance.jsonl` | 每筆的官方來源、適用條件與核對紀錄 |
| `grounded_sft_500.human_spot_checks.csv` | Ryan 人工抽查 55 筆（46 keep、9 revise，修正後重新 review） |
| `grounded_sft_500.task_clearance.csv` | Cian-Rong 核准 95 組 task group 可用於訓練 |
| `README.md` | 建構流程與限制 |

### `stats/`

`dataset_stats.json`：由 `dataset_stats.py` 從上述檔案直接計算的數字（報告 Table 1 用）。

## 3. 已知限制

- 981 筆檔案與排除原因不在這裡，需 Shirley 提供。
- 12 筆最終 v2 資料的最後一次 AI review 是 revise，因為它們之前被人工標記為 reviewed 而保留（見 `train_v2_index.csv` 的 note）。報告要如實說明。
- token 長度檢查（1,028 上限）需在有 Qwen tokenizer 的機器上執行。
- 用語：v2 是「AI-screened, with human spot checks」；只有實際看過的才算 human-reviewed（v2：最初人工驗證的 17 筆與抽查的 50 筆；grounded：55 筆）。
