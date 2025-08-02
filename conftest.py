# conftest.py
import pytest

@pytest.fixture(autouse=True)
def no_op():
    # placeholder for future global setup
    pass
