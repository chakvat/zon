
import psutil
import platform
import GPUtil
from pynvml import * # Import all from pynvml

def get_ram_info():
    mem = psutil.virtual_memory()
    return {
        "total": f"{mem.total / (1024**3):.2f} GB",
        "available": f"{mem.available / (1024**3):.2f} GB",
        "used": f"{mem.used / (1024**3):.2f} GB",
        "percent": mem.percent
    }

def get_cpu_info():
    return {
        "percent": psutil.cpu_percent(interval=1),
        "cores": psutil.cpu_count(logical=False),
        "logical_processors": psutil.cpu_count(logical=True)
    }

def get_os_info():
    return {
        "system": platform.system(),
        "node_name": platform.node(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine()
    }

def get_gpu_info():
    gpu_info = []
    try:
        nvmlInit()
        device_count = nvmlDeviceGetCount()
        for i in range(device_count):
            handle = nvmlDeviceGetHandleByIndex(i)
            name = nvmlDeviceGetName(handle)
            temperature = nvmlDeviceGetTemperature(handle, NVML_TEMP_GPU) # In Celsius
            utilization = nvmlDeviceGetUtilizationRates(handle)
            memory_info = nvmlDeviceGetMemoryInfo(handle)
            gpu_info.append({
                "name": name,
                "temperature_celsius": temperature,
                "utilization_gpu_percent": utilization.gpu,
                "utilization_memory_percent": utilization.memory,
                "memory_total": f"{memory_info.total / (1024**3):.2f} GB",
                "memory_used": f"{memory_info.used / (1024**3):.2f} GB",
                "memory_free": f"{memory_info.free / (1024**3):.2f} GB"
            })
        nvmlShutdown()
    except NVMLError as error:
        # Fallback to GPUtil if pynvml fails or is not available
        try:
            gpus = GPUtil.getGPUs()
            for gpu in gpus:
                gpu_info.append({
                    "name": gpu.name,
                    "temperature_celsius": gpu.temperature,
                    "utilization_gpu_percent": gpu.load * 100,
                    "memory_total": f"{gpu.memoryTotal / 1024:.2f} GB",
                    "memory_used": f"{gpu.memoryUsed / 1024:.2f} GB",
                    "memory_free": f"{gpu.memoryFree / 1024:.2f} GB"
                })
        except Exception as e:
            gpu_info.append({"error": f"Could not retrieve GPU info: {e}"})
    return gpu_info

if __name__ == "__main__":
    print("RAM Info:", get_ram_info())
    print("CPU Info:", get_cpu_info())
    print("OS Info:", get_os_info())
    print("GPU Info:", get_gpu_info())

