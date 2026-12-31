from ipaddress import IPv6Interface, IPv6Network, IPv6Address
from ipaddress import IPv4Interface, IPv4Network, IPv4Address

from ipmodels import IP

import pytest


class TestIPv4ModelCasesParseItself:

    @pytest.fixture
    def ip_instance(self):
        return IP(value="192.168.1.0/25")

    def test_ip_instance__contains__(self, ip_instance: IP):
        assert (ip_instance in IP(value="0.0.0.0/0")) is True
        assert (ip_instance in IP(value="192.168.0.0/16")) is True
        assert (ip_instance in IP(value="1.0.0.0/8")) is False

    def test_ip_instance_addr(self, ip_instance: IP):
        assert ip_instance.addr == "192.168.1.0/25"

    def test_ip_instance_broadcast(self, ip_instance: IP):
        assert ip_instance.broadcast == "192.168.1.127"

    def test_ip_instance_binary(self, ip_instance: IP):
        assert ip_instance.binary == "11000000101010000000000100000000"
        assert len(ip_instance.binary) == 32

    def test_ip_instance_hex(self, ip_instance: IP):
        assert ip_instance.hex == "0xc0a80100"

    def test_ip_instance_host(self, ip_instance: IP):
        assert ip_instance.host == "192.168.1.0"

    def test_ip_instance_host_prefixlen(self, ip_instance: IP):
        assert ip_instance.host_prefixlen == "192.168.1.0/25"

    def test_ip_instance_integer(self, ip_instance: IP):
        assert ip_instance.integer == 3232235776

    def test_ip_instance_interface(self, ip_instance: IP):
        assert isinstance(ip_instance, IP)

    def test_ip_instance_is_broadcast(self, ip_instance: IP):
        assert ip_instance.is_broadcast is False

    def test_ip_instance_network(self, ip_instance: IP):
        assert ip_instance.network == "192.168.1.0/25"

    def test_ip_instance_network_obj(self, ip_instance: IP):
        assert ip_instance.network_obj == IPv4Network("192.168.1.0/25")

    def test_ip_instance_netmask(self, ip_instance: IP):
        assert ip_instance.netmask == "255.255.255.128"

    def test_ip_instance_obj(self, ip_instance: IP):
        assert ip_instance.obj == IPv4Interface("192.168.1.0/25")


class TestIPv6ModelCasesParseItself:

    @pytest.fixture
    def ip_instance(self):
        return IP(IP(value="dead:beef::1/64"))

    def test_ip_instance__contains__(self, ip_instance: IP):
        assert (ip_instance in IP(value="::0/0")) is True
        assert (ip_instance in IP(value="dead:beef::0/32")) is True
        assert (ip_instance in IP(value="beef::0/8")) is False

    def test_ip_instance_addr(self, ip_instance: IP):
        assert ip_instance.addr == "dead:beef::1/64"

    def test_ip_instance_broadcast(self, ip_instance: IP):
        """IPv6 does not support broadcast addresses"""
        with pytest.raises(NotImplementedError):
            ip_instance.broadcast

    def test_ip_instance_binary(self, ip_instance: IP):
        assert (
            ip_instance.binary
            == "11011110101011011011111011101111000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        )
        assert len(ip_instance.binary) == 128

    def test_ip_instance_hex(self, ip_instance: IP):
        assert ip_instance.hex == "0xdeadbeef000000000000000000000001"

    def test_ip_instance_host(self, ip_instance: IP):
        assert ip_instance.host == "dead:beef::1"

    def test_ip_instance_host_prefixlen(self, ip_instance: IP):
        assert ip_instance.host_prefixlen == "dead:beef::1/64"

    def test_ip_instance_integer(self, ip_instance: IP):
        assert ip_instance.integer == 295990755014133383690938178081940045825

    def test_ip_instance_interface(self, ip_instance: IP):
        assert isinstance(ip_instance, IP)

    def test_ip_instance_network(self, ip_instance: IP):
        assert ip_instance.network == "dead:beef::/64"

    def test_ip_instance_network_obj(self, ip_instance: IP):
        assert ip_instance.network_obj == IPv6Network("dead:beef::0/64")

    def test_ip_instance_netmask(self, ip_instance: IP):
        assert ip_instance.netmask == "ffff:ffff:ffff:ffff::"

    def test_ip_instance_obj(self, ip_instance: IP):
        assert ip_instance.obj == IPv6Interface("dead:beef::1/64")

    def test_ip_instance_prefixlen(self, ip_instance: IP):
        assert ip_instance.prefixlen == 64

    def test_ip_instance_subnet_of(self, ip_instance: IP):
        assert ip_instance.subnet_of("feed::0/64") is False
        assert ip_instance.subnet_of("dead:beef::1/64") is True
        assert ip_instance.subnet_of("dead::0/16") is True

    def test_ip_instance_value(self, ip_instance: IP):
        assert ip_instance.value == "dead:beef::1/64"

    def test_ip_instance_version(self, ip_instance: IP):
        assert ip_instance.version == 6
