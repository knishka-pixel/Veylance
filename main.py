from collectors.network_info import collect_network_info


def main():
    print("=" * 50)
    print("VEYLANCE - Network Intelligence Platform")
    print("=" * 50)

    devices = collect_network_info()

    for device in devices:
        print(f"Interface: {device['interface']}")
        print(f"IP Address: {device['ip_address']}")
        print(f"Subnet Mask: {device['subnet_mask']}")
        print("-" * 50)


if __name__ == "__main__":
    main()