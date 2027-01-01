# Overview

[![git commits][commit_activity]][commit_activity] [![Version][pypi_image]][pypi_project] [![Downloads][downloads_badge]][clickhouse_link] [![License][mit_license_badge]][mit_license]


[`ipmodels`][ipmodels] Simpler Python network manipulation - Less boilerplate, and a unified IPv4 / IPv6 model.

## Why ipmodels?

In short, less boilerplate and more impact.

[`ipmodels`][ipmodels] provides a convenient, consistent, object-oriented interface for working with IPv4 and IPv6 addresses, interfaces, and networks.

Python's built-in [`ipaddress`][ipaddress] module is an excellent foundation for IP address manipulation. However, applications that work extensively with IP addresses often need to combine several address types, normalize input, extract common properties, iterate over hosts, generate subnets, and perform network membership checks.

[`ipmodels`][ipmodels] makes these operations easier by bringing them together in one reusable `IP()` model.

Instead of writing repetitive address-handling code throughout your application, create an IP object and work with a consistent set of properties and methods.

## Comparison

| Capability |	ipmodels | Python ipaddress |
| :--- | :--- | :--- |
| Unified IPv4 / IPv6 model | Yes |	Separate address, interface, and network classes |
| Accepts existing IP objects |	Yes | Yes, depending on the operation |
| Consistent property access | Yes | Properties vary by object type |
| Convenient host representation | Yes | Yes |
| Integer, binary, and hexadecimal representations | Direct properties | Integer conversion and additional formatting |
| Subnet generation | Returns IP objects | Returns standard network objects |
| Host iteration | Returns IP objects | Returns address objects |
| Subnet relationship checking | Convenient method | Only available on network objects |
| Traitlets-based model | Yes | No |
| Optional debug logging | Yes | No built-in logging |

### Detailed Advantages

#### 1. One IP model for IPv4 and IPv6

With ipaddress, developers work with different classes depending on whether they are handling an address, interface, or network.

ipmodels provides a common IP abstraction.

```python
from ipmodels import IP

# IPv4
ipv4 = IP("192.168.1.10/24")

# IPv6
ipv6 = IP("2001:db8::10/64")

print(ipv4)
print(ipv6)

print(ipv4.version)  # 4
print(ipv6.version)  # 6
```
The same `IP()` interface works for both IP versions.

#### 2. Flexible input handling

IP accepts string representations as well as existing Python ipaddress objects.

```python
from ipaddress import IPv4Network, IPv6Address

from ipmodels import IP

# Parse String input
ipv4_string = IP("192.168.1.10/24")

# Parse an existing IPv4 network object
ipv4_net_obj = IP(IPv4Network("10.10.0.0/16"))

# Parse an existing IPv6 address object
ipv6_net_obj = IP(IPv6Address("2001:db8::1"))

# Parse itself
ipv6_ipmodel = IP(IP("2001:db8::1"))

print(ipv4_string)
print(ipv4_net_obj)
print(ipv6_net_obj)
print(ipv6_ipmodel)
```

This makes it easier to integrate [`ipmodels`][ipmodels] into applications that already use Python's standard library.

#### 3. Convenient access to IP properties

Rather than repeatedly navigating different ipaddress object types, ipmodels exposes commonly needed information through a consistent interface.

```python
from ipmodels import IP

address = IP("192.168.10.25/24")

print(address.ip)           # 192.168.10.25
print(address.host)         # 192.168.10.25
print(address.addr)         # 192.168.10.25/24
print(address.network)      # 192.168.10.0/24
print(address.prefixlen)    # 24
print(address.netmask)      # 255.255.255.0
print(address.broadcast)    # 192.168.10.255
print(address.version)      # 4
```

You can also retrieve the numeric and alternate representations of an IP address:

```python
print(address.integer)  # Integer representation
print(address.binary)   # Binary representation
print(address.hex)      # Hexadecimal representation
```

These properties are especially useful when building network inventory tools, IPAM applications, network automation systems, and configuration management software.

#### 4. Generate subnets using familiar IP objects

Subnetting is a common requirement in network automation.

With ipmodels, subnet generation returns a generator of IP objects, allowing you to continue working with the same interface.

```python
from ipmodels import IP

network = IP("192.168.1.0/24")

for subnet in network.subnets(26):
    print(subnet)
```

The result consists of four /26 subnets.

You can also work with their properties:

```python
for subnet in network.subnets(26):
    print(subnet.network)
    print(subnet.prefixlen)
    print(subnet.broadcast)
```

This avoids having to repeatedly wrap generated network objects when working with the ipmodels abstraction.

