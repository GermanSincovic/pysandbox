import pytest

from tasks.ports import parse_ports, validate_port


@pytest.mark.parametrize("value, expected", [
    pytest.param("443", 443, id="string"),
    pytest.param(22, 22, id="int"),
    pytest.param(" 80 ", 80, id="spaces"),
    pytest.param("1", 1, id="min"),
    pytest.param(65535, 65535, id="max"),
])
def test_validate_port_valid(value, expected):
    assert validate_port(value) == expected


@pytest.mark.parametrize("value", [
    pytest.param("abc", id="not_number"),
    pytest.param("", id="empty"),
    pytest.param("0", id="zero"),
    pytest.param(65536, id="above_max"),
    pytest.param("-1", id="negative"),
])
def test_validate_port_invalid(value):
    with pytest.raises(ValueError):
        validate_port(value)


@pytest.mark.parametrize("text, expected", [
    pytest.param("443, 22,80, 22", [22, 80, 443], id="duplicates"),
    pytest.param(" 8080 ,abc, 21 ", [21, 8080], id="garbage"),
    pytest.param("", [], id="empty"),
])
def test_parse_ports(text, expected):
    assert parse_ports(text) == expected


# ---------- edge cases found in review ----------

@pytest.mark.parametrize("value", [
    pytest.param(True, id="bool_is_not_a_port"),
    pytest.param(80.5, id="float"),
    pytest.param(80.0, id="float_without_fraction"),
    pytest.param("²", id="unicode_superscript"),
    pytest.param("٢٢", id="arabic_digits"),
    pytest.param(None, id="none"),
])
def test_validate_port_rejects_non_ascii_int_values(value):
    """Only int or a string of ASCII digits is a valid input."""
    with pytest.raises(ValueError):
        validate_port(value)


def test_validate_port_returns_int():
    assert type(validate_port("443")) is int
    assert type(validate_port(443)) is int


@pytest.mark.parametrize("text, expected", [
    pytest.param("22, ²", [22], id="unicode_superscript_skipped"),
    pytest.param("22, ٢٢", [22], id="arabic_digits_skipped"),
    pytest.param("22, 0, 70000, 443", [22, 443], id="out_of_range_skipped"),
])
def test_parse_ports_skips_invalid(text, expected):
    """Everything that is not a valid port (1-65535, ASCII digits) is skipped."""
    assert parse_ports(text) == expected
