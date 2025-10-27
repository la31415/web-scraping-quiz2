import requests
import re

# 1. 目標網站 (Travel 分類頁)
url = "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"

# 2. 發送 GET 請求取得 HTML 原始碼
response = requests.get(url)
html = response.text

# 3. 撰寫正規表示式樣板 (Pattern)
# 價格格式：£ + 數字 + . + 兩位數字
pattern = r"£\d+\.\d{2}"

# 4. 使用 re.findall() 尋找所有符合價格格式的字串
prices = re.findall(pattern, html)

# 5. 印出結果 (Python List)
print(prices)
