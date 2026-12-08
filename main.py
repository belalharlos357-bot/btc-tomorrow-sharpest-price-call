#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""打印明日 BTC 判断（1–2 句，含方向、单一催化剂与确切失效价），仅标准库。"""
import os

CALL = (
    "BTC extends its oversold rebound tomorrow and reclaims $50,000, "
    "as positioning into the Dec 8-9 FOMC forces crowded shorts to cover "
    "after the worst week since 2022 flushed sellers to $40,800. "
    "The call dies on a 1-hour close below $45,500."
)


def check_call(text):
    # 输出前自检：1-2 句、单行、含方向目标价与确切失效价
    text.encode("utf-8")
    if "\n" in text or "\r" in text or not text.strip():
        raise ValueError("call must be a single non-blank line")
    sentences = [s for s in text.split(". ") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError("call must be 1-2 sentences")
    for token in ("tomorrow", "$50,000", "$45,500", "FOMC"):
        if token not in text:
            raise ValueError(f"call missing required element: {token}")


def main():
    check_call(CALL)
    # 兼容 sealed gate：若平台给出输出目录，同步写入 entry.txt
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8", newline="\n") as f:
            f.write(CALL + "\n")
    print(CALL)


if __name__ == "__main__":
    main()
