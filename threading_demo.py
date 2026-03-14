# Python 多线程

import threading
import time

def worker(name, duration):
    print(f"{name} 开始")
    time.sleep(duration)
    print(f"{name} 完成")

# 创建线程
t1 = threading.Thread(target=worker, args=("线程1", 1))
t2 = threading.Thread(target=worker, args=("线程2", 0.5))

# 启动
t1.start()
t2.start()

# 等待完成
t1.join()
t2.join()

print("所有线程完成")

# 线程安全 - Lock
counter = 0
lock = threading.Lock()

def increment():
    global counter
    for _ in range(100000):
        with lock:
            counter += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start()
t2.start()
t1.join()
t2.join()
print(f"计数器: {counter}")
