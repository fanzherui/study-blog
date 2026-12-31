# 網工班學習歷程

Obsidian 負責寫作，Markdown 檔案和雙向連結構成 Wiki。Quartz 將通過審查的文章、標籤、反向連結和關聯圖轉成靜態網站，GitHub Pages 負責發布。

## 在 Obsidian 寫作與審查

1. 在 Obsidian 選「開啟資料夾作為知識庫」，指定這個專案的根目錄。在「核心外掛」開啟「範本」，並將範本資料夾設為 `templates`。
2. 在 `drafts/` 新建 Markdown，用 `templates/article.md` 起稿。用 Obsidian 的 `tags` 屬性標記主題，用 `[[文章檔名|顯示文字]]` 連到相關文章。可在「檔案與連結」將預設附件位置設為 `drafts/`，讓貼入的圖片也先留在本機。
3. 在 Codex 說「審查 drafts/我的文章.md」。審查會檢查技術敘述、引用、既有標籤、可連結的文章及附件，並把回饋寫入 `reviews/`。修改後可要求再次審查。
4. 確認可公開後，把文章放入 `content/posts/`，把公開附件放入 `content/assets/`，必要時更新學習索引。可直接請 Codex 協助整理。用 Git 變更確認上傳範圍，草稿及審查內容都已設定為本機檔案。
5. 將變更推到文章分支並開 PR。GitHub Actions 會建置網站並附上 `quartz-preview` HTML 壓縮檔。下載後解壓到名為 `study-blog` 的資料夾，在它的上一層啟動本機靜態伺服器，再開啟 `/study-blog/` 以檢查搜尋、連結和版面。合併至 `main` 才會更新公開網站。

## 第一次設定 GitHub Pages

1. 在 GitHub 建立空白公開 repository，例如 `network-learning-blog`，在 `Settings → Pages → Source` 選擇 `GitHub Actions`。
2. 在已安裝 Git 的 PowerShell 中，於本專案執行下列指令。將 `YOUR-ACCOUNT` 和 repository 名稱換成實際值。

```powershell
git init -b main
git add .
git diff --cached --name-status
git commit -m "Set up the Quartz learning blog"
git remote add origin https://github.com/YOUR-ACCOUNT/network-learning-blog.git
git push -u origin main
```

3. 等待「Quartz 建置與發布」完成。網站網址顯示於 GitHub 的 Pages 設定。網站網址寫在 `.github/workflows/pages.yml` 的 `base-url`，更換帳號或 repository 名稱時要一起修改。

[Quartz 的 GitHub Action 文件](https://quartz.jzhao.xyz/github-action)
