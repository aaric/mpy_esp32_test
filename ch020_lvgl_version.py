import gc
import sys

import esp  # type: ignore
import lvgl as lv  # type: ignore
import micropython

# MicroPython版本
mp_ver = sys.implementation.version
print(f"MicroPython: {mp_ver[0]}.{mp_ver[1]}.{mp_ver[2]}")

# LVGL版本
lv_ver = f"{lv.version_major()}.{lv.version_minor()}.{lv.version_patch()}"
print(f"LVGL: {lv_ver}")

# Flash大小
flash_mb = esp.flash_size() / 1024 / 1024
print(f"Flash size: {flash_mb:.2f} MB")

# 堆总内存
heap_total = (gc.mem_alloc() + gc.mem_free()) / 1024 / 1024
print(f"Heap total: {heap_total:.2f} MB")

# 内存详情
micropython.mem_info()
