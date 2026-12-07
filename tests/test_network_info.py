import ipaddress
from collectors.network_info import collect_network_info


def test_return_type():
    result = collect_network_info()
    assert isinstance(result, list)


def test_required_fields():
    for device in collect_network_info():
        assert "interface" in device
        assert "ip_address" in device
        assert "subnet_mask" in device


def test_valid_ipv4():
    for device in collect_network_info():
        ipaddress.IPv4Address(device["ip_address"])


def test_empty_interfaces(monkeypatch):
    monkeypatch.setattr(
        "collectors.network_info.psutil.net_if_addrs",
        lambda: {}
    )
    assert collect_network_info() == []