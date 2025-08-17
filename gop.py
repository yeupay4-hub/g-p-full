# -*- coding: utf-8 -*-

#===============================
#|Thay Cre Rồi She Bố Chém Nát Lồn Mày
#===============================
#Admin : HOT WAR SÀN TREO

import threading,base64
import os,time,re,json,random
from datetime import datetime, timedelta
from time import sleep,strftime
from bs4 import BeautifulSoup
import requests
import os, sys
import socket

try:
  from faker import Faker
  from requests import session
  from colorama import Fore, Style
  import requests, random, re
  from random import randint
  import requests,pystyle
  import socks
except:
  os.system("pip install faker")
  os.system("pip install requests")
  os.system("pip install colorama")
  os.system('pip install requests && pip install bs4 && pip install pystyle')
  os.system("pip3 install requests pysocks")
  print('__Vui Lòng Chạy Lại Tool__')
from pystyle import Add, Center, Anime, Colors, Colorate, Write, System
xnhac = "\033[1;36m"
do = "\033[1;31m"
luc = "\033[1;32m"
vang = "\033[1;33m"
xduong = "\033[1;34m"
hong = "\033[1;35m"
trang = "\033[1;39m"
whiteb="\033[1;39m"
red="\033[0;31m"
redb="\033[1;31m"
end='\033[0m'
dev="\033[1;39m[\033[1;31m×\033[1;39m]\033[1;39m"

def banner():
    banner = f"""
\033[38;5;198m█\033[38;5;201m█████\033[38;5;93m    ███████   ███████         ██   ██    █████    ██\033[0m
\033[38;5;200m██   ██\033[38;5;135m     ██      ██              ██   ██   ██   ██   ██\033[0m
\033[38;5;201m██          ██      ██              ██   ██   ██        ██\033[0m
\033[38;5;135m██          ██      ██████          ██   ██   ██        ██\033[0m
\033[38;5;93m██          ██      ██               ██ ██    ██        ██\033[0m
\033[38;5;198m██   ██     ██      ██                ███     ██   ██   ██\033[0m
\033[38;5;201m █████      ██      ███████            █       █████    ███████\033[0m

\033[1;31m                © Bản Quyền CTEVCL-TOOL ! SOURCE CODE PYTHON GỘP!

\033[1;33m==========================================================
[⟨⟩] \033[1;31m➩ \033[1;31mAdmin: \033[1;34mN-Tool
[⟨⟩] \033[1;31m➩ \033[1;34mFaceBook: \033[1;39mhttps://www.facebook.com/ng.xau.k25
[⟨⟩] \033[1;31m➩ \033[1;34mGiới hạn thiết bị : \033[1;32m1/*
\033[1;33m==========================================================
                      \033[1;34m[FULL SOURCE CODE VIP]
\033[1;36m[⟨⟩]➩ \033[1;34m  TOOL GOP PYTHON CTEVCL❄️   
\033[1;33m==========================================================
"""
    for X in banner:
        sys.stdout.write(X)
        sys.stdout.flush()
        time.sleep(0.000001)
def bes4(url):
    # Gửi yêu cầu GET đến URL
    response = requests.get(url)
    
    # Nếu yêu cầu thành công (status code 200)
    if response.status_code == 200:
        # Phân tích nội dung HTML của trang web
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Tìm thẻ <span> chứa thông tin phiên bản và trạng thái bảo trì
        version_tag = soup.find('span', id='version0')
        maintenance_tag = soup.find('span', id='maintenance0')
        
        # Lấy nội dung văn bản bên trong thẻ
        version = version_tag.text.strip() if version_tag else None
        maintenance = maintenance_tag.text.strip() if maintenance_tag else None
        
        return version, maintenance
    
    return None, None

def checkver():
    url = 'https://key.c25tool.net/'
    version, maintenance = bes4(url)
    
    if maintenance == 'on':
        print("Tool đang được bảo trì. Vui lòng thử lại sau. \nHoặc vào nhóm Tele: https://t.me/+Fz2j0ObF2hNiNGJl")
        sys.exit()
    
    return version

# Sử dụng hàm checkver để kiểm tra phiên bản
current_version = checkver()
if current_version:
  
    print(f"Phiên bản hiện tại: {current_version}")
else:
    print("Không thể lấy thông tin phiên bản hoặc tool đang được bảo trì.")
# Hàm để lấy địa chỉ IP của thiết bị
def get_ip_address():
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
        return ip_address
    except:
        return None

