from machine import UART
import time

# 创建UART对象，通道编号，通常使用 1 或 2（0 通常保留给 REPL）
uart1 = UART(1, baudrate=115200, tx=17, rx=18)

rx_buf = b""
def uart_rx_idle_cb(uart):
    global rx_buf
    if uart.any():
        rx_buf += uart.read()

# uart1.irq(handler=uart_rx_idle_cb, trigger=UART.IRQ_RXIDLE, hard=False) # type: ignore
uart1.irq(handler=uart_rx_idle_cb, trigger=UART.IRQ_RXIDLE) # type: ignore

while True:
    try:
        # 发送数据
        uart1.write("hello, world\n")

        # 检查是否有数据可读
        # while uart1.any():
        #     # 读取数据
        #     data = uart1.read()
        #     print("Received:", data)

        # 打印缓冲区数据
        if rx_buf:
            print("Received:", rx_buf)
            rx_buf = b""

        # 休眠 1s
        time.sleep(1)
    except KeyboardInterrupt:
        print("程序被用户中断，退出循环。")
        break

print("Finished.")
