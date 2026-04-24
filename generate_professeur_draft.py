#!/usr/bin/env python3
"""Generate a professeur-style markdown draft."""

import argparse
from pathlib import Path


def build_markdown(args: argparse.Namespace) -> str:
    return (
        f"术语：{args.term}\n"
        f"1. 问题重述：你问的是\"{args.term}\"到底是什么意思/怎么用。\n"
        f"2. 核心定义：{args.definition}\n"
        f"3. 近义桥接：可以先连到 {args.synonyms}，帮助理解它的语义范围。\n"
        "4. 场景示例：\n"
        f"   - 场景：{args.scenario}\n"
        f"   - 法语：{args.sentence_fr}\n"
        f"   - 中文：{args.sentence_zh}\n"
        f"5. 易混对比：{args.contrast}\n"
        f"   - 共同点：{args.common_ground}\n"
        f"   - 关键差别：{args.difference}\n"
        f"6. 迷你检查：{args.check_question}\n"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a French teaching draft in professeur format."
    )
    parser.add_argument("--term", required=True, help="French target term")
    parser.add_argument("--definition", required=True, help="Core definition in Chinese")
    parser.add_argument("--synonyms", required=True, help="Near-synonyms bridge")
    parser.add_argument("--scenario", required=True, help="Scenario setup")
    parser.add_argument("--sentence-fr", required=True, help="French example sentence")
    parser.add_argument("--sentence-zh", required=True, help="Chinese explanation of sentence")
    parser.add_argument("--contrast", required=True, help="Confusing pair label")
    parser.add_argument("--common-ground", required=True, help="Common ground between terms")
    parser.add_argument("--difference", required=True, help="Key usage/tone difference")
    parser.add_argument("--check-question", required=True, help="Mini check question")
    parser.add_argument(
        "--output",
        help="Output markdown file path. If omitted, prints to stdout.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    markdown = build_markdown(args)

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(markdown, encoding="utf-8")
    else:
        print(markdown)


if __name__ == "__main__":
    main()
