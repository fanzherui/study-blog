---
title: 09 Docker 與 Kubernetes
date: 2026-12-31
tags:
  - 容器
  - Docker
  - Kubernetes
---

> [!summary] 一句話總結
> 用 Docker 把程式和執行環境包在一起，再用 Kubernetes 管理大量容器。

## 讀過的內容

- **容器觀念**：容器與虛擬機的差異、單體架構與微服務
- **Docker**：映像檔、容器、資料持久化、網路、製作自己的映像檔
- **容器標準**：OCI、containerd、runc 與 Docker 的關係
- **Kubernetes 架構**：API Server、etcd、Scheduler、Controller Manager、kubelet
- **叢集安裝**：minikube、kind，以及用 Vagrant 建立多節點環境
- **資源物件**：Pod、Deployment、Service、ConfigMap、Secret、健康檢查
- **綜合練習主題**：用 WordPress 與 MySQL 組成部落格，並保存資料

## 重點整理

| 名稱 | 簡單說 |
| --- | --- |
| 映像檔 | 建立容器用的範本 |
| Pod | Kubernetes 部署的最小單位，裡面有一個或多個容器 |
| Deployment | 維持指定數量的 Pod，並負責更新版本 |
| Service | 提供固定入口，讓其他程式找到 Pod |
| ConfigMap 與 Secret | 分別存放一般設定與敏感資料 |
| Volume | 保存資料，避免容器重建後消失 |

Secret 預設只是編碼，**不等於加密**，仍要設定存取權限。

相關筆記：[[courses/course-vmware|VMware 虛擬化]]

## 繼續閱讀

- 上一篇：[[courses/course-vmware|VMware 虛擬化]]
