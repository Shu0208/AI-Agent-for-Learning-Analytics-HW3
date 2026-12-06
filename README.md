# 用同一套規準批改中英文程式作業

**[閱讀實驗報告](作業三實驗報告.md) · [查看教師待確認清單](experiment/teacher_queue.md)**

作業二批改同一份「成績統計」解法，英文給了 85 分，繁中卻只有 73 分。作業三讓模型先寫出每個分項的給分理由，再根據程式與測試結果複查。遇到疑點時，Agent 盡量保留已完成的評分，並標出老師需要確認的部分。

例如，學生把「60 分以上及格」寫成「超過 60 分才及格」。模型指出這個錯誤，卻給邊界處理 10 分滿分。新版把失敗的測試 T03 和邊界分數一起列出，讓老師能直接看到矛盾。[查看這筆紀錄](experiment/raw/hw3_01_scores_S04_en.json)

## 實測摘要

我選了 10 組學生解法，每組用繁中和英文各批改一次。上一輪有 14 筆要整份交回老師，這次 **20 筆都保留了總分**。其中 7 筆直接給出建議總分，另外 13 筆是暫定分數，每筆列出一至兩項需要確認的問題。

這次可以更清楚地看見給分疑點，但中英文分差仍然存在。把暫定分數也算進來後，作業二與新版共有 4 組解法能直接比較，平均分項差距從 5 分增加到 7 分。報告列出每組分差，並說明哪些提醒可能只反映格式問題。

## 想看哪一部分？

| 想了解的內容 | 從這裡開始 |
|---|---|
| 原版和改良版差在哪裡？結果怎麼解讀？ | [實驗報告](作業三實驗報告.md) |
| 哪 10 組解法參加實驗？分差怎麼算？ | [實驗設計](experiment/protocol.md) |
| 三道題目在考什麼？ | [雙語測試資料說明](grading_lab/README.md) |
| 如何核對每次批改的狀態、分數與理由？ | [40 份批改紀錄](experiment/raw/) · [分項評讀表](experiment/reviewed_items.csv) |
| 作業二如何批改？ | [原版使用說明](baseline/HW2-README.md) · [作業二驗收紀錄](evidence/README.md) |

## 核對已保存的實驗結果

以下指令都從專案根目錄（有 `grade.py` 的資料夾）執行。只需要 Python 3.10 以上，就能核對已經跑好的結果。

```sh
python3 experiment/verify.py
python3 experiment/analyze.py
```

第一行核對 40 份批改紀錄與 400 個正式測試結果。第二行從這些紀錄重算報告中的統計，寫入 [summary.json](experiment/summary.json)。

## 實際批改一份作業

先安裝 Python 3.10 以上、Podman 和 Ollama，並啟動 Ollama。macOS 使用者可以用 `podman machine list` 查看虛擬機；第一次使用且清單為空時，先執行 `podman machine init`，再執行 `podman machine start`。若已經建立虛擬機，只需在停止時啟動它。

第一次執行時下載模型和 Python 映像，並建置兩版批改程式：

```sh
ollama pull llama3.2:3b
podman pull docker.io/library/python:3.12-slim
podman build --pull=never -t localhost/grading-agent:hw2 baseline
podman build --pull=never -t localhost/grading-agent:hw3-flagged .
```

下面這行用改良版批改繁中「成績統計」的 S03 解法。要跑原版，在指令尾端加上 `--version hw2`。

```sh
python3 grade.py --task 01_scores --sample S03 --lang zh-Hant
```

這份程式在空輸入時會除以零，預期通過 9 個正式測試，功能分為 54/60。終端機最後一行會顯示這次的 JSON 紀錄路徑。打開檔案，查看 `result.status` 就知道批改結果：

| 狀態 | 如何解讀 |
|---|---|
| `proposed` | Agent 已提出建議總分，可連同理由交給教師確認。 |
| `tentative` | 四項均有分數，但有項目需要確認。終端會顯示暫定總分、待確認項目與證據。 |
| `partial` | 至少一項有分數、至少一項仍待評。保留已評分項與功能分，不加總。 |
| `needs_review` | 證據或模型回覆不足以完成評分，需由教師複核。已取得的功能分會保留。 |
| `pending` | 批改因服務或工具問題而中斷。查看錯誤原因，修復後用相同指令重跑。 |

要看模型為什麼改分，可在改良版紀錄的 `trace` 中比較初稿（`grading_draft`）與複查稿（`evidence_review`）。`flags` 只列需核對的項目；`review_decision` 記下模型決定保留、修正或標記的原因。引用中的 `L7` 代表第 7 行程式，`T03` 代表第 3 個正式測試，`D01` 代表第 1 個補測。若連不到模型，先用 `ollama list` 確認服務正在運作且已下載模型。容器預設透過 `host.containers.internal:11434` 連線，其他位址可用 `--ollama-url` 指定。

## 重新跑完整實驗

在專案副本中操作，先將副本裡的 `experiment/raw/` 與 `experiment/ollama_ratings.json` 改名備份。批次程式會跳過已有完整紀錄的解法，這個步驟讓它重新執行全部 40 筆。

```sh
python3 experiment/run.py hw2
python3 experiment/run.py hw3
python3 experiment/verify.py
python3 experiment/analyze.py
python3 experiment/review_reasons.py
python3 experiment/analyze.py
```

兩次分析的用途不同。第一次整理新分數，產生教師清單和給模型評讀的分項清單。中間一步請本機 Ollama 核對每項理由。最後一次才把判讀結果合併到統計與分項評讀表。另可用 `python3 -m unittest -v test_flags test_tools` 檢查 Podman 測試工具，包括逾時和補測的處理。
