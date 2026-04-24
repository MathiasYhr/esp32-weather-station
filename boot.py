import network
import secrets
sta_if = network.WLAN(network.WLAN.IF_STA)
ap_if = network.WLAN(network.WLAN.IF_AP)


def connectStation():
    if not sta_if.isconnected():
        print("Connecting")
        sta_if.active(True)
        sta_if.connect(secrets.wifi_name, secrets.wifi_password)
        
        while not sta_if.isconnected():
            pass

    print("network: ", sta_if.ipconfig("addr4"))

connectStation()