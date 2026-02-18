import re
import sys
from datetime import datetime

def scan_log_file(file_path, keywords=None):
    if keywords is None:
        keywords = ["ERROR", "Error", "error", "WARN", "Warning", "warning", "FAIL", "fail", "Failed"]

    found = []
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("[!] 文件不存在")
        return []

    print(f"[*] 开始扫描日志：{file_path}")
    print(f"[*] 共 {len(lines)} 行 | 关键字：{' '.join(keywords)}\n")

    for idx, line in enumerate(lines, 1):
        for kw in keywords:
            if kw in line:
                found.append({
                    "line": idx,
                    "keyword": kw,
                    "content": line.strip()
                })
                print(f"[{idx}] 发现 {kw}: {line.strip()}")
                break

    print(f"\n[*] 扫描完成，共找到 {len(found)} 条匹配记录")
    return found

def export_result(found, filename="log_scan_result.txt"):
    if not found:
        print("[!] 无结果可导出")
        return

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"扫描时间：{datetime.now()}\n")
        f.write(f"共匹配：{len(found)} 条\n\n")
        for item in found:
            f.write(f"第 {item['line']} 行 | {item['keyword']}\n")
            f.write(f"{item['content']}\n\n")
    print(f"[*] 结果已导出到 {filename}")

def main():
    print("=== 日志关键字扫描器 ===")
    path = input("请输入日志文件路径：").strip()
    if not path:
        print("[!] 请输入文件路径")
        return

    res = scan_log_file(path)
    export = input("\n是否导出结果？(y/n)：")
    if export.lower() == "y":
        export_result(res)

if __name__ == "__main__":
    main()
