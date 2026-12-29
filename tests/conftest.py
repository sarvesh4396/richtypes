import pytest

from richtypes import RichDict, RichList


@pytest.fixture
def rich_list() -> RichList:
    return RichList(range(1, 12))


@pytest.fixture
def rich_list_empty() -> RichList:
    return RichList()


@pytest.fixture
def rich_dict() -> RichDict:
    return RichDict(
        one=1,
        two=2,
        three=3,
        four=4,
        five=5,
        six=6,
        seven=7,
        eight=8,
        nine=9,
        ten=10,
        eleven=11,
    )


@pytest.fixture
def rich_dict_empty() -> RichDict:
    return RichDict()
