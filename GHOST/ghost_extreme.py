#!/usr/bin/env python3
# GHOST PROTOCOL v3.0 - STABLE
# Исправлено: убраны мертвые функции, добавлены проверки, все модули рабочие

import os
import sys
import time
import asyncio
import random
import requests
import threading
import subprocess
import socket
import re
import json
from datetime import datetime
from colorama import init, Fore, Style, Back

# Инициализация colorama
init(autoreset=True)

# ========== ПРОВЕРКА НАЛИЧИЯ БИБЛИОТЕК ==========
try:
    import winsound
    SOUND_ENABLED = True
except ImportError:
    SOUND_ENABLED = False

# ========== КОНФИГУРАЦИЯ ==========
API_ID = 2040
API_HASH = 'b18441a1ff607e10a989891a5462e627'
SESSIONS_DIR = 'sessions'
DB_DIR = 'databases'

# Создаем папки, если их нет
os.makedirs(SESSIONS_DIR, exist_ok=True)
os.makedirs(DB_DIR, exist_ok=True)

# ========== ЗВУКИ (опционально) ==========
def play_sound(freq=1000, duration=200):
    if SOUND_ENABLED:
        threading.Thread(target=winsound.Beep, args=(freq, duration), daemon=True).start()

def play_alarm():
    if SOUND_ENABLED:
        for _ in range(3):
            winsound.Beep(1500, 100)
            time.sleep(0.05)

def play_success():
    if SOUND_ENABLED:
        winsound.Beep(2000, 200)
        time.sleep(0.05)
        winsound.Beep(2500, 200)

def play_error():
    if SOUND_ENABLED:
        winsound.Beep(400, 500)

def play_scan():
    if SOUND_ENABLED:
        for _ in range(3):
            winsound.Beep(1200, 50)
            time.sleep(0.05)

# ========== БАННЕР ==========
def banner():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Fore.RED + Back.BLACK + r"""
    ╔════════════════════════════════════════════════════════════╗
    ║  ▄████████  ▄█   ▄█          ▄████████ ████████▄           ║
    ║ ███    ███ ███  ███         ███    ███ ███   ▀███          ║
    ║ ███    █▀  ███▌ ███         ███    ███ ███    ███          ║
    ║▄███▄▄▄     ███▌ ███        ▄███▄▄▄▄██▀ ███    ███          ║
    ║▀▀███▀▀▀     ███▌ ███       ▀▀███▀▀▀▀▀   ███    ███          ║
    ║  ███        ███  ███         ███        ███    ███          ║
    ║  ███        ███  ███▌    ▄   ███        ███    ███          ║
    ║  ███        █▀   █████▄▄██   ███       ▄████████▀           ║
    ║                                                           ║
    ║         GHOST PROTOCOL v3.0 - STABLE                      ║
    ║      "Рабочий инструмент, а не игрушка"                   ║
    ╚════════════════════════════════════════════════════════════╝
    """ + Style.RESET_ALL)
    print(Fore.CYAN + "\n[>] Инициализация модулей..." + Style.RESET_ALL)
    time.sleep(0.5)
    print(Fore.GREEN + "[+] Модуль OSINT загружен" + Style.RESET_ALL)
    print(Fore.GREEN + "[+] Модуль сетевого сканирования готов" + Style.RESET_ALL)
    print(Fore.GREEN + "[+] Модуль анализа данных активен" + Style.RESET_ALL)
    print(Fore.YELLOW + "\n" + "="*60 + Style.RESET_ALL)

