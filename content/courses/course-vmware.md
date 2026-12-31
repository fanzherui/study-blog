---
title: 08 VMware 虛擬化
date: 2026-12-31
tags:
  - 虛擬化
  - VMware
---

> [!summary] 一句話總結
> 把一台實體主機分給多台虛擬機使用，再用 vCenter 集中管理多台主機。

## 讀過的內容

- **Workstation 網路**：Bridged、NAT、Host-Only 三種連線方式
- **ESXi**：安裝虛擬化主機與基本設定
- **vCenter**：集中管理主機，並整合 Windows AD 與 DNS
- **虛擬網路**：虛擬交換器、Port Group，以及實體網卡的對應
- **共用儲存**：用 iSCSI 讓多台主機使用同一個儲存空間
- **遷移與可用性**：vMotion、DRS、HA、FT 的用途

## 重點整理

| 名稱 | 簡單說 |
| --- | --- |
| Bridged | 虛擬機像一台獨立電腦，直接接上實體網路 |
| NAT | 虛擬機透過主機連到外部 |
| Host-Only | 只和主機及同一虛擬網路的虛擬機互通 |
| vMotion | 把執行中的虛擬機搬到另一台主機 |
| DRS | 依資源用量，平衡各主機的負載 |
| HA | 主機故障時，在其他主機重新啟動虛擬機 |
| FT | 同步維持一份備援虛擬機，故障時接手 |

**HA 和 FT 的差別**：HA 需要重新開機，會有短暫中斷；FT 的目標是不中斷，但使用更多資源。

## 繼續閱讀

- 實作專案：[[projects/project-vmware-ha|VMware 安裝與高可用性]]
- 上一篇：[[courses/course-cisco|Cisco 企業網路]]
- 下一篇：[[courses/course-k8s|Docker 與 Kubernetes]]
