import my_lib
import pytest

class TestFindAverage:
    def test_on_correct(self):
        assert my_lib.find_average([1, 2, 3, 4, 5]) == 3.0

    def test_on_str(self):
        with pytest.raises(TypeError):
            my_lib.find_average(['a', 'b', 'c'])
