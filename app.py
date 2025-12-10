from tkinter import *
from tkinter import Scrollbar
from bs4 import BeautifulSoup
import requests
import webbrowser

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
}

# Global variables to store URLs
flipkart_url = ''
ebay_url = ''
croma_url = ''
amazon_url = ''
olx_url = ''

def scrape_flipkart(name=""):
    global flipkart_url
    try:
        name1 = name.replace(" ", "+")
        flipkart_url = f'https://www.flipkart.com/search?q={name1}'
        res = requests.get(flipkart_url, headers=headers)
        print(res.text)  # Debugging: Print the HTML response

        soup = BeautifulSoup(res.text, 'html.parser')
        product = soup.select_one('a[class*="_1fQZEK"]')  # Adjust this selector
        price = soup.select_one('div[class*="_30jeq3"]')  # Adjust this selector

        if product and price:
            return f"{product.getText().strip()}\nPrice: {price.getText().strip()}\n"
        else:
            return "Product Not Found"
    except Exception as e:
        return f"Error: {e}"



def scrape_ebay(name):
    global ebay_url
    try:
        name1 = name.replace(" ", "+")
        ebay_url = f'https://www.ebay.com/sch/i.html?_nkw={name1}'
        res = requests.get(ebay_url, headers=headers)
        soup = BeautifulSoup(res.text, 'html.parser')
        items = soup.select('.s-item')
        
        for item in items:
            title = item.select_one('.s-item__title')
            price = item.select_one('.s-item__price')
            if title and price:
                return f"{title.getText().strip()}\nPrice: {price.getText().strip()}\n"
        return "Product Not Found"
    except Exception as e:
        return f"Error: {e}"

def scrape_croma(name):
    global croma_url
    try:
        name1 = name.replace(" ", "+")
        croma_url = f'https://www.croma.com/search/?text={name1}'
        res = requests.get(croma_url, headers=headers)
        soup = BeautifulSoup(res.text, 'html.parser')
        product = soup.select_one('h3')
        price = soup.select_one('.pdpPrice')

        if product and price:
            return f"{product.getText().strip()}\nPrice: {price.getText().strip()}\n"
        else:
            return "Product Not Found"
    except Exception as e:
        return f"Error: {e}"

def scrape_amazon(name):
    global amazon_url
    try:
        name1 = name.replace(" ", "-")
        name2 = name.replace(" ", "+")
        amazon_url = f'https://www.amazon.in/s?k={name2}'
        res = requests.get(amazon_url, headers=headers)
        soup = BeautifulSoup(res.text, 'html.parser')
        product = soup.select_one('.a-color-base.a-text-normal')
        price = soup.select_one('.a-price-whole')

        if product and price:
            return f"{product.getText().strip()}\nPrice: ₹{price.getText().strip()}\n"
        else:
            return "Product Not Found"
    except Exception as e:
        return f"Error: {e}"

def scrape_olx(name):
    global olx_url
    try:
        name1 = name.replace(" ", "-")
        olx_url = f'https://www.olx.in/items/q-{name1}'
        res = requests.get(olx_url, headers=headers)
        soup = BeautifulSoup(res.text, 'html.parser')
        product = soup.select_one('._2tW1I')
        price = soup.select_one('._89yzn')

        if product and price:
            return f"{product.getText().strip()}\nPrice: {price.getText().strip()}\n"
        else:
            return "Product Not Found"
    except Exception as e:
        return f"Error: {e}"

def get_urls():
    return f"{flipkart_url}\n\n{ebay_url}\n\n{croma_url}\n\n{amazon_url}\n\n{olx_url}"

def open_url(event):
    webbrowser.open_new(flipkart_url)
    webbrowser.open_new(ebay_url)
    webbrowser.open_new(croma_url)
    webbrowser.open_new(amazon_url)
    webbrowser.open_new(olx_url)

def search():
    product = product_name.get()
    box1.insert(1.0, "Loading...")
    box2.insert(1.0, "Loading...")
    box3.insert(1.0, "Loading...")
    box4.insert(1.0, "Loading...")
    box5.insert(1.0, "Loading...")
    box6.insert(1.0, "Loading...")

    # Clear previous results
    box1.delete(1.0, "end")
    box2.delete(1.0, "end")
    box3.delete(1.0, "end")
    box4.delete(1.0, "end")
    box5.delete(1.0, "end")
    box6.delete(1.0, "end")

    # Perform scraping
    box1.insert(1.0, scrape_flipkart(product))
    box2.insert(1.0, scrape_ebay(product))
    box3.insert(1.0, scrape_croma(product))
    box4.insert(1.0, scrape_amazon(product))
    box5.insert(1.0, scrape_olx(product))
    box6.insert(1.0, get_urls())

window = Tk()
window.wm_title("Price Comparison Tool")
window.minsize(1500, 700)

Label(window, text="Enter Product Name:", font=("Courier", 10)).place(relx=0.2, rely=0.1, anchor="center")
product_name = StringVar()
Entry(window, textvariable=product_name, width=50).place(relx=0.5, rely=0.1, anchor="center")

Button(window, text="Search", width=12, command=search).place(relx=0.5, rely=0.2, anchor="center")

Label(window, text="Flipkart", font=("Courier", 20)).place(relx=0.1, rely=0.3, anchor="center")
Label(window, text="eBay", font=("Courier", 20)).place(relx=0.5, rely=0.3, anchor="center")
Label(window, text="Croma", font=("Courier", 20)).place(relx=0.8, rely=0.3, anchor="center")
Label(window, text="Amazon", font=("Courier", 20)).place(relx=0.1, rely=0.6, anchor="center")
Label(window, text="OLX", font=("Courier", 20)).place(relx=0.5, rely=0.6, anchor="center")
Label(window, text="All URLs", font=("Courier", 20)).place(relx=0.8, rely=0.6, anchor="center")

scrollbar = Scrollbar(window)
box1 = Text(window, height=7, width=50, yscrollcommand=scrollbar.set)
box2 = Text(window, height=7, width=50, yscrollcommand=scrollbar.set)
box3 = Text(window, height=7, width=50, yscrollcommand=scrollbar.set)
box4 = Text(window, height=7, width=50, yscrollcommand=scrollbar.set)
box5 = Text(window, height=7, width=50, yscrollcommand=scrollbar.set)

box1.place(relx=0.2, rely=0.4, anchor="center")
box2.place(relx=0.5, rely=0.4, anchor="center")
box3.place(relx=0.8, rely=0.4, anchor="center")
box4.place(relx=0.2, rely=0.7, anchor="center")
box5.place(relx=0.5, rely=0.7, anchor="center")

box6 = Text(window, height=15, width=50, yscrollcommand=scrollbar.set, fg="blue", cursor="hand2")
box6.place(relx=0.8, rely=0.8, anchor="center")
box6.bind("<Button-1>", open_url)

window.mainloop()
