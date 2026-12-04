import time

import network

# Wi-Fi配置
WIFI_SSID = "your-wifi-ssid"
WIFI_PWD = "your-password"

# 引脚定义与初始化
I2S_BCLK_PIN = 15
I2S_LRC_PIN = 16
I2S_DIN_PIN = 17


class NetworkHelper:
    """网络连接助手类"""

    @staticmethod
    def wifi_connect(
        ssid: str,
        password: str
    ) -> dict:
        """连接到Wi-Fi网络"""
        # 工作模式STA
        wlan = network.WLAN(network.STA_IF)
        wlan.active(True)
        wlan.scan()

        if not wlan.isconnected():
            # wlan.connect("your-wifi-ssid", "your-password")
            wlan.connect(ssid, password)

        while not wlan.isconnected():
            print("正在连接Wi-Fi...")
            time.sleep(1)

        # 连接成功后，打印网络信息
        print("Wi-Fi连接成功！")

        # 返回网络信息
        return {
            "mac": ":".join("{:02x}".format(b) for b in wlan.config("mac")),
            "ip": wlan.ipconfig("addr4")[0],
            "subnet": wlan.ipconfig("addr4")[1],
            "gateway": wlan.ipconfig("gw4")
        }


# 连接到Wi-Fi网络
network_info = NetworkHelper.wifi_connect(WIFI_SSID, WIFI_PWD)
print(network_info)
