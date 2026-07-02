import os
import time
from telethon.sync import TelegramClient
from telethon.tl.functions.account import ReportPeerRequest
from telethon.tl.types import (
    InputReportReasonSpam, InputReportReasonViolence, InputReportReasonPornography,
    InputReportReasonChildAbuse, InputReportReasonCopyright, InputReportReasonIllegalDrugs,
    InputReportReasonFake
)
from termcolor import colored

# API Configuration
API_ID = 25202373
API_HASH = '0c62d65c5bd35041a7228e86e0808060'

if not os.path.exists('sessions'):
    os.makedirs('sessions')

def show_banner():
    os.system('clear')
    files = [f for f in os.listdir('sessions') if f.endswith('.session')]
    account_count = len(files)
    
    print(colored("""
███╗   ███╗███████╗██╗  ██╗███████╗██████╗ ██╗
████╗ ████║██╔════╝██║  ██║██╔════╝██╔══██╗██║
██╔████╔██║█████╗  ███████║█████╗  ██║  ██║██║
██║╚██╔╝██║██╔══╝  ██╔══██║██╔══╝  ██║  ██║██║
██║ ╚═╝ ██║███████╗██║  ██║███████╗██████╔╝██║
██████╗  █████╗ ███╗   ██╗██╗██╗  ██╗
██╔══██╗██╔══██╗████╗  ██║██║╚██╗██╔╝
██████╔╝███████║██╔██╗ ██║██║ ╚███╔╝ 
██╔══██╗██╔══██║██║╚██╗██║██║ ██╔██╗ 
██║  ██║██║  ██║██║ ╚████║██║██╔╝ ██╗
""", "red"))
    print(colored("╔" + "═" * 54 + "╗", "yellow"))
    print(colored("║" + "           >> 18+ CHANNEL REPORT TOOL <<          " + "║", "white"))
    print(colored("╠" + "═" * 54 + "╣", "yellow"))
    print(colored(f"║ Active Accounts    : {str(account_count).ljust(35)}║", "cyan"))
    print(colored("║ Status             : System Online & Secured      ║", "green"))
    print(colored("║ Channel            : t.me/Mehedi_tech_trick       ║", "white"))
    print(colored("║ Author             : Hacker Mehedi Hasan Sanix    ║", "magenta"))
    print(colored("╚" + "═" * 54 + "╝" + "\n", "yellow"))

def add_account():
    name = input("Enter Account Name: ")
    client = TelegramClient(f'sessions/{name}', API_ID, API_HASH)
    client.start()
    print(colored(f"[*] Account '{name}' Logged In.", "green"))
    client.disconnect()

def view_accounts():
    files = [f for f in os.listdir('sessions') if f.endswith('.session')]
    if not files: print(colored("[!] No Accounts Found!", "red"))
    else:
        print(colored("\n[+] Checking Accounts Status...", "yellow"))
        for f in files:
            client = TelegramClient(f'sessions/{f}', API_ID, API_HASH)
            try:
                client.connect()
                if client.is_user_authorized(): print(colored(f"[*] {f.replace('.session','')} : ACTIVE", "green"))
                else: print(colored(f"[!] {f.replace('.session','')} : LOGGED OUT!", "red"))
                client.disconnect()
            except: print(colored(f"[!] {f.replace('.session','')} : ERROR", "red"))
    input("\nPress Enter to return...")

def remove_account():
    files = [f for f in os.listdir('sessions') if f.endswith('.session')]
    if not files: print(colored("[!] No Accounts!", "red")); return
    for i, f in enumerate(files): print(f"{i+1}. {f.replace('.session', '')}")
    idx = int(input("Select number to remove: ")) - 1
    os.remove(f"sessions/{files[idx]}")
    print(colored("[*] Account removed.", "green"))

def clear_all():
    files = [f for f in os.listdir('sessions') if f.endswith('.session')]
    if not files: print(colored("[!] No Accounts!", "red")); return
    confirm = input(colored("[!] Delete all accounts? (y/n): ", "red"))
    if confirm.lower() == 'y':
        for f in files: os.remove(f"sessions/{f}")
        print(colored("[*] All accounts wiped.", "green"))

def start_report():
    files = [f for f in os.listdir('sessions') if f.endswith('.session')]
    if not files: print(colored("[!] No accounts found!", "red")); return
    target = input("Target Username (@username): ")
    print("\nSelect Reason:\n1. Spam\n2. Violence\n3. Pornography\n4. Child Abuse\n5. Copyright\n6. Illegal Drugs\n7. Fake")
    choice = input("Option: ")
    reasons = {'1':InputReportReasonSpam(), '2':InputReportReasonViolence(), '3':InputReportReasonPornography(), 
               '4':InputReportReasonChildAbuse(), '5':InputReportReasonCopyright(), '6':InputReportReasonIllegalDrugs(), 
               '7':InputReportReasonFake()}
    reason = reasons.get(choice, InputReportReasonSpam())
    print(colored("\n[*] Penalty Loop Started... Press Ctrl+C to stop.\n", "red"))
    while True:
        for f in files:
            client = TelegramClient(f'sessions/{f}', API_ID, API_HASH)
            try:
                client.connect()
                if not client.is_user_authorized():
                    print(colored(f"[!] {f.replace('.session','')} is LOGGED OUT! Skipping.", "red"))
                    client.disconnect()
                    continue
                client(ReportPeerRequest(peer=target, reason=reason, message='Reported'))
                print(colored(f"[+] Penalty sent by {f.replace('.session','')}", "green"))
                client.disconnect()
                time.sleep(1)
            except Exception as e: print(colored(f"[!] Error: {e}", "red")); client.disconnect()

while True:
    show_banner()
    print("1. Add Account\n2. Start Penalty Report\n3. View Accounts Status\n4. Remove Account\n5. Wipe All Accounts\n6. Exit")
    choice = input("\nSelect Option: ")
    if choice == '1': add_account()
    elif choice == '2': start_report()
    elif choice == '3': view_accounts()
    elif choice == '4': remove_account()
    elif choice == '5': clear_all()
    elif choice == '6': break
