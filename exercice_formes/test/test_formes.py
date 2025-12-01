import math
from src.formes import Cercle, Rectangle, Triangle

def test_cercle():
    assert abs(Cercle(3).aire() - math.pi * 9) < 1e-6

def test_rectangle():
    assert Rectangle(4, 5).aire() == 20

def test_triangle():
    assert Triangle(6, 2).aire() == 6