#### 5. Iterate over usable host addresses

Need to iterate through the hosts in a network?

`IP().__iter__()` yields the non-broadcast hosts in the network.

```python
from ipmodels import IP

for host in IP("192.168.1.0/29"):
    print(host)
    print(host.ip)
    print(host.version)
```

Because each result is an IP object, you retain access to the same properties and methods used elsewhere in your application.

#### 6. Network membership and containment

Network membership checks are straightforward.

```python
from ipmodels import IP

network = IP("192.168.1.0/24")
host = IP("192.168.1.25/32")

if host in network:
    print("Host belongs to network")
```

You can also check whether one network is a subnet of another:

```python
parent = IP("192.168.0.0/16")
child = IP("192.168.1.0/24")

print(child.subnet_of(parent))  # True
```

This makes network hierarchy and address allocation checks easier to express.

## Installation

Install directly from PyPI:

```bash
pip install ipmodels
```
Requirements:

- Python 3.10 or newer.
- traitlets
- loguru

## Quick start

Here is a compact example demonstrating several of the library's capabilities:

```python
from ipmodels import IP

# Define an IPv4 network
network = IP("10.10.0.0/24")

# Display network information
print(f"Network:    {network.network}")
print(f"Prefix:     /{network.prefixlen}")
print(f"Netmask:    {network.netmask}")
print(f"Broadcast:  {network.broadcast}")

# Generate smaller subnets
print("\nSubnets:")
for subnet in network.subnets(26):
    print(f"  {subnet.network}")

# Examine hosts
print("\nHosts:")
for host in network.hosts:
    print(f"  {host.ip}")

# Check network membership
candidate = IP("10.10.0.25/32")

print(
    f"\nIs {candidate.ip} in {network.network}? "
    f"{candidate in network}"
)
```

## ipmodels versus ipaddress: Which should you use?

Both libraries have their place.

Use Python's [`ipaddress`][ipaddress] when:

- You want a dependency-free solution using Python's standard library.
- You need the full range of standard IP address and network functionality.
- You prefer working directly with the separate address, interface, and network classes.
- You need functionality that ipmodels does not currently expose.

Use [`ipmodels`][ipmodels] when:

- You want one consistent abstraction for IPv4 and IPv6.
- You frequently manipulate IP addresses and networks throughout your application.
- You want convenient access to common IP properties.
- You frequently generate subnets and iterate over hosts.
- You prefer working with a consistent set of IP objects rather than switching between multiple standard-library object types.
- You want Traitlets-based model validation and optional debug logging.

The important distinction: ipmodels complements Python's ipaddress module. It uses the standard library's IP functionality internally while providing a more convenient programming interface.

## Dependencies and implementation

[`ipmodels`][ipmodels] is built on established Python components:

- [`ipaddress`][ipaddress] — Python's standard IP address and network implementation.
- [`traitlets`][traitlets] — Typed attributes, validation, and model-oriented programming.
- [`loguru`][loguru] — Logging and optional debugging support.

The library is designed to remain lightweight and focused on simplifying everyday IPv4 and IPv6 manipulation.

## Development

### Clone the repository:

```bash
git clone https://github.com/mpenning/ipmodels.git
cd ipmodels
```

### Install development dependencies:

```bash
pip install -e ".[dev]"
```

### Run the test suite:

```bash
pytest
```

## License

[`ipmodels`][ipmodels] is distributed under the [MIT License][mit_license]. See `LICENSE` for details.

Project links:

- [Source code][source_code]
- Issues and feature requests: https://github.com/mpenning/ipmodels/issues
- [Python Package Index][pypi]


  [ipmodels]: https://github.com/mpenning/ipmodels
  [pypi]: https://pypi.org/project/ipmodels/
  [source_code]: https://github.com/mpenning/ipmodels
  [mit_license]: https://mit-license.org/
  [ipaddress]: https://github.com/python/cpython/blob/main/Lib/ipaddress.py
  [traitlets]: https://github.com/ipython/traitlets
  [loguru]: https://github.com/delgan/loguru
  [commit_activity]: https://img.shields.io/github/commit-activity/m/mpenning/ipmodels
  [pypi_image]: https://img.shields.io/pypi/v/ipmodels.svg
  [pypi_project]: https://pypi.python.org/pypi/ipmodels/
  [downloads_badge]: https://pepy.tech/badge/ipmodels
  [clickhouse_link]: https://clickpy.clickhouse.com/dashboard/ipmodels
  [mit_license_badge]: https://img.shields.io/badge/license-MIT-blue
