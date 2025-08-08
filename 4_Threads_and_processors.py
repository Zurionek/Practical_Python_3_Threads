import os
import psutil
from cpuinfo import get_cpu_info

#Processor information
cpu_info = get_cpu_info()
print("Processor running in this machine:", cpu_info.get('brand_raw','Not able to get processor name'))

#Amount of cores
logical_cores = os.cpu_count()
physical_cores = psutil.cpu_count(logical=False)
print("Physicall cores:", physical_cores)
print("Logical cores (threads):", logical_cores)

print(f"You can run up to {logical_cores} threads.")