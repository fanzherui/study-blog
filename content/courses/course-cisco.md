---
title: 07 Cisco 企業網路
date: 2026-12-31
tags:
  - 網路工程
  - Cisco
---

> [!summary] 一句話總結
> 學習用 Cisco 交換器和路由器組成企業網路，讓不同部門互通、受控並安全連線。

## 讀過的內容

- **Cisco IOS**：操作模式、基本設定、遠端管理、設定檔與系統備份
- **交換器**：MAC 位址表、Port Security、連接埠設定
- **VLAN 與 Trunk**：802.1Q、VTP、跨 VLAN 路由，並接觸 STP 與 EtherChannel 拓樸
- **路由**：靜態路由、RIPv2、單區域與多區域 OSPF
- **ACL**：標準與延伸存取清單、萬用遮罩、限制遠端管理來源
- **NAT**：靜態 NAT、動態 NAT、PAT
- **VPN**：IPsec 站對站 VPN 的兩個階段，並認識 DMVPN

## 重點整理

| 技術 | 解決什麼問題 |
| --- | --- |
| VLAN | 把不同部門的網路隔開 |
| Trunk | 用一條線路傳送多個 VLAN |
| OSPF | 讓路由器自動學習路徑，線路中斷時重新計算 |
| ACL | 決定哪些流量可以通過 |
| PAT | 讓多台內部電腦共用一個公有 IP 上網 |
| IPsec VPN | 在網際網路上建立加密通道，連接兩個據點 |

## 常用檢查指令

- `show ip interface brief`：看介面狀態與 IP
- `show vlan brief`：看 VLAN 與連接埠
- `show ip route`：看路由表
- `show access-lists`：看 ACL 規則與比對次數
- `show ip nat translations`：看 NAT 轉換紀錄

相關筆記：[[courses/course-network|網路基礎]]

## 繼續閱讀

- 上一篇：[[courses/course-security|資訊安全]]
- 下一篇：[[courses/course-vmware|VMware 虛擬化]]
