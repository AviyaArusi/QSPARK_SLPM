import pytest
from monitor.collectors import cpu_percent, ram_percent

def test_cpu_ram_non_negative():
    assert 0.0 <= cpu_percent() <= 100.0
    assert 0.0 <= ram_percent() <= 100.0

