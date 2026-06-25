import pytest
from contatore import Contatore

class Test_contatore:
    def setup_method(self):
        self.cont = Contatore()
    def test_incrementa_corretto(self):
        assert self.cont.incrementa(13) == 13
        assert self.cont.incrementa(12) == 25

        with pytest.raises(ValueError, match="Valore negativo"):
            self.cont.incrementa(-1)
    def test_inc(self):
        assert self.cont.incrementa(5) == 5
        

    