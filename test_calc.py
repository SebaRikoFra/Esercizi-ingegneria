import pytest
from calc import Calcolatrice

class Test_Calcolatrice:
    def setup_method(self):
        self.calc = Calcolatrice()
    def test_somma(self):
        assert self.calc.somma(3,4) == 7
        assert self.calc.somma(-1,4) == 3
        assert self.calc.somma(-2,-2) == -4
    def test_sottr(self):
        assert self.calc.sottrazione(5,4) == 1
        assert self.calc.sottrazione(5,-1) == 6
        assert self.calc.sottrazione(-2,-3) == 1
    def test_moltipl(self):
        assert self.calc.moltiplicazione(4,2) == 8
        assert self.calc.moltiplicazione(4,-3) == -12
        assert self.calc.moltiplicazione(-2,-2) == 4
    def test_divisione(self):
        with pytest.raises(ValueError):
            self.calc.divisione(10,0)
        assert self.calc.divisione(4,2) == 2
    
