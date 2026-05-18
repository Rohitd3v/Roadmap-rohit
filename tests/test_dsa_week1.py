import pytest
from dsa.arrays_hashing import contains_duplicate, is_anagram, two_sum, group_anagrams, top_k_frequent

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
