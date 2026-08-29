import socket
from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)

# Основные порты для проверки и их сервисы
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    8080: "HTTP-Proxy"
}

def scan_ports(target_host):
    try:
        target_ip = socket.gethostbyname(target_host)
    except socket.gaierror:
        print(Fore.RED + f"[!] Ошибка: Не удалось резолвить имя {target_host}")
        return

    print(Fore.CYAN + "=" * 50)
    print(Fore.CYAN + f"[*] Сканирование цели: {target_host} ({target_ip})")
    print(Fore.CYAN + f"[*] Время старта: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(Fore.CYAN + "=" * 50 + "\n")

    open_ports = 0

    for port, service in COMMON_PORTS.items():
        # Создаем TCP-сокет
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.0) # Таймаут 1 секунда на порт
        
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(Fore.GREEN + f"[+] Порт {port:<5} ({service}): ОТКРЫТ")
            open_ports += 1
        else:
            print(Fore.RED + f"[-] Порт {port:<5} ({service}): Закрыт")
            
        s.close()

    print("\n" + Fore.YELLOW + f"=== ИТОГИ: Найдено открытых портов: {open_ports}/{len(COMMON_PORTS)} ===")

if __name__ == "__main__":
    target = input("Введите IP или домен для сканирования (например, scanme.nmap.org): ").strip()
    if target:
        scan_ports(target)
    else:
        print("URL не был введен.")