# Hàm để hiển thị địa chỉ IP của thiết bị
def display_ip_address(ip_address):
    if ip_address:
        banner = """
\033[1;34m █████    ███████   ███████         ██   ██    █████    ██\033[0m
\033[1;34m██   ██     ██      ██              ██   ██   ██   ██   ██\033[0m
\033[1;34m██          ██      ██              ██   ██   ██        ██\033[0m
\033[1;34m██          ██      ██████          ██   ██   ██        ██\033[0m
\033[1;34m██          ██      ██               ██ ██    ██        ██\033[0m
\033[1;34m██   ██     ██      ██                ███     ██   ██   ██\033[0m
\033[1;34m █████      ██      ███████            █       █████    ███████\033[0m

\033[1;31m               © Bản Quyền CTEVCL-TOOL ! SOURCE CODE PYTHON GỘP!

\033[1;33m==========================================================
[⟨⟩] \033[1;31m➩ \033[1;31mAdmin: \033[1;34mCTE VCL❄️
[⟨⟩] \033[1;31m➩ \033[1;34mFaceBook: \033[1;39mhttps://www.facebook.com/ng.xau.k25
[⟨⟩] \033[1;31m➩ \033[1;34mGiới hạn thiết bị : \033[1;32m1/*
\033[1;33m==========================================================
                      \033[1;34m[FULL SOURCE CODE VIP]
\033[1;36m[⟨⟩]➩ \033[1;34m  TOOL GOP PYTHON CTEVCL❄️   
\033[1;33m==========================================================
"""

        os.system('cls' if os.name == 'nt' else 'clear')
        for x in banner:
            print(x, end="")
            time.sleep(0.001)

        print(f"\033[1;32mĐịa chỉ IP : {ip_address}     Version: {current_version}")
    else:
        print("Không thể lấy địa chỉ IP của thiết bị.")

# Hàm để lưu thông tin IP và key vào tệp tin JSON
def luu_thong_tin_ip(ip, key, expiration_date):
    data = {}
    try:
        with open('ip_key.json', 'r') as file:
            data = json.load(file)
    except FileNotFoundError:
        pass

    # Lưu key cho IP vào trong dữ liệu
    data[ip] = {'key': key, 'expiration_date': expiration_date.isoformat()}

    # Lưu lại vào tệp tin
    with open('ip_key.json', 'w') as file:
        json.dump(data, file)

# Hàm để kiểm tra xem IP đã sử dụng key chưa và key còn hạn hay không
def kiem_tra_ip(ip):
    try:
        with open('ip_key.json', 'r') as file:
            data = json.load(file)
            if ip in data:
                expiration_date = datetime.fromisoformat(data[ip]['expiration_date'])
                if expiration_date > datetime.now():
                    return data[ip]['key']
            return None
    except (FileNotFoundError, KeyError, TypeError):
        return None

# Hàm để tạo key và URL mới dựa trên IP hiện tại
def generate_key_and_url(ip_address):
    ngay = int(datetime.now().day)
    key1 = str(ngay * 27 + 27)
 #   keyvip=("ntoolvip")
    
    # Xử lý địa chỉ IP để chỉ lấy các số
    ip_numbers = ''.join(filter(str.isdigit, ip_address))
        
    key = f'NTOOL-{key1}{ip_numbers}'
    # Thời gian hết hạn là 23:59:00 hôm nay
    expiration_date = datetime.now().replace(hour=23, minute=59, second=0, microsecond=0)
    url = f'https://key.c25tool.net/key.html?key={key}'
    return url, key, expiration_date

# Hàm để kiểm tra xem đã qua 00:00:01 của ngày mới chưa
def da_qua_gio_moi():
    now = datetime.now()
    midnight = now.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
    start_new_day = midnight + timedelta(seconds=1)
    return now >= start_new_day
# Chương trình chính
def main():
    # Key cố định
    key_dung = "SOURCE-CODE-TOOL-PYTHON-CTEVCL"
    
    # Hiển thị banner/IP nếu muốn
    ip_address = get_ip_address()
    display_ip_address(ip_address)

    # Yêu cầu nhập key
    nhap_key = input("Nhập api key cố định truy cập: ").strip()
    if nhap_key != key_dung:
        print("Key sai! Vui lòng liên hệ Admin để lấy key.")
        sys.exit()
    else:
        print("Api Key đúng! Mời bạn sử dụng tool.")
        sleep(1)

if __name__ == "__main__":
    main()
