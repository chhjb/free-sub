# free-sub

自用免费节点池：多源聚合 → **sing-box 真实测活** → 出库 Clash / v2ray / sing-box 订阅。

每 6 小时自动更新。失败不会用空列表覆盖上次结果。

## 推荐直接用（精选 Top，更稳更快）

| 客户端 | 订阅 |
|--------|------|
| **Clash / Mihomo / FlClash / Verge** | https://raw.githubusercontent.com/chhjb/free-sub/main/output/clash-top.yaml |
| **同上 · 镜像** | https://cdn.jsdelivr.net/gh/chhjb/free-sub@main/output/clash-top.yaml |
| **v2rayN / v2rayNG / 小火箭** | https://raw.githubusercontent.com/chhjb/free-sub/main/output/v2ray-top.txt |
| **sing-box** | https://raw.githubusercontent.com/chhjb/free-sub/main/output/singbox-top.json |

国内打不开 raw 时，可把链接前加：`https://ghproxy.net/` 或换 jsDelivr。

## 全量订阅

| 格式 | 链接 |
|------|------|
| Clash 全量 | https://raw.githubusercontent.com/chhjb/free-sub/main/output/clash.yaml |
| v2ray 全量 | https://raw.githubusercontent.com/chhjb/free-sub/main/output/v2ray.txt |
| sing-box 全量 | https://raw.githubusercontent.com/chhjb/free-sub/main/output/singbox.json |
| 家宽 Clash | https://raw.githubusercontent.com/chhjb/free-sub/main/output/residential-clash.yaml |

运行摘要：https://raw.githubusercontent.com/chhjb/free-sub/main/output/status.json

## 使用提示

1. 先加 **clash-top / v2ray-top**，节点少、延迟优先排序。
2. 免费节点会挂，客户端打开「自动测速 / url-test」。
3. 手动更新：Actions → **Update Subscriptions** → Run workflow。

## 上游思路参考

Au1rxx/free-vpn-subscriptions、0xRadikal/Free-v2ray-Configs、Ruk1ng001/freeSub、mfuu/FreeProxies、nodesradar 等公开池；本仓再经 sing-box 实测过滤。
