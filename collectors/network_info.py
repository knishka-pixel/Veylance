import socket
import psutil


def collect_network_info():
    network_info = []

    for interface, addresses in psutil.net_if_addrs().items():
        for address in addresses:
            if address.family == socket.AF_INET:
                network_info.append({
                    "interface": interface,
                    "ip_address": address.address,
                    "subnet_mask": address.netmask
                })

    return network_info