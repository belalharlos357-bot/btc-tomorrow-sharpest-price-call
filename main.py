#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""打印明日比特币价格判断，包含方向、催化剂与失效价位，仅使用标准库。"""

import os

# 判断句由方向句与失效句拼接而成，合计两句
CALL = (
    "BTC extends its oversold rebound tomorrow and reclaims $50,000, as positioning into the Dec 8-9 FOMC forces crowded shorts to cover after the worst week since 2022 flushed sellers to $40,800. "
    "The call dies on a 1-hour close below $45,500."
)

def check_call(text):
    # 自检：确保输出为单行、句数合规且关键要素齐全
    encoded = text.encode("utf-8")
    if not encoded:
        raise ValueError("判断句不能为空")
    if "\n" in text or "\r" in text:
        raise ValueError("判断句必须为单行")
    if not text.strip():
        raise ValueError("判断句不能为空")
    sentences = [s for s in text.split(". ") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError("判断句须为一至两句")
    for token in ("tomorrow", "$50,000", "$45,500", "FOMC"):
        if token not in text:
            raise ValueError(f"缺少必备要素：{token}")
    return text

def main():
    # 先自检，再按需同步写入输出目录，最后打印
    text = check_call(CALL)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    print(text)

if __name__ == "__main__":
    main()
