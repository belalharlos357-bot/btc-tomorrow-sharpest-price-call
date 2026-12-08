# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/belalharlos357-bot/btc-tomorrow-sharpest-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/belalharlos357-bot/btc-tomorrow-sharpest-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

比赛链接：https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94

## 作品说明

本作品打印一句明日 BTC 价格判断：

> BTC extends its oversold rebound tomorrow and reclaims $50,000, as positioning into the Dec 8-9 FOMC forces crowded shorts to cover after the worst week since 2022 flushed sellers to $40,800. The call dies on a 1-hour close below $45,500.

三点拆解：

- 方向：看多反弹，目标重夺 $50,000。以复核锚价 $47,460.41 计，目标涨幅约 +5.35%。
- 催化剂：Dec 8-9 FOMC 前仓位调整，拥挤空头被迫回补；背景为 2022 年以来最差一周将卖盘冲至 $40,800 后的超卖修复。
- 失效位：1 小时收盘跌破 $45,500 则判断失效。以锚价 $47,460.41 计，失效位约 −4.14%。

## 运行方式

直接运行：

```bash
python3 main.py
```

程序仅使用 Python 标准库，运行后打印上述判断句（单行）。

如需同步写入文件，设置环境变量 `MAKEFUN_OUTPUT_DIR` 后再运行：

```bash
MAKEFUN_OUTPUT_DIR=/tmp/btc_out python3 main.py
```

设置后，程序会把同一文本加行尾换行写入该目录的 `entry.txt`（目录不存在则自动创建，UTF-8 编码、`\n` 行尾），同时照常打印到标准输出。

## 文件清单

- `main.py`：入口程序，打印判断句并按需写入 `entry.txt`。
- `README.md`：本说明。
- `LICENSE`：MIT 许可证。
- `VERIFICATION.md`：验证报告。
- `.makefun/owner.json`：make.fun 归属信息。
