
import argparse
import time
import os
from zon_monitor import get_ram_info, get_cpu_info, get_gpu_info, get_os_info

def display_ram():
    ram_info = get_ram_info()
    print("--- RAM Usage ---")
    print(f"Total: {ram_info['total']}")
    print(f"Available: {ram_info['available']}")
    print(f"Used: {ram_info['used']}")
    print(f"Percent: {ram_info['percent']}%")

def display_cpu():
    cpu_info = get_cpu_info()
    print("--- CPU Usage ---")
    print(f"Usage: {cpu_info['percent']}%")
    print(f"Physical Cores: {cpu_info['cores']}")
    print(f"Logical Processors: {cpu_info['logical_processors']}")

def display_gpu():
    gpu_info = get_gpu_info()
    print("--- GPU Usage ---")
    if gpu_info:
        for i, gpu in enumerate(gpu_info):
            print(f"GPU {i}:")
            if 'error' in gpu:
                print(f"  Error: {gpu['error']}")
            else:
                print(f"  Name: {gpu['name']}")
                print(f"  Temperature: {gpu['temperature_celsius']}°C")
                print(f"  GPU Utilization: {gpu['utilization_gpu_percent']:.2f}%")
                print(f"  Memory Utilization: {gpu['utilization_memory_percent']:.2f}%")
                print(f"  Total Memory: {gpu['memory_total']}")
                print(f"  Used Memory: {gpu['memory_used']}")
                print(f"  Free Memory: {gpu['memory_free']}")
    else:
        print("No GPU information available or supported.")

def display_os():
    os_info = get_os_info()
    print("--- OS Information ---")
    print(f"System: {os_info['system']}")
    print(f"Node Name: {os_info['node_name']}")
    print(f"Release: {os_info['release']}")
    print(f"Version: {os_info['version']}")
    print(f"Machine: {os_info['machine']}")

def display_all():
    display_os()
    print("\n")
    display_cpu()
    print("\n")
    display_ram()
    print("\n")
    display_gpu()

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def live_display():
    try:
        while True:
            clear_screen()
            display_all()
            print("\nPress Ctrl+C to stop live monitoring.")
            time.sleep(2) # Update every 2 seconds
    except KeyboardInterrupt:
        print("\nLive monitoring stopped.")

def main():
    parser = argparse.ArgumentParser(description="Zon - Server monitoring tool.")
    parser.add_argument("command", choices=["ram", "cpu", "gpu", "all", "live"], help="Monitoring command to execute.")

    args = parser.parse_args()

    if args.command == "ram":
        display_ram()
    elif args.command == "cpu":
        display_cpu()
    elif args.command == "gpu":
        display_gpu()
    elif args.command == "all":
        display_all()
    elif args.command == "live":
        live_display()

if __name__ == "__main__":
    main()

