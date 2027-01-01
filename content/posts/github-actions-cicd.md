---
title: 用 GitHub Actions 做 CI/CD
date: 2027-01-01
tags:
  - CI/CD
  - GitHub Actions
  - GitHub
---

這個部落格每次更新，都會由 GitHub 自動檢查文章、產生網頁並上線。這篇用它當例子，整理 CI/CD 的基本觀念。

## CI/CD 是什麼

| 名詞 | 意思 | 在這個部落格 |
| --- | --- | --- |
| **CI**（持續整合） | 修改後自動檢查 | 檢查文章格式和連結，並試著產生一次網站 |
| **CD**（持續部署） | 檢查通過後自動上線 | 把網頁放到 GitHub Pages |

整個流程是：

1. 在分支上修改文章，送出 Pull Request（PR）。
2. GitHub 自動檢查，沒通過就先修正。
3. 確認內容後，合併到 `main`。
4. GitHub 再檢查一次，通過後自動上線。

## GitHub Actions

可以把它想成 GitHub 提供的機器人：看到檔案有更新，就照著寫好的步驟清單做事。

清單是放在 `.github/workflows/` 資料夾裡的 yml 檔，每個檔案叫一個 **workflow（工作流程）**。這個部落格用的是 [pages.yml](https://github.com/fanzherui/study-blog/blob/main/.github/workflows/pages.yml)，以下只節錄重點。

## on：什麼時候執行

```yaml
on:
  pull_request:
    branches: [main]   # 有 PR 要併入 main 時
  push:
    branches: [main]   # main 有更新時，例如合併後
  workflow_dispatch:   # 也可以手動執行
```

## jobs：要做什麼

| job | 做什麼 | 什麼時候跑 |
| --- | --- | --- |
| `test` | 檢查文章 | 每次 |
| `build` | 用 Quartz 產生網頁 | `test` 通過後 |
| `deploy` | 放上 GitHub Pages | `build` 成功後，而且只限 `main` |

PR 階段只會檢查和試做網站，不會上線。

### Job（工作）

```yaml
jobs:
  test:
    runs-on: ubuntu-latest
```

建立一項叫 `test` 的工作，並指定在 Ubuntu 的 **Runner** 上執行。Runner 可以想成 GitHub 暫時提供的一台 Linux 主機。每個 job 都會用一台新的 Runner，所以檔案不會自動留到下一個 job。

### Step（步驟）

```yaml
steps:
  - uses: actions/checkout@v7
  - name: 安裝文章檢查工具
    run: python3 -m pip install -r scripts/requirements.txt
```

| 寫法 | 意思 |
| --- | --- |
| `uses` | 使用別人寫好的 Action |
| `run` | 執行 Shell 指令，就像自己在 Linux 終端機輸入 |
| `name` | 自訂步驟名稱，方便看紀錄 |

例如 `actions/checkout` 會把儲存庫的檔案下載到 Runner。

### Needs（先後順序）

```yaml
build:
  needs: test
```

`build` 要等 `test` 成功才會執行。檢查沒過就不會往下跑，網站會維持原本的版本。

## 怎麼把文字檔變成網站

1. **產生網頁：** 文章是 Markdown 文字檔，Quartz 把它轉成瀏覽器看的 HTML，並加上選單和排版。
2. **上線：** 把產生好的網頁放到 GitHub Pages，也就是 GitHub 提供的網站空間，打開網址就看得到。

## 怎麼看執行結果

到儲存庫的 [Actions 頁面](https://github.com/fanzherui/study-blog/actions)，綠色勾勾代表成功，紅色叉叉代表失敗。點進去可以看到每個步驟的紀錄，找出是哪一步出錯。

自動檢查只能抓到格式和連結的問題，內容寫得對不對，還是要自己看過。

## 相關筆記

- [[posts/git-basics|Git 與 GitHub 入門]]：提交、推送、分支和 Pull Request

## 參考資料

- [GitHub 官方文件 · 認識 GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [GitHub 官方文件 · Workflow 語法](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
