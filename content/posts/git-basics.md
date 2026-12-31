---
title: Git 與 GitHub 入門
date: 2026-12-14
tags:
  - Git
  - 版本控制
  - GitHub
aliases:
  - posts/git-branches
---

第一次把本機檔案放到 GitHub，我把流程分成三步理解：`git add` 選出這次要記錄的變更，`git commit` 在本機建立一筆版本，`git push` 把本機分支的提交推到 GitHub。

## 1. 確認 Git 已安裝

在 PowerShell 或終端機輸入 `git --version`。看到版本號，就可以在這個終端機使用 Git。

## 2. 設定提交者資訊

第一次使用 Git，先設定提交時要記錄的姓名與電子郵件。把以下示範值換成自己的資訊。

```text
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

這兩個值會寫入之後的提交紀錄。推送到 GitHub 時，另外使用有儲存庫寫入權限的帳號進行驗證。常見方式包括用 Git Credential Manager 完成 HTTPS 驗證，或使用已設定的 SSH 金鑰。若想在公開提交中保留個人信箱隱私，可使用 GitHub 帳號設定提供的 noreply 位址。

## 3. 初始化本機資料夾

在要追蹤的資料夾執行 `git init -b main`。這會建立本機 Git 儲存庫，並把初始分支命名為 `main`。如果 GitHub 上已有你要沿用的提交歷史，可以先用 `git clone` 取得該儲存庫，再把本機檔案放進複製好的資料夾。

## 4. 選出要提交的變更

以下假設資料夾裡已有一個可公開的 `README.md`。

```text
git status
git add -- README.md
git diff --cached
```

`git add` 把當下的檔案內容放入暫存區（staging area）。若暫存後又修改同一個檔案，要再執行一次 `git add` 才會把新修改納入這次提交。用 `git diff --cached` 檢查已暫存的內容。

## 5. 在本機建立提交

```text
git commit -m "新增專案說明"
```

`git commit` 把暫存區準備好的內容記錄成一筆本機提交。引號內的訊息用來交代這次做了什麼。

## 6. 推送到 GitHub

以下示範適用於第一次推送到**空白** GitHub 儲存庫。把 `OWNER` 和 `REPOSITORY` 換成實際的帳號或組織名稱與儲存庫名稱。若已經有名為 `origin` 的遠端，先以 `git remote -v` 查核網址。

```text
git remote add origin https://github.com/OWNER/REPOSITORY.git
git push -u origin main
```

`origin` 是本機設定的遠端別名。`git push -u origin main` 將本機 `main` 分支推到遠端，同時設定上游分支。之後在這個分支通常可以直接用 `git push`。

## 7. 到 GitHub 確認結果

開啟 GitHub 儲存庫，確認目前檢視的分支是 `main`，檢查 `README.md` 和提交訊息是否出現。如果你推送的是部落格，還要到 **Actions** 檢查 Quartz 建置與部署，再開啟 **Settings → Pages** 顯示的網址確認文章。

## 8. 用分支修改文章

文章上線後，先在另一條分支修改，確認沒問題再合併回 `main`：

```text
git switch main
git switch -c article/revise-intro
git add -- README.md
git commit -m "調整文章開頭"
git push -u origin article/revise-intro
```

接著到 GitHub 開一個目標為 `main` 的 Pull Request。預覽和審查完成後再合併，GitHub Actions 就會更新網站。

## 相關筆記

- [[learning-map|學習索引]]收錄網工班的主題與實作筆記。

## 參考資料

- [Git 官方教學 · 初始化、暫存與提交](https://git-scm.com/docs/gittutorial)
- [Pro Git · 記錄變更與檢視暫存差異](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)
- [Git 官方文件 · 建立與切換分支](https://git-scm.com/docs/git-switch)
- [GitHub 官方文件 · 設定遠端儲存庫](https://docs.github.com/en/get-started/git-basics/managing-remote-repositories)
- [GitHub 官方文件 · GitHub 身分驗證](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github)
