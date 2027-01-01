from ipaddress import IPv4Interface, IPv4Network, IPv4Address

from ipmodels import IP

import pytest


class TestIPv4ModelCasesKwargInvalidStr01:

    def test_invalid_ip_str(self):
        """Test that invalid strings are rejected with a ValueError"""
        with pytest.raises(ValueError):
            IP(value="999.999.999.0/25")


class TestIPv4ModelCasesKwargInvalidStr02:

    def test_invalid_ip_str(self):
        """Test that invalid integer strings are rejected with a ValueError"""
        with pytest.raises(ValueError):
            IP(value="323223577z7")


class TestIPv4ModelCasesArithmatic01:

    @pytest.fixture
    def ip_instance_mcast(self):
        return IP(value="238.12.1.1/24")

    @pytest.fixture
    def ip_instance_ucast01(self):
        return IP(value="1.1.1.1/24")

    @pytest.fixture
    def ip_instance_ucast02(self):
        return IP(value="1.1.2.1/24")

    def test_ip_instance_equal01(self, ip_instance_ucast01: IP):
        assert ip_instance_ucast01 == ip_instance_ucast01

    def test_ip_instance_equal02(
        self, ip_instance_ucast01: IP, ip_instance_ucast02: IP
    ):
        assert ip_instance_ucast01 != ip_instance_ucast02

    def test_ip_instance_equal03(self, ip_instance_mcast: IP):
        assert ip_instance_mcast == ip_instance_mcast

    def test_ip_instance_equal04(self, ip_instance_ucast01: IP, ip_instance_mcast: IP):
        assert ip_instance_ucast01 != ip_instance_mcast

    def test_ip_instance_gt01(self, ip_instance_ucast01: IP, ip_instance_ucast02: IP):
        assert ip_instance_ucast02 > ip_instance_ucast01

    def test_ip_instance_gt02(self, ip_instance_ucast01: IP, ip_instance_mcast: IP):
        assert ip_instance_mcast > ip_instance_ucast01

    def test_ip_instance_lt01(self, ip_instance_ucast01: IP, ip_instance_ucast02: IP):
        assert ip_instance_ucast01 < ip_instance_ucast02

    def test_ip_instance_lt02(self, ip_instance_ucast01: IP, ip_instance_mcast: IP):
        assert ip_instance_ucast01 < ip_instance_mcast


class TestIPv4ModelCasesKwargInt01:

    @pytest.fixture
    def ip_instance(self):
        return IP(value="3232235777")

    def test_ip_instance_addr(self, ip_instance: IP):
        assert ip_instance.addr == "192.168.1.1/32"


class TestIPv4ModelCasesKwargStr01:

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

    def test_ip_instance_prefixlen(self, ip_instance: IP):
        assert ip_instance.prefixlen == 25

    def test_ip_instance_subnet_of(self, ip_instance: IP):
        assert ip_instance.subnet_of("192.168.1.0/32") is False
        assert ip_instance.subnet_of("192.168.1.0/24") is True
        assert ip_instance.subnet_of("192.168.0.0/16") is True

    def test_ip_instance_value(self, ip_instance: IP):
        assert ip_instance.value == "192.168.1.0/25"

    def test_ip_instance_version(self, ip_instance: IP):
        assert ip_instance.version == 4

    def test_ip_instance_equality(self, ip_instance: IP):
        assert ip_instance == IP("192.168.1.0/25")

    def test_ip_instance_host_iteration(self, ip_instance: IP):
        for host in ip_instance.hosts:
            assert isinstance(host, IP)
        assert host == IP("192.168.1.126/32")


class TestIPv4ModelCasesKwargStr02:

    @pytest.fixture
    def ip_instance(self):
        return IP(value="192.168.1.255/24")

    def test_ip_instance_is_broadcast(self, ip_instance: IP):
        assert ip_instance.is_broadcast is True

    def test_ip_instance_is_multicast(self, ip_instance: IP):
        assert ip_instance.is_multicast is False


class TestIPv4ModelCasesKwargStr03:

    @pytest.fixture
    def ip_instance(self):
        return IP(value="224.0.0.255")

    def test_ip_instance_is_broadcast(self, ip_instance: IP):
        assert ip_instance.is_broadcast is False

    def test_ip_instance_is_multicast(self, ip_instance: IP):
        assert ip_instance.is_multicast is True


class TestIPv4ModelCasesKwargIPv4Str02:
    """Test forming an IP() instance with string address and netmask"""

    @pytest.fixture
    def ip_instance(self):
        return IP(value=IPv4Network("192.168.1.0/255.255.255.128"))

    def test_ip_instance_addr(self, ip_instance: IP):
        assert ip_instance.addr == "192.168.1.0/25"

    def test_ip_instance_obj(self, ip_instance: IP):
        assert ip_instance.obj == IPv4Interface("192.168.1.0/25")


