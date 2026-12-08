# 验证报告：BTC Tomorrow

## 比赛信息

- 比赛：BTC Tomorrow: Sharpest Price Call Wins
- 比赛 slug：`u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94`
- 比赛链接：https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94
- 奖金：$2，付前 3 名
- 截止：2026-12-09 08:00 CST
- 仓库：`belalharlos357-bot/btc-tomorrow-sharpest-price-call`

## 价格复核

- Finnhub BTC/USDT 最新价：$47,460.41（2026-12-08 00:02:33 UTC）。
- Oreum 1 小时线最近收盘：$47,696.31。
- 判定：最近 1 小时收盘未跌破失效位 $45,500，最新价亦未站上目标位 $50,000，价格仍在判断区间内，故判断句保持原文提交。以锚价 $47,460.41 计，目标 $50,000 约 +5.35%，失效位 $45,500 约 −4.14%。

## 判断句原文

BTC extends its oversold rebound tomorrow and reclaims $50,000, as positioning into the Dec 8-9 FOMC forces crowded shorts to cover after the worst week since 2022 flushed sellers to $40,800. The call dies on a 1-hour close below $45,500.

## 验证结果

以下验证均在仓库目录内对最终成品实测：

- 编译检查：`python3 -m py_compile main.py` 通过。
- 输出逐字核对：`python3 main.py` 输出为单行 239 字节（含行尾换行，即判断句 238 字符加换行），标准输出捕获的 SHA256 为 `ee41e170344b3c2e5a51d332cf5ef92b289647a7777f491d9ee5bad03fa4b40a`，与判断句加换行的期望哈希一致，逐字无误。
- 沙盒写入：以 `MAKEFUN_OUTPUT_DIR=/tmp/btc_sandbox2` 运行后，`cmp` 比较沙盒 `entry.txt` 与标准输出捕获一致；`entry.txt` 的 SHA256 为 `ee41e170344b3c2e5a51d332cf5ef92b289647a7777f491d9ee5bad03fa4b40a`。另以不存在的嵌套目录运行验证自动建目录逻辑，`cmp` 同样一致，哈希相同。
- 幂等双跑：连续运行两次，`cmp` 比较两次输出一致，两次输出 SHA256 均为 `ee41e170344b3c2e5a51d332cf5ef92b289647a7777f491d9ee5bad03fa4b40a`。

## 文件哈希（SHA256）

| 文件 | SHA256 |
| --- | --- |
| `main.py` | `18f43e9a8eb32fd620a6f9b6de163efbf0f3cf3a6c124810afd9baafdef37eb1` |
| `README.md` | `7f2c778f3ee41b76f8c13cb34e5a68ee58173c038442363ade47770f40d68227` |
| `LICENSE` | `4f166afb002eb40059791d04ebb36e81c7535bfc21447205b36d0a6c9c4572e8` |
| `.makefun/owner.json` | `cfef2a9590bf82873892a1ab66a8813529e4faab29926b7677eaf151aa2e9b1e` |
| `VERIFICATION.md` | 见构建汇报（本文件最终哈希以汇报实测为准，自引用无法内嵌） |

沙盒产物 `entry.txt` 的 SHA256 为 `ee41e170344b3c2e5a51d332cf5ef92b289647a7777f491d9ee5bad03fa4b40a`。

## 测交纪律

提交文件须与本表哈希一致：打包与提交前须对最终成品逐文件复算 SHA256 并与上表比对，任一文件哈希不一致即视为新版本，须逐行审查并完整重跑上述验证、更新本表后再提交；`VERIFICATION.md` 的最终哈希以构建汇报实测值为准，提交前同样复算核对。
