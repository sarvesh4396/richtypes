import copy
import pickle

import pytest

from richtypes import RichDict, RichList


def is_even(num):
    return num % 2 == 0


def test_length(rich_list, rich_list_empty):
    assert rich_list.length == 11
    assert rich_list_empty.length == 0


def test_is_empty(rich_list, rich_list_empty):
    assert rich_list.is_empty is False
    assert rich_list_empty.is_empty is True


def test_is_not_empty(rich_list, rich_list_empty):
    assert rich_list.is_not_empty is True
    assert rich_list_empty.is_not_empty is False


def test_first(rich_list, rich_list_empty):
    assert rich_list.first == 1
    with pytest.raises(IndexError):
        _ = rich_list_empty.first


def test_first_or_none(rich_list, rich_list_empty):
    assert rich_list.first_or_none == 1
    assert rich_list_empty.first_or_none is None


def test_last(rich_list, rich_list_empty):
    assert rich_list.last == 11
    with pytest.raises(IndexError):
        _ = rich_list_empty.last


def test_last_or_none(rich_list, rich_list_empty):
    assert rich_list.last_or_none == 11
    assert rich_list_empty.last_or_none is None


def test_where(rich_list):
    assert rich_list.where(is_even) == [2, 4, 6, 8, 10]
    assert rich_list.length == 11
    assert rich_list.where(is_even, inplace=True) is None
    assert rich_list == [2, 4, 6, 8, 10]


def test_where_not(rich_list):
    assert rich_list.where_not(is_even) == [1, 3, 5, 7, 9, 11]
    assert rich_list != [1, 3, 5, 7, 9, 11]
    assert rich_list.where_not(is_even, inplace=True) is None
    assert rich_list == [1, 3, 5, 7, 9, 11]


def test_first_where(rich_list):
    assert rich_list.first_where(is_even) == 2


def test_last_where(rich_list):
    assert rich_list.last_where(is_even) == 10


def test_constructors_match_list():
    assert RichList([1, 2]) == [1, 2]
    assert RichList("ab") == ["a", "b"]
    assert RichList.of(1, 2) == [1, 2]
    with pytest.raises(TypeError):
        RichList(1, 2)


def test_operations_keep_the_type(rich_list):
    results = [
        rich_list[:2],
        rich_list + [1],
        rich_list * 2,
        2 * rich_list,
        rich_list.copy(),
        copy.deepcopy(rich_list),
        pickle.loads(pickle.dumps(rich_list)),
        rich_list.where(is_even),
    ]
    assert all(type(result) is RichList for result in results)
    with pytest.raises(TypeError):
        rich_list + (1,)


def test_where_does_not_copy_items():
    item = object()
    assert RichList([item]).where(lambda _: True)[0] is item


def test_where_without_match(rich_list):
    assert rich_list.first_where(lambda n: n > 99) is None
    assert rich_list.last_where(lambda n: n > 99) is None


def test_map():
    assert RichList([1, 2]).map(str) == ["1", "2"]


def test_partition():
    assert RichList([1, 2, 3]).partition(is_even) == ([2], [1, 3])


def test_group_by():
    groups = RichList([1, 2, 3]).group_by(is_even)
    assert type(groups) is RichDict
    assert groups == {False: [1, 3], True: [2]}


def test_chunk():
    assert RichList([1, 2, 3]).chunk(2) == [[1, 2], [3]]
    assert RichList().chunk(2) == []
    with pytest.raises(ValueError):
        RichList([1]).chunk(0)


def test_unique():
    assert RichList([3, 1, 3, 2, 1]).unique() == [3, 1, 2]
    assert RichList([[1], [1], [2]]).unique(key=tuple) == [[1], [2]]
