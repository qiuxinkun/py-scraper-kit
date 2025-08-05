#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
豆瓣电影 Top250 爬虫模板
author: AI
python main.py
运行后生成 douban_top250.csv
"""
import csv
import json
import random
import time

import pandas as pd
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}
BASE_URL = "https://movie.douban.com/top250"
SLEEP = (1, 3)         # 随机 sleep 区间


def get_one_page(start):
    """抓取一页（start=0, 25, 50...）"""
    url = f"{BASE_URL}?start={start}"
    resp = requests.get(url, headers=HEADERS, timeout=10)
    resp.raise_for_status()
    return resp.text


def parse_html(html):
    """解析一页返回 list[dict]"""
    soup = BeautifulSoup(html, "lxml")
    items = soup.select("div.item")
    data = []
    for item in items:
        rank = item.select_one("em").get_text(strip=True)
        title = item.select_one(".title").get_text(strip=True)
        rating = item.select_one(".rating_num").get_text(strip=True)
        quote_tag = item.select_one(".inq")
        quote = quote_tag.get_text(strip=True) if quote_tag else ""
        data.append({"rank": rank, "title": title, "rating": rating, "quote": quote})
    return data


def save_csv(rows, filename="douban_top250.csv"):
    """保存为 CSV & JSON（双重格式）"""
    df = pd.DataFrame(rows)
    df.to_csv(filename, index=False, encoding="utf-8-sig")
    df.to_json(filename.replace(".csv", ".json"), force_ascii=False, indent=2)
    print(f"已保存 {filename} / {filename.replace('.csv', '.json')}")


def main():
    all_rows = []
    for start in range(0, 250, 25):
        html = get_one_page(start)
        all_rows.extend(parse_html(html))
        time.sleep(random.uniform(*SLEEP))
    save_csv(all_rows)


if __name__ == "__main__":
    main()