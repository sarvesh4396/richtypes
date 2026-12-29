import copy
import pickle

import pytest

from richtypes import RichDict


def test_length(rich_dict, rich_dict_empty):
    assert rich_dict.length == 11
    assert rich_dict_empty.length == 0


def test_is_empty(rich_dict, rich_dict_empty):
    assert rich_dict.is_empty is False
    assert rich_dict_empty.is_empty is True


def test_is_not_empty(rich_dict, rich_dict_empty):
    assert rich_dict.is_not_empty is True
    assert rich_dict_empty.is_not_empty is False


def test_first(rich_dict):
    assert rich_dict.first_item == {"one": 1}
    assert rich_dict.first_key == "one"
    assert rich_dict.first_value == 1


@pytest.mark.parametrize("name", ["first_item", "first_key", "first_value"])
def test_first_raises_when_empty(rich_dict_empty, name):
    with pytest.raises(IndexError):
        getattr(rich_dict_empty, name)


def test_first_key_or_none(rich_dict, rich_dict_empty):
    assert rich_dict.first_key_or_none == "one"
    assert rich_dict_empty.first_key_or_none is None


def test_constructors_match_dict():
    assert RichDict({"a": 1}) == RichDict(a=1) == RichDict([("a", 1)]) == {"a": 1}
    assert RichDict({1: 2}, a=1) == {1: 2, "a": 1}


def test_operations_keep_the_type():
    rich_dict = RichDict(a=1)
    results = [
        rich_dict | {"b": 2},
        {"b": 2} | rich_dict,
        rich_dict.copy(),
        copy.deepcopy(rich_dict),
        pickle.loads(pickle.dumps(rich_dict)),
    ]
    assert all(type(result) is RichDict for result in results)
    assert rich_dict | {"a": 2} == {"a": 2}
    assert {"a": 2} | rich_dict == {"a": 1}
    with pytest.raises(TypeError):
        rich_dict | [("b", 2)]


def test_replace_key():
    rich_dict = RichDict(a=1, b=2)
    assert list(rich_dict.replace_key("a", "c").items()) == [("b", 2), ("c", 1)]
    assert rich_dict == {"a": 1, "b": 2}
    assert rich_dict.replace_key("a", "c", inplace=True) is None
    assert rich_dict == {"b": 2, "c": 1}
    with pytest.raises(KeyError):
        rich_dict.replace_key("missing", "x")


def test_where():
    assert RichDict(a=1, b=2).where(lambda key, value: key == "a" or value > 5) == {"a": 1}


def test_map_values():
    assert RichDict(a=1).map_values(str) == {"a": "1"}


def test_pick_and_omit():
    rich_dict = RichDict(a=1, b=2, c=3)
    assert rich_dict.pick("c", "a", "missing") == {"a": 1, "c": 3}
    assert rich_dict.omit("c", "missing") == {"a": 1, "b": 2}
