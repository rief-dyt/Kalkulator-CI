import pytest

from src.subnet_calc import (
    calculate_subnet,
    is_ip_in_network,
    netmask_to_prefix,
    parse_cidr,
    prefix_to_netmask,
    split_network,
)


# ---------- Perhitungan subnet ----------
def test_calculate_subnet_slash24():
    r = calculate_subnet("192.168.1.10/24")
    assert r["network"] == "192.168.1.0"
    assert r["broadcast"] == "192.168.1.255"
    assert r["netmask"] == "255.255.255.0"
    assert r["wildcard"] == "0.0.0.255"
    assert r["first_host"] == "192.168.1.1"
    assert r["last_host"] == "192.168.1.254"
    assert r["usable_hosts"] == 254


def test_calculate_subnet_slash26():
    r = calculate_subnet("10.0.0.70/26")
    assert r["network"] == "10.0.0.64"
    assert r["broadcast"] == "10.0.0.127"
    assert r["usable_hosts"] == 62


def test_calculate_subnet_slash16():
    r = calculate_subnet("172.16.5.9/16")
    assert r["network"] == "172.16.0.0"
    assert r["broadcast"] == "172.16.255.255"
    assert r["usable_hosts"] == 65534


def test_calculate_subnet_slash30():
    assert calculate_subnet("192.168.1.1/30")["usable_hosts"] == 2


def test_calculate_subnet_slash31():
    r = calculate_subnet("192.168.1.0/31")
    assert r["usable_hosts"] == 2
    assert r["first_host"] == "192.168.1.0"
    assert r["last_host"] == "192.168.1.1"


def test_calculate_subnet_slash32():
    r = calculate_subnet("192.168.1.5/32")
    assert r["usable_hosts"] == 1
    assert r["first_host"] == r["last_host"] == "192.168.1.5"


def test_calculate_subnet_netmask_format():
    r = calculate_subnet("192.168.1.10/255.255.255.0")
    assert r["prefix"] == 24


# ---------- Input tidak valid ----------
@pytest.mark.parametrize("bad", [
    "192.168.1.10",        # tanpa prefix
    "192.168.1.10/40",     # prefix > 32
    "999.1.1.1/24",        # IP salah
    "abc/24",
    "",
    "2001:db8::1/64",      # IPv6 tidak didukung
])
def test_parse_cidr_invalid(bad):
    with pytest.raises(ValueError):
        parse_cidr(bad)


def test_parse_cidr_bukan_string():
    with pytest.raises(ValueError):
        parse_cidr(None)


# ---------- Prefix <-> netmask ----------
@pytest.mark.parametrize("prefix, mask", [
    (0, "0.0.0.0"),
    (8, "255.0.0.0"),
    (16, "255.255.0.0"),
    (24, "255.255.255.0"),
    (26, "255.255.255.192"),
    (30, "255.255.255.252"),
    (32, "255.255.255.255"),
])
def test_prefix_netmask_dua_arah(prefix, mask):
    assert prefix_to_netmask(prefix) == mask
    assert netmask_to_prefix(mask) == prefix


@pytest.mark.parametrize("bad", [-1, 33, "24", None, True])
def test_prefix_to_netmask_invalid(bad):
    with pytest.raises(ValueError):
        prefix_to_netmask(bad)


def test_netmask_to_prefix_invalid():
    with pytest.raises(ValueError):
        netmask_to_prefix("255.0.255.0")


# ---------- Keanggotaan jaringan ----------
def test_ip_in_network():
    assert is_ip_in_network("192.168.1.50", "192.168.1.0/24") is True
    assert is_ip_in_network("192.168.2.50", "192.168.1.0/24") is False


def test_ip_in_network_ip_invalid():
    with pytest.raises(ValueError):
        is_ip_in_network("300.1.1.1", "192.168.1.0/24")


# ---------- Pembagian subnet ----------
def test_split_network():
    assert split_network("192.168.1.0/24", 26) == [
        "192.168.1.0/26", "192.168.1.64/26",
        "192.168.1.128/26", "192.168.1.192/26",
    ]


@pytest.mark.parametrize("new_prefix", [24, 20, 33])
def test_split_network_prefix_invalid(new_prefix):
    with pytest.raises(ValueError):
        split_network("192.168.1.0/24", new_prefix)
