# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · BTC Tomorrow](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/belalharlos357-bot/btc-tomorrow-sharpest-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/belalharlos357-bot/btc-tomorrow-sharpest-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

比赛链接：https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94

## 作品说明

明日 BTC 判断（2 句，方向 + 单一催化剂 + 确切失效价）：

> BTC extends its oversold rebound tomorrow and reclaims $50,000, as positioning into the Dec 8-9 FOMC forces crowded shorts to cover after the worst week since 2022 flushed sellers to $40,800. The call dies on a 1-hour close below $45,500.

- 方向敢下注：明日收复 $50,000（2026-12-08 08:11 CST 复核现价 $47,523.90，目标 +5.21%）
- 单一催化剂：12 月 8–9 日 FOMC 会议前的仓位调整迫使拥挤空头回补（上周跌约 23%、2022 年 6 月以来最差一周，周末低点约 $40,800）
- 失效位可核查：1 小时收盘跌破 $45,500（复核时现价下方约 4.26%，当日 1 小时收盘均在 $47,300 上方）

## 运行方式

评判入口（仅标准库，Python 3）：

```bash
python3 main.py   # 打印判断句；若设 MAKEFUN_OUTPUT_DIR，同步写入 entry.txt
```

输出为 2 句单行 UTF-8 文本；输出前程序逐项自检（单行、长度、句数与
方向目标价 / 催化剂 / 失效价 / 失效时框等必备要素），任一项不合规即报错。

## 文件清单

- `main.py` — 评判入口：逐项自检判断句后打印（并按需写 entry.txt）
- `README.md` — 本文件（live 徽章与比赛链接）
- `.makefun/owner.json` — 钱包归属
- `LICENSE` — MIT
- `VERIFICATION.md` — 本地验证记录与成品哈希
