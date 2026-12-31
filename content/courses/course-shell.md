---
title: 04 Shell Script
date: 2026-12-31
tags:
  - Linux
  - Shell Script
---

> [!summary] 一句話總結
> 把重複輸入的 Linux 指令寫成腳本，讓系統自動完成。

## 讀過的內容

- **Bash 基礎**：環境設定、變數、別名、工作控制
- **輸入與輸出**：轉向、管線、引號的差異、讀取使用者輸入
- **判斷**：`test`、`if`、`case`，以及用結束代碼判斷成功或失敗
- **迴圈**：`for`、`while`、`until`，搭配 `break` 與 `continue`
- **整理程式**：函式、陣列、參數傳遞、變數繼承、除錯模式
- **實際應用**：檢查主機是否在線、切換網路設定、處理文字、搭配 cron 排程

## 簡單範例

檢查一台主機是否有回應：

```bash
#!/bin/bash
host="${1:-127.0.0.1}"

if ping -c 1 -W 1 "$host" > /dev/null 2>&1; then
  echo "$host 有回應"
else
  echo "$host 沒有回應"
fi
```

## 重點整理

- 結束代碼 `0` 代表成功，其他數字代表失敗。
- 變數加上雙引號，可以避免內容含空白時被拆開。
- `bash -x script.sh` 會顯示每一步實際執行的指令，方便除錯。

相關筆記：[[courses/course-linux|Linux 系統管理]]

## 繼續閱讀

- 上一篇：[[courses/course-linux|Linux 系統管理]]
- 下一篇：[[courses/course-server|Linux 伺服器建置]]