class TestIPv4ModelCasesKwargIPv4Str03:
    """Test forming an IP() instance with string address and netmask"""

    @pytest.fixture
    def ip_instance(self):
        return IP(value="192.168.1.1/255.255.255.128")

    def test_ip_instance_addr(self, ip_instance: IP):
        assert ip_instance.addr == "192.168.1.1/25"

    def test_ip_instance_binary(self, ip_instance: IP):
        assert ip_instance.binary == "11000000101010000000000100000001"
        assert len(ip_instance.binary) == 32

    def test_ip_instance_hex(self, ip_instance: IP):
        assert ip_instance.hex == "0xc0a80101"

    def test_ip_instance_host(self, ip_instance: IP):
        assert ip_instance.host == "192.168.1.1"

    def test_ip_instance_host_prefixlen(self, ip_instance: IP):
        assert ip_instance.host_prefixlen == "192.168.1.1/25"

    def test_ip_instance_integer(self, ip_instance: IP):
        assert ip_instance.integer == 3232235777

    def test_ip_instance_network(self, ip_instance: IP):
        assert ip_instance.network == "192.168.1.0/25"

    def test_ip_instance_network_obj(self, ip_instance: IP):
        assert ip_instance.network_obj == IPv4Network("192.168.1.0/25")

    def test_ip_instance_obj(self, ip_instance: IP):
        assert ip_instance.obj == IPv4Interface("192.168.1.1/25")


class TestIPv4ModelCasesKwargIPv4Network01:
    """Test forming an IP() instance with IPv4Network address and prefixlen"""

    @pytest.fixture
    def ip_instance(self):
        return IP(value=IPv4Network("192.168.1.0/25"))

    def test_ip_instance_addr(self, ip_instance: IP):
        assert ip_instance.addr == "192.168.1.0/25"

    def test_ip_instance_interface(self, ip_instance: IP):
        assert isinstance(ip_instance, IP)

    def test_ip_instance_obj(self, ip_instance: IP):
        assert ip_instance.obj == IPv4Interface("192.168.1.0/25")


class TestIPv4ModelCasesKwargIPv4Network02:
    """Test forming an IP() instance with IPv4Network address and netmask"""

    @pytest.fixture
    def ip_instance(self):
        return IP(value=IPv4Network("192.168.1.0/255.255.255.128"))

    def test_ip_instance_addr(self, ip_instance: IP):
        assert ip_instance.addr == "192.168.1.0/25"

    def test_ip_instance_interface(self, ip_instance: IP):
        assert isinstance(ip_instance, IP)

    def test_ip_instance_obj(self, ip_instance: IP):
        assert ip_instance.obj == IPv4Interface("192.168.1.0/25")


class TestIPv4ModelCasesKwargIPv4Address01:

    @pytest.fixture
    def ip_instance(self):
        return IP(value=IPv4Address("192.168.1.0"))

    def test_ip_instance_addr(self, ip_instance: IP):
        assert ip_instance.addr == "192.168.1.0/32"

    def test_ip_instance_interface(self, ip_instance: IP):
        assert isinstance(ip_instance, IP)

    def test_ip_instance_obj(self, ip_instance: IP):
        assert ip_instance.obj == IPv4Interface("192.168.1.0/32")

    def test_ip_instance_value(self, ip_instance: IP):
        assert ip_instance.value == "192.168.1.0"


class TestIPv4ModelCasesArg01:

    @pytest.fixture
    def ip_instance(self):
        return IP("192.168.1.0/25")

    def test_ip_instance__contains__(self, ip_instance: IP):
        assert (ip_instance in IP("0.0.0.0/0")) is True
        assert (ip_instance in IP("192.168.0.0/16")) is True
        assert (ip_instance in IP("1.0.0.0/8")) is False

    def test_ip_instance_addr(self, ip_instance: IP):
        assert ip_instance.addr == "192.168.1.0/25"

    def test_ip_instance_broadcast(self, ip_instance: IP):
        assert ip_instance.broadcast == "192.168.1.127"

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

    def test_ip_instance_network(self, ip_instance: IP):
        assert ip_instance.network == "192.168.1.0/25"

    def test_ip_instance_network_obj(self, ip_instance: IP):
        assert ip_instance.network_obj == IPv4Network("192.168.1.0/25")

    def test_ip_instance_netmask(self, ip_instance: IP):
        assert ip_instance.netmask == "255.255.255.128"

    def test_ip_instance_obj(self, ip_instance: IP):
        assert ip_instance.obj == IPv4Interface("192.168.1.0/25")

    def test_ip_instance_prefixlen(self, ip_instance: IP):
        assert ip_instance.prefixlen == 25

    def test_ip_instance_subnet_of(self, ip_instance: IP):
        assert ip_instance.subnet_of("192.168.1.0/32") is False
        assert ip_instance.subnet_of("192.168.1.0/24") is True
        assert ip_instance.subnet_of("192.168.0.0/16") is True

    def test_ip_instance_value(self, ip_instance: IP):
        assert ip_instance.value == "192.168.1.0/25"

    def test_ip_instance_version(self, ip_instance: IP):
        assert ip_instance.version == 4
