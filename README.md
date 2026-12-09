# free-sub

自用免费节点池：多源聚合 → sing-box 真测 → 出库订阅。每 6 小时自动更新。

## 推荐订阅（先用这些）

| 用途 | 链接 |
|------|------|
| **精品 Clash** | https://raw.githubusercontent.com/chhjb/free-sub/main/output/clash-top.yaml |
| **精品 v2ray** | https://raw.githubusercontent.com/chhjb/free-sub/main/output/v2ray-top.txt |
| **精品 sing-box** | https://raw.githubusercontent.com/chhjb/free-sub/main/output/singbox-top.json |
| **亚洲向 Clash** | https://raw.githubusercontent.com/chhjb/free-sub/main/output/clash-asia.yaml |
| **亚洲向 v2ray** | https://raw.githubusercontent.com/chhjb/free-sub/main/output/v2ray-asia.txt |

镜像（jsDelivr）：把路径换成  
`https://cdn.jsdelivr.net/gh/chhjb/free-sub@main/output/clash-top.yaml`

## 全量

- Clash: https://raw.githubusercontent.com/chhjb/free-sub/main/output/clash.yaml  
- v2ray: https://raw.githubusercontent.com/chhjb/free-sub/main/output/v2ray.txt  
- sing-box: https://raw.githubusercontent.com/chhjb/free-sub/main/output/singbox.json  

运行状态：https://raw.githubusercontent.com/chhjb/free-sub/main/output/status.json  
快捷列表：https://raw.githubusercontent.com/chhjb/free-sub/main/output/links.txt  

## 说明

- 免费节点不保证稳定，客户端请开自动测速。
- 精品：延迟/吞吐/协议更严 + 国家均衡；亚洲向：JP/KR/HK/TW/SG 等。
- 改源：编辑 `config/sources.json`。
- 手动跑：Actions → Update Subscriptions → Run workflow。
- 详细按国家链接见跑完后的 `SUBSCRIBE.md`（自动生成，不覆盖本 README）。