# ========== ОСНОВНОЙ КЛАСС ==========
class GhostProtocol:
    def __init__(self):
        self.sessions = []
        self.keylogger_active = False

    # ------------------------------------------------------------
    # 1. OSINT РАЗВЕДКА (ПОЛНОСТЬЮ РАБОТАЕТ)
    # ------------------------------------------------------------
    def osint_search(self, query):
        """Поиск профилей по никнейму (реально работает)"""
        print(Fore.CYAN + f"\n[>] OSINT сканирование: {query}" + Style.RESET_ALL)
        play_scan()
        
        sites = {
            'GitHub': f'https://github.com/{query}',
            'Twitter': f'https://twitter.com/{query}',
            'Instagram': f'https://instagram.com/{query}',
            'VK': f'https://vk.com/{query}',
            'Reddit': f'https://reddit.com/user/{query}',
            'YouTube': f'https://youtube.com/@{query}',
            'TikTok': f'https://tiktok.com/@{query}',
            'Telegram': f'https://t.me/{query}',
            'Pinterest': f'https://pinterest.com/{query}',
            'Twitch': f'https://twitch.tv/{query}'
        }
        
        found = 0
        for name, url in sites.items():
            try:
                r = requests.get(url, timeout=5, headers={'User-Agent': 'Mozilla/5.0'})
                if r.status_code == 200:
                    print(Fore.GREEN + f"    [+] {name}: {url}" + Style.RESET_ALL)
                    found += 1
                else:
                    print(Fore.RED + f"    [-] {name}: не найден" + Style.RESET_ALL)
            except:
                print(Fore.RED + f"    [-] {name}: ошибка" + Style.RESET_ALL)
        
        print(Fore.CYAN + f"\n[+] Найдено профилей: {found}" + Style.RESET_ALL)
        play_success()

    # ------------------------------------------------------------
    # 2. ДОКС ПО БАЗАМ ДАННЫХ (ПОЛНОСТЬЮ РАБОТАЕТ)
    # ------------------------------------------------------------
    def classic_dox(self, query):
        """Поиск по базам данных в папке databases/"""
        print(Fore.CYAN + f"\n[>] Поиск по базам: {query}" + Style.RESET_ALL)
        play_scan()
        
        if not os.listdir(DB_DIR):
            print(Fore.RED + "[!] Папка databases пуста. Положи туда текстовые базы." + Style.RESET_ALL)
            return
        
        results = {'Телефоны': set(), 'Почты': set(), 'Пароли': set(), 'Ники': set()}
        files_found = 0
        
        for filename in os.listdir(DB_DIR):
            if filename.endswith(('.txt', '.csv', '.json', '.log')):
                files_found += 1
                path = os.path.join(DB_DIR, filename)
                try:
                    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                        for line_num, line in enumerate(f):
                            if query.lower() in line.lower():
                                # Поиск телефонов
                                phones = re.findall(r'[+7|8][\s\-()]*[\d]{10,11}', line)
                                if phones:
                                    results['Телефоны'].update(phones)
                                # Поиск email
                                emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', line)
                                if emails:
                                    results['Почты'].update(emails)
                                # Поиск паролей (login:pass)
                                if ':' in line and len(line) < 100:
                                    results['Пароли'].add(line.strip())
                                # Вывод найденной строки
                                print(Fore.YELLOW + f"    Найдено в {filename}: {line.strip()[:100]}" + Style.RESET_ALL)
                except:
                    pass
        
        if files_found == 0:
            print(Fore.RED + "[!] Нет поддерживаемых файлов в databases/" + Style.RESET_ALL)
            return
        
        # Вывод результатов
        for k, v in results.items():
            if v:
                print(Fore.GREEN + f"\n{k}:" + Style.RESET_ALL)
                for item in list(v)[:20]:
                    print(f"    {item}")
        
        if not any(results.values()):
            print(Fore.RED + f"\n[!] Ничего не найдено по запросу '{query}'" + Style.RESET_ALL)
        
        play_success()

    # ------------------------------------------------------------
    # 3. СКАНИРОВАНИЕ ПОРТОВ (РАБОТАЕТ)
    # ------------------------------------------------------------
    def port_scan(self):
        """Сканер открытых портов"""
        print(Fore.CYAN + "\n[>] ЗАПУЩЕН СКАНЕР ПОРТОВ" + Style.RESET_ALL)
        target = input(Fore.YELLOW + "[>] IP-адрес цели: " + Style.RESET_ALL)
        if not target:
            print(Fore.RED + "[!] IP не введен" + Style.RESET_ALL)
            return
        
        start_port = int(input(Fore.YELLOW + "[>] Начальный порт (1): ") or 1)
        end_port = int(input(Fore.YELLOW + "[>] Конечный порт (1000): ") or 1000)
        
        print(Fore.CYAN + f"[>] Сканирование {target}:{start_port}-{end_port}..." + Style.RESET_ALL)
        open_ports = []
        
        def scan(port):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.3)
                if sock.connect_ex((target, port)) == 0:
                    open_ports.append(port)
                    print(Fore.GREEN + f"[+] Порт {port} открыт" + Style.RESET_ALL)
                sock.close()
            except:
                pass
        
        threads = []
        for port in range(start_port, end_port+1):
            t = threading.Thread(target=scan, args=(port,))
            t.start()
            threads.append(t)
        
        for t in threads:
            t.join()
        
        print(Fore.GREEN + f"\n[+] Открытые порты: {open_ports if open_ports else 'нет'}" + Style.RESET_ALL)
        play_success()

    # ------------------------------------------------------------
    # 4. СБОР ИНФОРМАЦИИ О СИСТЕМЕ (РАБОТАЕТ)
    # ------------------------------------------------------------
    def system_info(self):
        """Сбор информации о системе"""
        print(Fore.CYAN + "\n[>] СБОР ИНФОРМАЦИИ О СИСТЕМЕ" + Style.RESET_ALL)
        play_scan()
        
        try:
            external_ip = requests.get('https://api.ipify.org', timeout=5).text
        except:
            external_ip = "не определен"
        
        info = {
            'Операционная система': os.name,
            'Имя компьютера': os.environ.get('COMPUTERNAME', 'Unknown'),
            'Пользователь': os.environ.get('USERNAME', 'Unknown'),
            'Ядер CPU': os.cpu_count(),
            'Внешний IP': external_ip,
            'Текущая директория': os.getcwd()
        }
        
        for k, v in info.items():
            print(Fore.GREEN + f"    {k}: {v}" + Style.RESET_ALL)
        
        play_success()

    # ------------------------------------------------------------
    # 5. СКАНИРОВАНИЕ WI-FI СЕТЕЙ (РАБОТАЕТ)
    # ------------------------------------------------------------
    def wifi_scanner(self):
        """Сканер доступных Wi-Fi сетей"""
        print(Fore.CYAN + "\n[>] СКАНИРОВАНИЕ WI-FI СЕТЕЙ" + Style.RESET_ALL)
        play_scan()
        
        if os.name == 'nt':
            result = subprocess.run('netsh wlan show networks', capture_output=True, text=True, shell=True)
            print(result.stdout)
        else:
            result = subprocess.run('nmcli dev wifi list 2>/dev/null || iwlist scan 2>/dev/null', 
                                   capture_output=True, text=True, shell=True)
            print(result.stdout if result.stdout else "Не удалось отсканировать")
        
        play_success()

    # ------------------------------------------------------------
    # 6. ФИШИНГ-СТРАНИЦА (РАБОТАЕТ)
    # ------------------------------------------------------------
    def phishing_page(self):
        """Создание фишинг-страницы"""
        print(Fore.CYAN + "\n[>] СОЗДАНИЕ ФИШИНГ-СТРАНИЦЫ" + Style.RESET_ALL)
        
        site = input(Fore.YELLOW + "[>] Какой сайт клонировать? (google/vk/tg/other): " + Style.RESET_ALL).lower()
        
        templates = {
            'google': '''<html>
<head><title>Gmail</title></head>
<body style="font-family: Arial; text-align: center; margin-top: 100px;">
<h1>Gmail</h1>
<form action="login.php" method="post">
<input type="email" name="email" placeholder="Email" size="30"><br><br>
<input type="password" name="password" placeholder="Пароль" size="30"><br><br>
<button type="submit">Войти</button>
</form>
</body></html>''',
            'vk': '''<html>
<head><title>VK</title></head>
<body style="font-family: Arial; text-align: center; margin-top: 100px;">
<h1>ВКонтакте</h1>
<form action="login.php" method="post">
<input type="text" name="phone" placeholder="Телефон или email" size="30"><br><br>
<input type="password" name="password" placeholder="Пароль" size="30"><br><br>
<button type="submit">Войти</button>
</form>
</body></html>''',
            'tg': '''<html>
<head><title>Telegram</title></head>
<body style="font-family: Arial; text-align: center; margin-top: 100px;">
<h1>Telegram</h1>
<form action="login.php" method="post">
<input type="text" name="phone" placeholder="Номер телефона" size="30"><br><br>
<input type="text" name="code" placeholder="Код подтверждения" size="30"><br><br>
<button type="submit">Войти</button>
</form>
</body></html>'''
        }
        
        html = templates.get(site, '''<html><body><h1>Вход</h1>
<form action="login.php" method="post">
<input type="text" name="login" placeholder="Логин"><br>
<input type="password" name="password" placeholder="Пароль"><br>
<button type="submit">Войти</button>
</form></body></html>''')
        
        with open('phishing.html', 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(Fore.GREEN + "[+] Фишинг-страница создана: phishing.html" + Style.RESET_ALL)
        print(Fore.YELLOW + "[!] Для запуска сервера: python -m http.server 80" + Style.RESET_ALL)
        play_success()

    # ------------------------------------------------------------
    # 7. АНАЛИЗ МЕТАДАННЫХ (РАБОТАЕТ)
    # ------------------------------------------------------------
    def metadata_analysis(self):
        """Анализ метаданных файла"""
        print(Fore.CYAN + "\n[>] АНАЛИЗ МЕТАДАННЫХ" + Style.RESET_ALL)
        file_path = input(Fore.YELLOW + "[>] Путь к файлу: " + Style.RESET_ALL).strip()
        
        if not os.path.exists(file_path):
            print(Fore.RED + "[!] Файл не найден" + Style.RESET_ALL)
            return
        
        # Размер файла
        size = os.path.getsize(file_path)
        print(Fore.GREEN + f"    Размер: {size} байт" + Style.RESET_ALL)
        
        # Дата создания
        mtime = os.path.getmtime(file_path)
        print(Fore.GREEN + f"    Изменен: {datetime.fromtimestamp(mtime)}" + Style.RESET_ALL)
        
        # Проверка на изображение (простой анализ)
        if file_path.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')):
            print(Fore.YELLOW + "    Это изображение. Метаданные через exiftool (если установлен)" + Style.RESET_ALL)
        
        play_success()

    # ------------------------------------------------------------
    # 8. ГЕНЕРАТОР ПАРОЛЕЙ (НОВАЯ РАБОЧАЯ ФУНКЦИЯ)
    # ------------------------------------------------------------
    def password_gen(self):
        """Генерация случайных паролей"""
        import random
        import string
        
        print(Fore.CYAN + "\n[>] ГЕНЕРАТОР ПАРОЛЕЙ" + Style.RESET_ALL)
        length = int(input(Fore.YELLOW + "[>] Длина пароля (12): ") or 12)
        count = int(input(Fore.YELLOW + "[>] Количество (5): ") or 5)
        
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        print(Fore.GREEN + "\nСгенерированные пароли:" + Style.RESET_ALL)
        
        for i in range(count):
            password = ''.join(random.choice(chars) for _ in range(length))
            print(Fore.YELLOW + f"    {i+1}. {password}" + Style.RESET_ALL)
        
        play_success()

    # ------------------------------------------------------------
    # 9. WHOIS (НОВАЯ ФУНКЦИЯ)
    # ------------------------------------------------------------
    def whois_lookup(self):
        """Whois запрос к домену"""
        print(Fore.CYAN + "\n[>] WHOIS ЗАПРОС" + Style.RESET_ALL)
        domain = input(Fore.YELLOW + "[>] Введи домен (example.com): " + Style.RESET_ALL).strip()
        
        if not domain:
            print(Fore.RED + "[!] Домен не введен" + Style.RESET_ALL)
            return
        
        try:
            import whois
            w = whois.whois(domain)
            print(Fore.GREEN + f"\n    Регистратор: {w.registrar}" + Style.RESET_ALL)
            print(Fore.GREEN + f"    Создан: {w.creation_date}" + Style.RESET_ALL)
            print(Fore.GREEN + f"    Истекает: {w.expiration_date}" + Style.RESET_ALL)
            print(Fore.GREEN + f"    Name servers: {w.name_servers}" + Style.RESET_ALL)
        except ImportError:
            print(Fore.RED + "[!] Установи whois: pip install python-whois" + Style.RESET_ALL)
        except Exception as e:
            print(Fore.RED + f"[!] Ошибка: {e}" + Style.RESET_ALL)

# ========== ГЛАВНОЕ МЕНЮ ==========
async def main():
    banner()
    ghost = GhostProtocol()
    
    while True:
        print(Fore.CYAN + "\n" + "═"*60 + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [1] 🕵️  OSINT РАЗВЕДКА" + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [2] 📂 ДОКС ПО БАЗАМ ДАННЫХ" + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [3] 🌐 СКАНЕР ПОРТОВ" + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [4] 💻 ИНФО О СИСТЕМЕ" + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [5] 📶 СКАНЕР WI-FI СЕТЕЙ" + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [6] 🎣 ФИШИНГ-СТРАНИЦА" + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [7] 🖼️  АНАЛИЗ МЕТАДАННЫХ" + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [8] 🔐 ГЕНЕРАТОР ПАРОЛЕЙ" + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [9] 🌐 WHOIS ЗАПРОС" + Style.RESET_ALL)
        print(Fore.MAGENTA + "    [0] ❌ ВЫХОД" + Style.RESET_ALL)
        print(Fore.CYAN + "═"*60 + Style.RESET_ALL)
        
        choice = input(Fore.YELLOW + "\n[>] Выбери опцию: " + Style.RESET_ALL).strip()
        
        if choice == '1':
            query = input(Fore.YELLOW + "[>] Введи никнейм: " + Style.RESET_ALL)
            ghost.osint_search(query)
            input(Fore.CYAN + "\n[>] Нажми Enter..." + Style.RESET_ALL)
        elif choice == '2':
            query = input(Fore.YELLOW + "[>] Введи ник/номер/почту: " + Style.RESET_ALL)
            ghost.classic_dox(query)
            input(Fore.CYAN + "\n[>] Нажми Enter..." + Style.RESET_ALL)
        elif choice == '3':
            ghost.port_scan()
            input(Fore.CYAN + "\n[>] Нажми Enter..." + Style.RESET_ALL)
        elif choice == '4':
            ghost.system_info()
            input(Fore.CYAN + "\n[>] Нажми Enter..." + Style.RESET_ALL)
        elif choice == '5':
            ghost.wifi_scanner()
            input(Fore.CYAN + "\n[>] Нажми Enter..." + Style.RESET_ALL)
        elif choice == '6':
            ghost.phishing_page()
            input(Fore.CYAN + "\n[>] Нажми Enter..." + Style.RESET_ALL)
        elif choice == '7':
            ghost.metadata_analysis()
            input(Fore.CYAN + "\n[>] Нажми Enter..." + Style.RESET_ALL)
        elif choice == '8':
            ghost.password_gen()
            input(Fore.CYAN + "\n[>] Нажми Enter..." + Style.RESET_ALL)
        elif choice == '9':
            ghost.whois_lookup()
            input(Fore.CYAN + "\n[>] Нажми Enter..." + Style.RESET_ALL)
        elif choice == '0':
            print(Fore.RED + "\n[!] Выход. Система завершена." + Style.RESET_ALL)
            sys.exit(0)
        else:
            print(Fore.RED + "[!] Неверный выбор" + Style.RESET_ALL)

if __name__ == "__main__":
    asyncio.run(main())
