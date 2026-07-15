import os
import sys
import webbrowser

if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(os.path.abspath(sys.executable))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DEFAULT_URL = "https://spendelonmuskmoney.org/"

def open_url(url):
    if url:
        webbrowser.open(url)
        print(f"已打开网址: {url}")
    else:
        print("错误: 未设置有效网址")

if __name__ == '__main__':
    open_url(DEFAULT_URL)