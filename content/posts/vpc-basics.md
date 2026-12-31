---
title: AWS VPC 入門：看封包在哪一關被擋下
date: 2026-12-31
tags:
  - 網路工程
  - IPv4
  - AWS
---

VPC（Virtual Private Cloud）是在雲端圈出的一塊私有網路。封包能不能進出，由路由和防火牆一關一關決定。

下面的地圖可以直接操作。選一趟旅程，再關掉任何一個設定，看封包停在哪裡。

<iframe src="../assets/vpc-lab.html#packet" title="互動練習：VPC 封包地圖" loading="lazy" style="width:100%;height:1150px;border:0"></iframe>

地圖的固定設定：公有子網的 NACL 入站放行 443 與 1024–65535，出站放行 443 與 5432；私有子網使用預設 NACL，全部放行；各安全群組的出站全部放行。

## 1. 認識地圖上的零件

一個 VPC 屬於一個區域（Region），可以橫跨區內所有可用區（AZ）。每個子網只能落在一個可用區。

- **子網（Subnet）**：從 VPC 位址切出的一段。路由表有一條通往網際網路閘道的路由，這個子網就叫公有子網。
- **路由表（Route table）**：決定封包的下一站。每張表都有 `local` 路由，讓同一個 VPC 內的子網找得到彼此。
- **網際網路閘道（IGW）**：VPC 對外的門。資源要能從外面以 IPv4 連進來，還需要一個公有 IP。
- **NAT 閘道**：讓私有子網主動連外，例如下載更新，但外面不能主動連進來。
- **安全群組（SG）**：貼在資源上的防火牆，會記得連線。
- **網路 ACL（NACL）**：守在子網邊界的防火牆，不會記得連線。

## 2. 先規劃位址

CIDR 斜線後的數字越大，網段越小。VPC 和子網的 IPv4 網段都必須介於 `/16` 與 `/28` 之間，每個子網有 5 個位址由 AWS 保留。如果還不熟悉斜線的意思，可以先看[[subnet-mask|子網路遮罩]]。

<iframe src="../assets/vpc-lab.html#cidr" title="互動練習：CIDR 試算" loading="lazy" style="width:100%;height:1050px;border:0"></iframe>

建立後，既有網段不能放大或縮小，只能另外加掛次要網段。要和其他 VPC 或公司內網互連時，位址也不能重疊，所以先規劃再建立。

## 3. 路由選最精確的一條

目的地可能同時符合好幾條路由。AWS 會選前綴最長、也就是範圍最小的那條，這叫最長前綴匹配。

<iframe src="../assets/vpc-lab.html#route" title="互動練習：路由比對" loading="lazy" style="width:100%;height:560px;border:0"></iframe>

## 4. 分清楚 SG 和 NACL

回到地圖，選「訪客連網站」並關掉 NACL 的臨時埠規則：請求進得來，回應卻出不去。訪客的瀏覽器用一個臨時埠接收回應，而 NACL 不知道那是回應。

| 比較 | 安全群組 SG | 網路 ACL |
| --- | --- | --- |
| 守在哪裡 | 資源的網路介面 | 子網邊界 |
| 記得連線嗎 | 記得，回應自動放行 | 不記得，回應也要有規則 |
| 規則種類 | 只有允許 | 允許與拒絕 |
| 怎麼判斷 | 有一條允許就通過 | 從編號最小的開始，符合一條就停 |

資料庫的入站來源可以填「Web 的安全群組」。伺服器換了 IP，也不必改規則。

## 5. 對照這個部落格的設定

這個部落格的儲存庫裡有一份 [CloudFormation 網路範本](https://github.com/fanzherui/study-blog/blob/main/infrastructure/cloudformation/network.yaml)，可以和地圖對照：

- `BlogVPC` 使用 `10.0.0.0/16`，`BlogPublicSubnet` 使用 `10.0.1.0/24`。
- `BlogIGWAttachment` 把 IGW 接上 VPC。
- `BlogPublicRoute` 把 `0.0.0.0/0` 送往 IGW，再由 `BlogPublicRouteTableAssociation` 把路由表套用到子網。這兩步讓它成為公有子網。
- `MapPublicIpOnLaunch: true` 讓在這個子網啟動的執行個體自動取得公有 IPv4。
- `BlogSecurityGroup` 只放行 80 埠入站。地圖示範的是 443，如果要提供 HTTPS，還要另外加一條規則。

範本沒有私有子網，也沒有 NAT 閘道，所以沒有 NAT 的費用。

## 6. 留意 NAT 閘道的費用

VPC 本身不收費，但 NAT 閘道按「開著的時間」和「經過的流量」收費，沒有流量也要付時數。私有子網存取同區 S3 時，改走免費的 Gateway 端點，可以省下這部分的處理費。

<iframe src="../assets/vpc-lab.html#cost" title="互動練習：NAT 費用估算" loading="lazy" style="width:100%;height:640px;border:0"></iframe>

估算以美國東部（俄亥俄）為例：NAT 每小時 US$0.045、每 GB US$0.045，每個 NAT 配一個公有 IPv4（每小時 US$0.005），一個月以 730 小時計，未含資料傳輸費。價格查證於 2026 年 12 月，其他區域請看官方定價頁。

## 7. 測驗一下

<iframe src="../assets/vpc-lab.html#exam" title="互動練習：五題測驗" loading="lazy" style="width:100%;height:850px;border:0"></iframe>

## 相關筆記

- [[subnet-mask|子網路遮罩]]說明如何辨識 IPv4 位址的網路部分。
- [[learning-map|學習索引]]收錄網工班的主題筆記。

## 參考資料

- [AWS 官方文件 · VPC CIDR 區塊](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html)
- [AWS 官方文件 · 子網大小與保留位址](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html)
- [AWS 官方文件 · 路由優先順序](https://docs.aws.amazon.com/vpc/latest/userguide/route-tables-priority.html)
- [AWS 官方文件 · 網路 ACL](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html)
- [AWS 官方文件 · 自訂 NACL 與臨時埠](https://docs.aws.amazon.com/vpc/latest/userguide/custom-network-acl.html)
- [AWS · VPC 定價](https://aws.amazon.com/vpc/pricing/)