while True:
	os.system('cls' if os.name == 'nt' else 'clear')
	banner()
	print("\033[1;37m╔══════════════════════╗         ")
	print("\033[1;37m║  \033[1;32mTool Auto Golike    \033[1;37m║          ")
	print("\033[1;37m╚══════════════════════╝           ")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m1 \033[1;97m: \033[1;34mTool Auto TikTok \033[1;32m[Online] \033[1;32m[Termux]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m2 \033[1;97m: \033[1;34mTool Auto TikTok Tự Động \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m3 \033[1;97m: \033[1;34mTool Auto Instagram \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m4 \033[1;97m: \033[1;34mTool Auto Twitter \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m5 \033[1;97m: \033[1;34mTool Auto Youtube \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m6 \033[1;97m: \033[1;34mTool Auto Thread \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m7 \033[1;97m: \033[1;34mTool Auto Linkedin \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print("\033[1;37m╔══════════════════════╗         ")
	print("\033[1;37m║  \033[1;32mTool Tương Tác Chéo \033[1;37m║          ")
	print("\033[1;37m╚══════════════════════╝           ")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m8 \033[1;97m: \033[1;34mTool TTC Facebook \033[0;31m[Offline] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m9 \033[1;97m: \033[1;34mTool TTC Pro5 \033[0;31m[Offline] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m10 \033[1;97m: \033[1;34mTool TTC Pro5v1 \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m11 \033[1;97m: \033[1;34mTool TTC TikTok \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m12 \033[1;97m: \033[1;34mTool TTC Instagram \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print("\033[1;37m╔══════════════════════╗         ")
	print("\033[1;37m║  \033[1;32mTool TDS            \033[1;37m║          ")
	print("\033[1;37m╚══════════════════════╝           ")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m13 \033[1;97m: \033[1;34mTool TDS Facebook \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m14 \033[1;97m: \033[1;34mTool TDS Pro5 \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m15 \033[1;97m: \033[1;34mTool TDS Pro5v1 \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m16 \033[1;97m: \033[1;34mTool TDS TikTok \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m17 \033[1;97m: \033[1;34mTool TDS Instagram \033[1;32m[Online] \033[1;32m[Termux + PC]")
	print("\033[1;37m╔══════════════════════╗         ")
	print("\033[1;37m║  \033[1;32mTool Tiện Ích \033[1;37m      ║   ")
	print("\033[1;37m╚══════════════════════╝           ")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m18 \033[1;97m: \033[1;34mTool Get ID Facebook \033[1;32m[Online]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m19 \033[1;97m: \033[1;34mTool Get Token Facebook \033[1;32m[Online]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m20 \033[1;97m: \033[1;34mTool Spam Message \033[1;32m[Online]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m21 \033[1;97m: \033[1;34mTool Share Ảo Facebook \033[1;32m[Online]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m22 \033[1;97m: \033[1;34mTool Đào Mail \033[1;32m[Online]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m23 \033[1;97m: \033[1;34mTool Reg Facebook  \033[1;32m[Online]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m24 \033[1;97m: \033[1;34mTool Spam SMS \033[1;32m[Online]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m25 \033[1;97m: \033[1;34mTool Fake Cccd \033[1;33m[update]")
	print("\033[1;37m╔══════════════════════╗         ")
	print("\033[1;37m║  \033[1;32mTool TikTok ║   ")
	print("\033[1;37m╚══════════════════════╝           ")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m26 \033[1;97m: \033[1;34mTool Buff Fl TikTok \033[1;32m[Online]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m27 \033[1;97m: \033[1;34mTool Buff  TikTok \033[1;32m[Online]")
	print(f"\033[1;97m[\033[1;32m*\033[1;97m] \033[1;33m00 \033[1;97m: \033[1;34mThoát Tool \033[1;32m[Online]")
	chon = input('\033[1;91m┌─╼\033[1;97m[\033[1;91m<\033[1;97m/\033[1;91m>\033[1;97m]--\033[1;91m>\033[1;97m Nhập lựa chọn \033[1;97m \n\033[1;91m└─╼\033[1;91m✈ \033[1;33m : ')
	print('\033[1;39m─────────────────────────────────────────────────────────── ')
	if chon == '1':
		# Thành Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/AutoTikTokv1.py').text)
	elif chon == '2':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/AutoTikTokv2.py').text)
	elif chon == '3':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/AutoIG.py').text)
	elif chon == '4':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/AutoX.py').text)
	elif chon == '5':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/AutoYTB.py').text)
	elif chon == '6':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/AutoTheads.py').text)
	elif chon == '7':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/AutoLinkedin.py').text)
		# TTC
	elif chon == '27':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/refs/heads/main/BUFFTIK.py').text)
	elif chon == '9':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/TTCPRO5.py').text)
	elif chon == '10':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/TTCPRO5v1.py').text)
	elif chon == '26':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/refs/heads/main/FLTIK.py').text)
	elif chon == '12':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/TTCIG.py').text)
		# TDS
	elif chon == '13':
		# Thanh Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/TDSFULLJOB.py').text)
	elif chon == '14':
		# Thanh Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/TDSPRO5.py').text)
	elif chon == '15':
		# Thanh Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/TDSPRO5v1.py').text)
	elif chon == '16':
		# Thanh Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/TDSTIKTOK.py').text)
	elif chon == '17':
		# Thanh Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/TDSIG.py').text)	
		# Tiên ích
	elif chon == '18':
		# Thanh Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/GETUID.py').text)
	elif chon == '19':
		# Thanh Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/GETTOKEN.py').text)
	elif chon == '20':
		exec(requests.get('https://raw.githubusercontent.com/yeupay4-hub/TOOLWARMESS/5ed98ed9b6bbc6e2beae6fd8105ff32819d91c12/war.py').text)
	elif chon == '23':
		# Thanh Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/refs/heads/main/REGFB.py').text)
	elif chon == '22':
		# Thanh Công
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/main/DAOMAIL.py').text)
	elif chon == '24':
		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/refs/heads/main/SPAMSMSV1.py').text)
#    elif chon == '21':
#		exec(requests.get('https://raw.githubusercontent.com/Nhatp1/Nekoto/refs/heads/main/SHAREAO.py').text)          
	else:
		sys.exit("")