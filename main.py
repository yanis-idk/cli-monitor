import psutil
import datetime
import time
import os



while True :
    os.system("cls")
    boot_time = psutil.boot_time() 
    uptime_seconds = time.time() - boot_time  
    uptime = str(datetime.timedelta(seconds=int(uptime_seconds))) 
    cpu = psutil.cpu_percent()
    storage = psutil.disk_usage("/").percent
    ram = psutil.virtual_memory().percent
    ram_value = (int(ram)*16)/100
    storage_value = (int(storage)*476)/100
    t = time.time() 
    print("===============================")
    print("CLI SYSTEM MONITOR")
    print("===============================")
    print(f"cpu usage: {cpu}%")
    print(f"disk usage: {storage}%  ({storage_value}/476GB)")
    print(f"ram usage: {ram}%  ({ram_value}/16GB)")
    print(f"uptime: {uptime}")
    print("===============================")
    time.sleep(3.0)
