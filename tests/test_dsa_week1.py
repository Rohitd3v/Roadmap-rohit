import pytest
from dsa.arrays_hashing import (
    contains_duplicate, is_anagram, two_sum, group_anagrams, top_k_frequent,
    Codec, product_except_self, is_valid_sudoku, longest_consecutive
)

def test_contains_duplicate():
    assert contains_duplicate([1,2,3,1]) == True
    assert contains_duplicate([1,2,3,4]) == False

def test_is_anagram():
    assert is_anagram("anagram", "nagaram") == True
    assert is_anagram("rat", "car") == False

def test_two_sum():
    assert two_sum([2,7,11,15], 9) == [0,1]
    assert two_sum([3,2,4], 6) == [1,2]

def test_group_anagrams():
    input_strs = ["eat","tea","tan","ate","nat","bat"]
    output = group_anagrams(input_strs)
    assert len(output) == 3
    # Check if "bat" is in its own list
    assert any(set(x) == {"bat"} for x in output)

def test_top_k_frequent():
    assert set(top_k_frequent([1,1,1,2,2,3], 2)) == {1, 2}
    assert set(top_k_frequent([1], 1)) == {1}

def test_encode_decode():
    codec = Codec()
    strs = ["lint","code","love","you"]
    assert codec.decode(codec.encode(strs)) == strs

def test_product_except_self():
    assert product_except_self([1,2,3,4]) == [24,12,8,6]
    assert product_except_self([-1,1,0,-3,3]) == [0,0,9,0,0]

def test_is_valid_sudoku():
    board = [["5","3",".",".","7",".",".",".","."],
             ["6",".",".","1","9","5",".",".","."],
             [".","9","8",".",".",".",".","6","."],
             ["8",".",".",".","6",".",".",".","3"],
             ["4",".",".","8",".","3",".",".","1"],
             ["7",".",".",".","2",".",".",".","6"],
             [".","6",".",".",".",".","2","8","."],
             [".",".",".","4","1","9",".",".","5"],
             [".",".",".",".","8",".",".","7","9"]]
    assert is_valid_sudoku(board) == True

def test_longest_consecutive():
    assert longest_consecutive([100,4,200,1,3,2]) == 4
    assert longest_consecutive([0,3,7,2,5,8,4,6,0,1]) == 9
