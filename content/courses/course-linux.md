---
title: 03 Linux 系統管理
date: 2026-12-31
tags:
  - Linux
---

> [!summary] 一句話總結
> 用指令管理一台 Linux 主機，包括檔案、帳號、權限、磁碟、服務和排程。

## 讀過的內容

- **入門**：Linux 歷史、常見發行版、自由軟體授權，以及用虛擬機準備環境
- **基本操作**：目錄架構、檔案檢視與搜尋、管線與轉向、Vim 編輯器
- **網路設定與軟體安裝**：IP、路由、DNS 設定，以及 APT、YUM／DNF、原始碼編譯
- **權限**：基本權限、特殊權限（SUID、SGID、SBIT）、ACL，並認識 SELinux
- **帳號**：使用者與群組管理、`su` 與 `sudo`、登入紀錄查詢、PAM
- **磁碟**：分割、格式化、掛載，以及用 LVM 調整容量
- **開機與服務**：GRUB、核心模組、systemd
- **維運**：日誌、程序管理、cron 排程、rsync 同步、SSH、時間同步、NFS 分享

## 常用指令

| 想做什麼 | 指令 |
| --- | --- |
| 看服務狀態 | `systemctl status ssh` |
| 看服務日誌 | `journalctl -u ssh` |
| 看磁碟剩餘空間 | `df -h` |
| 看哪些連接埠正在監聽 | `ss -tuln` |
| 修改檔案權限 | `chmod 640 file` |
| 編輯自己的排程 | `crontab -e` |

不同發行版的服務名稱可能不同，例如 SSH 在 Ubuntu 是 `ssh`，在 CentOS 是 `sshd`。

## 重點整理

- 權限數字中，讀取是 4、寫入是 2、執行是 1。`640` 代表擁有者可讀寫、群組可讀、其他人不能存取。
- 服務出問題時，先看**服務狀態、日誌、連接埠、磁碟空間**。

## 繼續閱讀

- 上一篇：[[courses/course-packet|封包分析]]
- 下一篇：[[courses/course-shell|Shell Script]]
