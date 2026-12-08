#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""打印明日 BTC 判断（1-2 句，含方向、单一催化剂与确切失效价），仅标准库。"""
import os

CALL = (
    "BTC extends its oversold rebound tomorrow and reclaims $50,000, "
    "as positioning into the Dec 8-9 FOMC forces crowded shorts to cover "
    "after the worst week since 2022 flushed sellers to $40,800. "
    "The call dies on a 1-hour close below $45,500."
)


def check_call(text):
    # 输出前逐项自检：任一项不合规即报错拦截，绝不输出不合格文本
    text.encode("utf-8")  # 须为合法 UTF-8
    if not text.strip():
        raise ValueError("call must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("call must be a single line without line breaks")
    if not 1 <= len(text) <= 400:
        raise ValueError("call length must be within 1-400 characters")
    sentences = [s for s in text.split(". ") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError("call must be 1-2 sentences")
    required = {
        "BTC": "asset symbol",
        "tomorrow": "time horizon",
        "$50,000": "direction target price",
        "FOMC": "single catalyst",
        "$45,500": "exact invalidation price",
        "1-hour close": "invalidation timeframe",
    }
    for token, label in required.items():
        if token not in text:
            raise ValueError(f"call missing {label}: {token}")


def main():
    check_call(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8", newline="\n") as f:
            f.write(CALL + "\n")
    print(CALL)


if __name__ == "__main__":
    main()
