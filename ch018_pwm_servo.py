from machine import Pin, PWM
from time import sleep

SERVO_PIN = 14

# 舵机标准控制频率为 50Hz
servo = PWM(Pin(SERVO_PIN), freq=50)


def set_servo_angle(angle):
    """
    设置舵机转动角度，限制在 0-180 度之间。
    标准舵机：0.5ms 对应 0度，2.5ms 对应 180度，50Hz 周期为 20ms。
    在 ESP32 的 MicroPython 中，duty 范围是 0-1023。
    1. 0.5ms -> (0.5/20) * 1023 ≈ 25
    2. 2.5ms -> (2.5/20) * 1023 ≈ 127
    """
    if angle < 0:
        angle = 0
    elif angle > 180:
        angle = 180

    # 将 0-180 度映射到 25-127 的占空比，修正为 28-130
    # duty = int(25 + (angle / 180) * (127 - 25))
    duty = int(28 + (angle / 180) * (130 - 28))

    # 设置 PWM 占空比
    servo.duty(duty) # type: ignore

# 主循环测试
try:
    # 设置最小角度
    set_servo_angle(0)
    sleep(1)

    # 设置最大角度
    set_servo_angle(180)
    sleep(1)

    # 设置居中
    set_servo_angle(90)
    sleep(1)
except KeyboardInterrupt:
    servo.deinit()
    print("程序已终止，PWM 已关闭。")
