from cals import * 
import pytest
# def test_add():
#     assert add(2,3) == 5
#     print("demo on testing....") 
# def test_sub():
#     assert subtract(2,3) == -1
#     print("demo on testing....")     
# def test_div():
#     assert divide(2,3) == 5
#     print("demo on testing....")     
# def test_mul():
#     assert multiply(2,3) == 6
#     print("demo on testing....")             
# @pytest.mark.smoke
# def test_add():
#     assert 2 + 3 == 5


# @pytest.mark.smoke
# def test_sub():
#     assert 10 - 3 == 7


# @pytest.mark.skip(reason="NOT NOW")
# def test_mul():
#     assert 3 * 4 == 12    

# import pytest
# import sys

# @pytest.mark.skipif(
#     sys.platform == "win32",
#     reason="Doesn't run on Windows"
# )
# def test_linux_only():
#     assert True    

# @pytest.mark.xfail
# def test_division():
#     assert 10 / 0 == 5


@pytest.mark.parametrize("a,b,res",[
    (2,3,5),
    (7,7,14),
    (9,8,55)

])
def test_add(a,b,res):
    assert a+b == res