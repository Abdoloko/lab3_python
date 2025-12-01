import pytest
from src.animaux import Chien, Chat, Vache, Robot

def test_chien_parler():
    assert Chien().parler() == "Ouaf !"

def test_chat_parler():
    assert Chat().parler() == "Miaou !"

def test_vache_parler():
    assert Vache().parler() == "Meuh !"

def test_robot_parler():
    assert Robot().parler() == "Bip bip !"
