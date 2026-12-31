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
from traitlets import Unicode, CInt, Bool

from loguru import logger


class IP(HasTraits):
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
    obj = Union(
        [
            Instance("ipmodels.models.IP"),
            Instance(IPv4Interface),
            Instance(IPv6Interface),
        ],
        allow_none=False,
    )
    allocated = Bool()

    def __init__(self, *args, **kwargs):

        debug = bool(kwargs.get("debug"))

        value = None
        if kwargs.get("value"):
            value = kwargs.get("value")
            if debug:
                logger.debug(f"Deriving the input IP(value={value}) from kwargs")
        elif len(args) >= 1:
            value = args[0]
            if debug:
                logger.debug(f"Deriving the input IP({value}) from args[0]")
        else:
            error = f"Cannot build an IP() instance with args={args} / kwargs={kwargs}"
            logger.error(error)
            raise ValueError(error)

        if value:
            super().__init__(value=value)

        else:
            error = f"Cannot build an IP() instance with args={args} / kwargs={kwargs}"
            logger.error(error)
            raise ValueError(error)

    @observe("value")
    def _observe_value(self, change: dict) -> IPv4Interface | IPv6Interface:
        proposed_value = change["new"]
        if isinstance(
            proposed_value, (str, IPv4Network, IPv4Address, IPv6Network, IPv6Address)
        ):
            try:
                obj = ip_interface(str(proposed_value))
            except Exception as eee:
                error = f"'{proposed_value}' is not a valid IPv4 or IPv6 value"
                logger.error(error)
                raise ValueError(error)
        elif isinstance(proposed_value, (IPv4Interface, IPv6Interface)):
            obj = proposed_value
        elif isinstance(proposed, IP):
            obj = ip_interface(proposed_value.network_obj)
        else:
            error = f"Cannot build IP() instance from {type(proposed)}"
            logger.error(error)
            raise ValueError(error)

        self.obj = obj
        self.value = proposed_value
        return obj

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
        return self.obj._prefixlen

    @property
    def broadcast(self) -> str:
        if self.version == 6:
            error = f"IPv6 does not support broadcast addresses"
            logger.error(error)
            raise NotImplementedError(error)
        return str(self.network_obj.broadcast_address)

    @property
    def version(self) -> int:
        return self.obj.version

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
