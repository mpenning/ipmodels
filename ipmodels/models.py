from ipaddress import (
    ip_interface,
    IPv4Address,
    IPv6Address,
    IPv4Network,
    IPv6Network,
    IPv4Interface,
    IPv6Interface,
)
from collections.abc import Generator
from typing import Any

from traitlets import HasTraits, Instance, Union, observe, validate
from traitlets import Unicode, Int, Bool

from loguru import logger


class IP(HasTraits):
    # Due to the requirement to support nested objects,
    # IP().value must support any input type...
    value = Union(
        [
            Instance("ipmodels.models.IP"),
            Instance(IPv4Interface),
            Instance(IPv4Network),
            Instance(IPv4Address),
            Instance(IPv6Interface),
            Instance(IPv6Network),
            Instance(IPv6Address),
            Unicode(default_value="", allow_none=False),
        ],
        allow_none=False,
    )

    # Store cached IP() instances in IP()._obj
    _obj = Union(
        [
            Instance("ipmodels.models.IP"),
            Instance(IPv4Interface),
            Instance(IPv6Interface),
        ],
        default_value=None,
        allow_none=False,
    )
    _version = Int()
    debug = Bool(default_value=False)
    allocated = Bool()

    def __init__(self, *args, **kwargs):

        self.debug = bool(kwargs.get("debug"))

        # Populate value here...
        value = None
        if kwargs.get("value"):
            value = kwargs.get("value")
            if self.debug:
                logger.debug(f"Deriving the input IP(value={value}) from kwargs")

        elif len(args) >= 1:
            value = args[0]
            if self.debug:
                logger.debug(f"Deriving the input IP({value}) from args[0]")

        else:
            error = f"Cannot build an IP() instance with args={args} / kwargs={kwargs}"
            logger.error(error)
            raise ValueError(error)

        # Use the value argument calculated above...
        if value:
            super().__init__(value=value)

        else:
            error = f"Cannot build an IP() instance with args={args} / kwargs={kwargs}"
            logger.error(error)
            raise ValueError(error)

    @observe("value")
    def _observe_value(self, change: dict) -> str:
        """
        Build a new IP() instance whenever the value in
        IP(value='foo') changes
        """

        if self.debug:
            logger.info(f"change dict {change}")

        proposed_value_str = str(change["new"])

        # Shortcut cache if the values are the same here...
        if self._obj and self._obj.value == proposed_value_str:
            if self.debug:
                logger.info(
                    f"Using cached values because we matched a value shortcut -> IP('{self.value}')"
                )
            return proposed_value_str

        ########################################################
        # Fall-through to normal IP(value=foo) parsing...
        #
        # Fully parse and cache the object to raise ValueError
        # if this is an invalid IP() instance...
        ########################################################
        self._version = 0  # Reset the version number
        self.value = proposed_value_str
        if not proposed_value_str.isdigit():
            # ingest pure string host / network values...
            self._obj = ip_interface(proposed_value_str)
        else:
            # ingest integer host values...
            self._obj = ip_interface(int(proposed_value_str))
        self._version = self._obj.version

        return proposed_value_str

    @property
    def obj(self) -> IPv4Interface | IPv6Interface:

        # Use the cached value in IP()._obj
        if self._obj and self._version > 0:
            return self._obj

        if self._version == 0:
            if self.version == 4:
                value = self._obj
            else:
                value = self._obj
            return value

        error = f"Unexpected condition IP().value = '{self.value}', IP().version = {self.version}"
        logger.error(error)
        raise ValueError(error)

    @property
    def interface_obj(self) -> IPv4Interface | IPv6Interface:
        return self._obj

    @property
    def intf_obj(self) -> IPv4Interface | IPv6Interface:
        return self._obj

    def subnets(self, new_prefix: int) -> Generator:
        """Return a generator of IP() instances subnetted to the value
        of new_prefix"""

        if new_prefix <= self.prefixlen:
            error = f"Cannot build /{new_prefix} subnets from a /{self.prefixlen} address block"
            logger.error(error)
            raise ValueError(error)

        # return a generator instance of all new subnets...
        all_subnets = self._generate_subnets(new_prefix=new_prefix)
        return all_subnets

    def _generate_subnets(self, new_prefix: int) -> Generator:
        """Seperate the generator from the calling function (IP().subnets())
        so we can check for invalid calling parameters in the calling function
        IP().subnets().
        """
        all_subnets = self.network_obj.subnets(new_prefix=new_prefix)
        for ii in all_subnets:
            yield IP(value=ii)

    @property
    def addr(self) -> str:
        return f"{self.host}/{self.prefixlen}"

    @property
    def addr_obj(self) -> IPv4Address | IPv6Address:
        return self.host_obj

    @property
    def ip(self) -> str:
        return str(self.obj.ip)

    @property
    def binary(self) -> str:
        return f"{self.integer:b}"

    @property
    def hex(self) -> str:
        return hex(self.integer)

    @property
    def integer(self) -> int:
        return int(self.obj)

    @property
    def host(self) -> str:
        return str(self.obj.ip)

    @property
    def host_obj(self) -> str:
        if self.version == 4:
            return IPv4Address(str(self.obj.ip))
        else:
            return IPv6Address(str(self.obj.ip))

    @property
    def host_prefixlen(self) -> str:
        return str(self.obj.ip) + "/" + str(self.prefixlen)

    @property
    def hosts(self) -> Generator:
        for ii in self.network_obj.hosts():
            yield IP(value=ii)

    @property
    def network(self) -> str:
        return str(self.obj.network)

    @property
    def network_obj(self) -> IPv4Network:
        return IPv4Network(self.obj.network)

    @property
    def netmask(self) -> str:
        return str(self.obj.netmask)

    @property
    def network_obj(self) -> IPv4Network | IPv6Network:
        if self.version == 4:
            return IPv4Network(f"{self.network}", strict=True)
        else:
            return IPv6Network(f"{self.network}", strict=True)

    @property
    def prefixlen(self) -> int:
        """Count the contiguous left-most binary bits and return the count"""

        if self.version == 4:
            netmask_int = int(self._obj.netmask)
        else:
            netmask_int = int(self._obj.netmask)

        netmask_left_bits = f"{netmask_int:b}".rstrip("0")
        if "0" in netmask_left_bits:
            error = f"'{netmask}' is an invalid IPv{self.version} netmask"
            logger.error(error)
            raise ValueError(error)
        return len(netmask_left_bits)

    @property
    def is_multicast(self) -> bool:
        return self.host_obj.is_multicast

    @property
    def is_broadcast(self) -> bool:
        if self.version != 4 or self.prefixlen >= 31:
            return False
        return self.ip == self.broadcast

    @property
    def broadcast(self) -> str:
        if self.version == 6:
            error = f"IPv6 does not support broadcast addresses"
            logger.error(error)
            raise NotImplementedError(error)
        return str(self.network_obj.broadcast_address)

    @property
    def version(self) -> int:
        return self._version

    def subnet_of(self, arg: Any) -> bool:
        candidate_parent_network_obj = IP(value=arg).network_obj
        return self.network_obj.subnet_of(candidate_parent_network_obj)

    def __contains__(self, arg: Any) -> bool:
        """Return a boolean for whether the address/subnet in arg is contained in this object"""
        if isinstance(arg, (IPv4Network, IPv4Address, IPv6Network, IPv6Address)):
            value = IP(value=arg)
        elif isinstance(arg, IP):
            value = arg
        else:
            error = f"Cannot compare {type(arg)} to {type(self)}"
            logger.error(error)
            raise ValueError(error)

        return value.network_obj.subnet_of(self.network_obj)

    def __gt__(self, other) -> bool:
        """Handle greater-than operations"""

        self_obj = ip_interface(self.network)
        other_obj = ip_interface(other.network)

        other_prefixlen = getattr(other, "prefixlen")
        self_prefixlen = getattr(self, "prefixlen")
        other_ndec = int(other_obj)
        self_ndec = int(self_obj)
        other_dec = self.integer
        self_dec = other.integer

        # Handle prefixlength differences on the same network...
        if self_ndec == other_ndec and self_prefixlen == other_prefixlen:
            return self_dec > other_dec

        # for the same network, longer prefixlens sort "higher" than shorter prefixlens
        if self_ndec == other_ndec:
            return self_prefixlen > other_prefixlen

        return self_ndec > other_ndec

    def __lt__(self, other) -> bool:
        """Handle less-than operations"""

        self_obj = ip_interface(self.network)
        other_obj = ip_interface(other.network)

        other_prefixlen = getattr(other, "prefixlen")
        self_prefixlen = getattr(self, "prefixlen")
        other_ndec = int(other_obj)
        self_ndec = int(self_obj)
        other_dec = self.integer
        self_dec = other.integer

        # Handle prefixlength differences on the same network...
        if self_ndec == other_ndec and self_prefixlen == other_prefixlen:
            return self_dec < other_dec

        # for the same network, longer prefixlens sort "higher" than shorter prefixlens
        if self_ndec == other_ndec:
            return self_prefixlen < other_prefixlen

        return self_ndec < other_ndec

    def __eq__(self, other) -> bool:
        this_net = self.network
        this_int = self.integer
        this_version = self.version

        if (
            this_net == other.network
            and this_int == other.integer
            and this_version == other.version
        ):
            return True
        return False

    def __iter__(self) -> str:
        """Iterate over hosts in this IP() object"""
        for host in self.hosts:
            yield host

    def __str__(self) -> str:
        return f"{self.host}/{self.prefixlen}"

    def __repr__(self) -> str:
        return f"<IP {self.host}/{self.prefixlen}>"


# foo = IP(addr="dead:beef::1/64")
# foo = IP(addr=IPv4Network("1.1.1.0/25"))
# print(foo.subnets(26))
if False:
    # foo = IP()
    # foo.addr = "1.1.1.1/25"
    print(foo.ip)
    print(foo.host)
    print(foo.obj)
    print(foo.network)
    print(foo.broadcast)
    print(list(foo.hosts))
