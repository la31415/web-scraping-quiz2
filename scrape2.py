import requests
from bs4 import BeautifulSoup
import json

def main():
    # 1. 使用 requests 取得網頁內容
    url = "http://books.toscrape.com/catalogue/category/books/travel_2/index.html"
    
    try:
        response = requests.get(url)
        response.raise_for_status() # 檢查請求是否成功
        response.encoding = 'utf-8' # 確保編碼正確
        
        # 使用 BeautifulSoup 與 lxml 解析器建立 Soup 物件
        soup = BeautifulSoup(response.text, "lxml")
        
        # 最終儲存所有書籍資料的列表
        all_books_data = []

        # 2. 定位到頁面上所有書籍的容器 (<article class="product_pod">)
        book_containers = soup.find_all("article", class_="product_pod")

        # 3. 遍歷 (Loop) 每一本書的容器
        for book in book_containers:
            
            # --- 擷取書名 (Title) ---
            # 在 <h3> 標籤內的 <a> 標籤中，擷取 <a> 標籤的 title 屬性
            title = "N/A" # 預設值
            title_tag = book.find("h3")
            if title_tag:
                a_tag = title_tag.find("a")
                if a_tag:
                    title = a_tag.get("title", "N/A") # 使用 .get() 安全地取得屬性

            # --- 擷取價格 (Price) ---
            # 在 <p class="price_color"> 標籤內
            price = "N/A" # 預設值
            price_tag = book.find("p", class_="price_color")
            if price_tag:
                price = price_tag.text.strip() # .text 取得文字並用 .strip() 去除空白

            # --- 擷取評分 (Rating) ---
            # 資訊藏在 <p> 標籤的 class 屬性中 (例如 "star-rating Three")
            rating = "N/A" # 預設值
            # 找到 class 包含 "star-rating" 的 <p> 標籤
            rating_tag = book.find("p", class_="star-rating") 
            if rating_tag:
                # .get("class") 會返回一個 class 名稱的列表, e.g., ['star-rating', 'Three']
                class_list = rating_tag.get("class", [])
                if len(class_list) > 1:
                    # 我們需要第二個值 (索引為 1)
                    rating = class_list[1] 

            # 4. 將每本書的資訊整理成一個 Python 字典
            book_data = {
                "title": title,
                "price": price,
                "rating": rating
            }
            
            # 5. 將書本的字典加入一個列表
            all_books_data.append(book_data)

        # 6. 程式執行後，在終端機將這個最終的列表印出 (輸出成 json)
        #    使用 json.dumps 確保格式正確，特別是處理 unicode 和縮排
        print(json.dumps(all_books_data, indent=2, ensure_ascii=False))

    except requests.exceptions.RequestException as e:
        print(f"無法取得網頁內容: {e}")
    except Exception as e:
        print(f"處理時發生錯誤: {e}")

if __name__ == "__main__":
    main()
