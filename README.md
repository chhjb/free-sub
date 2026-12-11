# free-sub

自用免费节点池：优先吃 **Au1rxx / LeilaoMi verified / 0xRadikal** 等上游 → sing-box 真测 → 分级出库。

## 订阅（按推荐顺序）

| 档位 | Clash | v2ray |
|------|-------|-------|
| **严选 verified** | [clash-verified.yaml](https://raw.githubusercontent.com/chhjb/free-sub/main/output/clash-verified.yaml) | [v2ray-verified.txt](https://raw.githubusercontent.com/chhjb/free-sub/main/output/v2ray-verified.txt) |
| **精品 top** | [clash-top.yaml](https://raw.githubusercontent.com/chhjb/free-sub/main/output/clash-top.yaml) | [v2ray-top.txt](https://raw.githubusercontent.com/chhjb/free-sub/main/output/v2ray-top.txt) |
| **亚洲向** | [clash-asia.yaml](https://raw.githubusercontent.com/chhjb/free-sub/main/output/clash-asia.yaml) | [v2ray-asia.txt](https://raw.githubusercontent.com/chhjb/free-sub/main/output/v2ray-asia.txt) |
| 全量 | [clash.yaml](https://raw.githubusercontent.com/chhjb/free-sub/main/output/clash.yaml) | [v2ray.txt](https://raw.githubusercontent.com/chhjb/free-sub/main/output/v2ray.txt) |

sing-box：`singbox-verified.json` / `singbox-top.json` / `singbox.json`（同目录）。

状态：https://raw.githubusercontent.com/chhjb/free-sub/main/output/status.json  
快捷：https://raw.githubusercontent.com/chhjb/free-sub/main/output/links.txt  

镜像示例：`https://cdn.jsdelivr.net/gh/chhjb/free-sub@main/output/clash-verified.yaml`

## 说明

- **重要**：测活跑在 GitHub（海外）。节点在 CI 通，不代表国内 v2rayNG 一定通；所以 top/verified 已改为偏向 **亚洲出口 + VLESS/Hysteria2**，并限制公共 SS 占比。
- 国内请优先用 **v2ray-verified.txt / clash-verified.yaml**；不够再 top；仍挂请多刷新订阅（免费节点掉线很快）。

## 说明

- **verified**：延迟/吞吐更严，节点更少，优先试这个。  
- 免费节点不保证稳定，客户端请开 url-test。  
- 源列表：`config/sources.json`（`priority_seeds` 会优先测活）。  
- 每 6 小时 Actions 更新；也可手动 Run workflow。
