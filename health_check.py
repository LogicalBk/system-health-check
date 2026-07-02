import datetime
import shutil
import psutil

# Thresholds (Alert if usage goes above these percentages)
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 85

def check_system_health():
    print(f"--- System Health Check ({datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}) ---")
    
    # 1. Check CPU Usage
    cpu_usage = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu_usage}%")
    if cpu_usage > CPU_THRESHOLD:
        print("⚠️ ALERT: High CPU usage detected!")

    # 2. Check Memory (RAM) Usage
    memory_info = psutil.virtual_memory()
    memory_usage = memory_info.percent
    print(f"Memory Usage: {memory_usage}% ({memory_info.available // (1024**2)} MB available)")
    if memory_usage > MEMORY_THRESHOLD:
        print("⚠️ ALERT: High Memory usage detected!")

    # 3. Check Disk Space Usage
    # '/' works for Mac/Linux; use 'C:\\' if you are on Windows
    disk_info = shutil.disk_usage('/') 
    disk_usage = (disk_info.used / disk_info.total) * 100
    free_disk_gb = disk_info.free // (1024**3)
    print(f"Disk Usage: {disk_usage:.1f}% ({free_disk_gb} GB free)")
    if disk_usage > DISK_THRESHOLD:
        print("⚠️ ALERT: Low Disk space detected!")
        
    print("-" * 50)

if __name__ == "__main__":
    check_system_health()

    