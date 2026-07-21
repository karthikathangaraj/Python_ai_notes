from calculator import Calculator
import pytest
@pytest.fixture
def calc():
    return Calculator()

@pytest.fixture
def myfile():
    print("Opening file")

    f = open("demo.txt", "a")

    yield f

    print("Closing file")
    f.close()


def test_add(calc):
    #calc = Calculator()      # Repeated
    assert calc.add(2, 3) == 5

def test_sub(calc):
    #calc = Calculator()      # Repeated
    assert calc.sub(5, 2) == 3

def test_file(myfile):
    myfile.write("Hello")   


# test_tmp.py

def test_temp_file(tmp_path):

    file = tmp_path / "sample.txt"

    file.write_text("Hello Pytest")

    assert file.read_text() == "Hello Pytest"

def greet():
    print("Welcome to Pytesting")    

def test_greet(capsys):

    greet()

    captured = capsys.readouterr()

    assert captured.out == "Welcome to Pytest\n"    