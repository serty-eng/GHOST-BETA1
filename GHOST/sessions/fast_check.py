import os
import asyncio
from telethon import TelegramClient

API_ID = 2040
API_HASH = 'b18441a1ff607e10a989891a5462e627'

async def check_session(session_path):
    try:
        client = TelegramClient(session_path.replace('.session', ''), API_ID, API_HASH)
        await client.connect()
        await client.disconnect()
        print(f"[+] {session_path} - жива")
        return True
    except Exception as e:
        print(f"[-] {session_path} - мертва ({str(e)[:50]})")
        return False

async def main():
    # Берём все .session файлы в текущей папке
    sessions = [f for f in os.listdir('.') if f.endswith('.session')]
    print(f"[+] Найдено сессий: {len(sessions)}\n")
    
    if len(sessions) == 0:
        print("[-] Нет сессий. Проверь папку.")
        return
    
    tasks = [check_session(s) for s in sessions]
    results = await asyncio.gather(*tasks)
    
    alive = sum(results)
    print(f"\n[+] ИТОГО: {alive} живых из {len(sessions)}")

asyncio.run(main())