---
title: 02 封包分析
date: 2026-12-31
tags:
  - 網路工程
  - 封包分析
---

> [!summary] 一句話總結
> 用 Wireshark 看見實際的網路流量，把課本上的協定和真正的封包對起來。

## 讀過的內容

- **Wireshark 操作**：安裝、選擇網卡、擷取封包、使用過濾條件
- **基本協定**：觀察 Ping（ICMP）、ARP、DNS 的詢問與回應
- **連線過程**：TCP 建立連線的三次交握與結束連線的流程
- **應用層協定**：FTP 的主動與被動模式，HTTP 的方法、狀態碼與標頭
- **封包製作**：認識封包各欄位如何組成，並了解只能在授權環境測試

## 常用的顯示過濾條件

| 想看什麼 | 過濾條件 |
| --- | --- |
| 某個 IP 的流量 | `ip.addr == 192.0.2.10` |
| DNS 查詢 | `dns` |
| HTTPS 常用連接埠 | `tcp.port == 443` |
| 新發起的 TCP 連線 | `tcp.flags.syn == 1 && tcp.flags.ack == 0` |

## 重點整理

- 網站打不開時，可以依序看 **DNS 有沒有回應、TCP 有沒有連上、HTTP 回了什麼狀態碼**。
- FTP 和 HTTP 都不加密，封包裡可能直接看到帳號或內容，所以應改用 SFTP、HTTPS。

相關筆記：[[courses/course-network|網路基礎]]、[[courses/course-security|資訊安全]]

## 繼續閱讀

- 上一篇：[[courses/course-network|網路基礎]]
- 下一篇：[[courses/course-linux|Linux 系統管理]]
