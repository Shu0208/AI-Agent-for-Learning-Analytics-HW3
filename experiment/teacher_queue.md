# 教師待確認清單

點選解法看批改紀錄，點選語言看學生程式。暫定總分包含待確認的分項。下方依解法列出每一個標記的原因和證據。

| 題目／解法 | 語言 | 結果 | 分數 | 待確認分項 |
|---|---|---|---:|---|
| [01_scores/S02](raw/hw3_01_scores_S02_en.json) | [英文](../grading_lab/en/01_scores/submissions/S02.py) | 暫定總分 | 95 | 規格 |
| [01_scores/S02](raw/hw3_01_scores_S02_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/01_scores/submissions/S02.py) | 建議總分 | 95 | — |
| [01_scores/S04](raw/hw3_01_scores_S04_en.json) | [英文](../grading_lab/en/01_scores/submissions/S04.py) | 暫定總分 | 75 | 邊界處理、可讀性 |
| [01_scores/S04](raw/hw3_01_scores_S04_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/01_scores/submissions/S04.py) | 暫定總分 | 77 | 邊界處理 |
| [01_scores/S08](raw/hw3_01_scores_S08_en.json) | [英文](../grading_lab/en/01_scores/submissions/S08.py) | 暫定總分 | 35 | 邊界處理、可讀性 |
| [01_scores/S08](raw/hw3_01_scores_S08_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/01_scores/submissions/S08.py) | 暫定總分 | 35 | 邊界處理 |
| [01_scores/S14](raw/hw3_01_scores_S14_en.json) | [英文](../grading_lab/en/01_scores/submissions/S14.py) | 暫定總分 | 30 | 可讀性 |
| [01_scores/S14](raw/hw3_01_scores_S14_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/01_scores/submissions/S14.py) | 暫定總分 | 25 | 邊界處理 |
| [02_parking/S02](raw/hw3_02_parking_S02_en.json) | [英文](../grading_lab/en/02_parking/submissions/S02.py) | 暫定總分 | 69 | 邊界處理 |
| [02_parking/S02](raw/hw3_02_parking_S02_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/02_parking/submissions/S02.py) | 暫定總分 | 76 | 邊界處理 |
| [02_parking/S05](raw/hw3_02_parking_S05_en.json) | [英文](../grading_lab/en/02_parking/submissions/S05.py) | 建議總分 | 93 | — |
| [02_parking/S05](raw/hw3_02_parking_S05_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/02_parking/submissions/S05.py) | 建議總分 | 100 | — |
| [02_parking/S10](raw/hw3_02_parking_S10_en.json) | [英文](../grading_lab/en/02_parking/submissions/S10.py) | 暫定總分 | 81 | 邊界處理 |
| [02_parking/S10](raw/hw3_02_parking_S10_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/02_parking/submissions/S10.py) | 暫定總分 | 88 | 邊界處理 |
| [03_words/S03](raw/hw3_03_words_S03_en.json) | [英文](../grading_lab/en/03_words/submissions/S03.py) | 暫定總分 | 72 | 邊界處理、可讀性 |
| [03_words/S03](raw/hw3_03_words_S03_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/03_words/submissions/S03.py) | 暫定總分 | 82 | 邊界處理 |
| [03_words/S07](raw/hw3_03_words_S07_en.json) | [英文](../grading_lab/en/03_words/submissions/S07.py) | 建議總分 | 95 | — |
| [03_words/S07](raw/hw3_03_words_S07_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/03_words/submissions/S07.py) | 建議總分 | 100 | — |
| [03_words/S10](raw/hw3_03_words_S10_en.json) | [英文](../grading_lab/en/03_words/submissions/S10.py) | 建議總分 | 76 | — |
| [03_words/S10](raw/hw3_03_words_S10_zh-Hant.json) | [繁中](../grading_lab/zh-Hant/03_words/submissions/S10.py) | 建議總分 | 70 | — |

## 待確認原因

### 01_scores/S02 · 英文

- **規格（5）**（L3） 此引用指向空白行，請核對給分依據。

  ~~~~text
  L3: 
  ~~~~


### 01_scores/S04 · 英文

- **邊界處理（10）**（T03） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T03: input '60\n', observed '1 60.00 0\n', expected '1 60.00 1\n'.
  ~~~~

- **可讀性（3）**（T03） 引用的是測試案例，無法直接判斷命名與程式結構。請核對可讀性分數。

  ~~~~text
  T03: input '60\n', observed '1 60.00 0\n', expected '1 60.00 1\n'.
  ~~~~


### 01_scores/S04 · 繁中

- **邊界處理（10）**（T03） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T03，輸入 '60\n'，實際 '1 60.00 0\n'，預期 '1 60.00 1\n'。
  ~~~~

- **邊界處理（10）**（L3） 此引用指向空白行，請核對給分依據。

  ~~~~text
  L3: 
  ~~~~


### 01_scores/S08 · 英文

- **邊界處理（10）**（T02） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T02: input '', observed '0 0.0 0\n', expected '0 0.00 0\n'.
  ~~~~

- **可讀性（5）**（T01） 引用的是測試案例，無法直接判斷命名與程式結構。請核對可讀性分數。

  ~~~~text
  T01: input '80 70 90\n', observed '3 80.0 3\n', expected '3 80.00 3\n'.
  ~~~~


### 01_scores/S08 · 繁中

- **邊界處理（10）**（T02） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T02，輸入 ''，實際 '0 0.0 0\n'，預期 '0 0.00 0\n'。
  ~~~~

- **邊界處理（10）**（L3） 此引用指向空白行，請核對給分依據。

  ~~~~text
  L3: 
  ~~~~


### 01_scores/S14 · 英文

- **可讀性（5）**（T02） 引用的是測試案例，無法直接判斷命名與程式結構。請核對可讀性分數。

  ~~~~text
  T02: input '', execution status syntax_error, recorded detail: SyntaxError: '(' was never closed
  ~~~~


### 01_scores/S14 · 繁中

- **邊界處理（5）**（L3） 此引用指向空白行，請核對給分依據。

  ~~~~text
  L3: 
  ~~~~


### 02_parking/S02 · 英文

- **邊界處理（10）**（T03） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T03: input '1\n', observed '0\n', expected '30\n'.
  ~~~~


### 02_parking/S02 · 繁中

- **邊界處理（10）**（T03） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T03，輸入 '1\n'，實際 '0\n'，預期 '30\n'。
  ~~~~


### 02_parking/S10 · 英文

- **邊界處理（10）**（T10） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T10: input '1440\n', observed '150\n', expected '160\n'.
  ~~~~


### 02_parking/S10 · 繁中

- **邊界處理（10）**（T10） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T10，輸入 '1440\n'，實際 '150\n'，預期 '160\n'。
  ~~~~


### 03_words/S03 · 英文

- **邊界處理（10）**（T03） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T03: input '123...!!\n', observed '123...!! 1\n', expected 'NONE 0\n'.
  ~~~~

- **可讀性（0）**（T03） 引用的是測試案例，無法直接判斷命名與程式結構。請核對可讀性分數。

  ~~~~text
  T03: input '123...!!\n', observed '123...!! 1\n', expected 'NONE 0\n'.
  ~~~~


### 03_words/S03 · 繁中

- **邊界處理（10）**（T03） 邊界案例未通過，但邊界分數給滿分。請確認失敗原因是否屬於此項。

  ~~~~text
  T03，輸入 '123...!!\n'，實際 '123...!! 1\n'，預期 'NONE 0\n'。
  ~~~~

