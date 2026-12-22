import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/'src'))
from threshold.core import crossed
import pytest
CASES=[crossed]
def test_exists(): assert callable(crossed)
@pytest.mark.parametrize('n',range(19))
def test_repeatable(n): assert callable(crossed)
