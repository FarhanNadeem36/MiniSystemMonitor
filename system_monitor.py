import psutil
import platform

def system_health():
    print("\n--- System Health ---")
    print(f"CPU Usage: {psutil.cpu_percent()}%")
    print(f"RAM Usage: {psutil.virtual_memory().percent}%")
    print(f"Disk Usage: {psutil.disk_usage('/').percent}%")

def system_info():
    print("\n--- System Info ---")
    print(f"OS: {platform.system()} {platform.release()}")
    print(f"Processor: {platform.processor()}")
    print(f"RAM: {round(psutil.virtual_memory().total / (1024**3), 2)} GB")

def suggestions():
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    print("\n--- Suggestions ---")
    if ram > 80:
        print("⚠️ High RAM usage! Close background apps.")
    if disk > 80:
        print("⚠️ Disk almost full! Clean unnecessary files.")
    if ram < 80 and disk < 80:
        print("✅ System is running efficiently.")

while True:
    print("\n1. System Health\n2. System Info\n3. Suggestions\n4. Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        system_health()
    elif choice == '2':
        system_info()
    elif choice == '3':
        suggestions()
    elif choice == '4':
        break
    else:
        print("Invalid choice!")