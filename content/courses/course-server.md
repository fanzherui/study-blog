---
title: 05 Linux 伺服器建置
date: 2026-12-31
tags:
  - Linux
  - 伺服器
---

> [!summary] 一句話總結
> 用虛擬機組成一個小型公司網路，了解每種伺服器負責什麼、如何互相配合。

## 讀過的內容

| 主題 | 使用的工具 | 用途 |
| --- | --- | --- |
| 防火牆 | pfSense | 隔開內外網，控制哪些流量可以通過 |
| 自動分配 IP | DHCP | 動態分配 IP，也可替指定設備保留固定 IP |
| 網域名稱 | BIND 9 | 設定名稱與 IP 的正解、反解 |
| 網站 | Nginx、PHP | 架設內部網站，並用反向代理對外提供服務 |
| 入侵防禦 | Fail2ban | 從日誌找出異常連線，暫時封鎖來源 |
| 儲存 | XigmaNAS | RAID 1、網路芳鄰與 FTP 檔案分享 |
| 監控 | LibreNMS | 用 SNMP 等方式掌握設備與服務狀態 |
| 管理與備份 | Webmin、Clonezilla | 用網頁管理主機，製作與還原系統映像檔 |

## 重點整理

- **反向代理**放在網站前面，使用者只會接觸代理主機，後方網站不必直接對外。
- **RAID 不是備份**。RAID 1 能應付一顆硬碟故障，但不能救回誤刪的檔案。
- 監控要放在被監控主機之外，否則主機故障時，監控也會一起停止。

相關筆記：[[courses/course-linux|Linux 系統管理]]、[[courses/course-security|資訊安全]]

## 繼續閱讀

- 上一篇：[[courses/course-shell|Shell Script]]
- 下一篇：[[courses/course-security|資訊安全]]
