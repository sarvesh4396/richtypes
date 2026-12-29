# richtypes

[![PyPI](https://img.shields.io/pypi/v/richtypes.svg)](https://pypi.org/project/richtypes/)
[![Python](https://img.shields.io/pypi/pyversions/richtypes.svg)](https://pypi.org/project/richtypes/)
[![CI](https://github.com/sarvesh4396/richtypes/actions/workflows/ci.yml/badge.svg)](https://github.com/sarvesh4396/richtypes/actions/workflows/ci.yml)

Python's `list` and `dict` with the helper methods you keep rewriting. Fully typed, no dependencies.

`RichList` and `RichDict` are subclasses of the built-ins, so they work anywhere a `list` or `dict` does.

```bash
pip install richtypes
```

Requires Python 3.11 or newer.

## RichList

```python
from richtypes import RichList

numbers = RichList([1, 2, 3, 4, 5])  # or RichList.of(1, 2, 3, 4, 5)


def is_even(n):
    return n % 2 == 0


numbers.first  # 1
numbers.where(is_even)  # [2, 4]
numbers.first_where(is_even)  # 2
numbers.map(str)  # ['1', '2', '3', '4', '5']
numbers.partition(is_even)  # ([2, 4], [1, 3, 5])
numbers.chunk(2)  # [[1, 2], [3, 4], [5]]
RichList([3, 1, 3]).unique()  # [3, 1]

RichList(["apple", "avocado", "banana"]).group_by(lambda word: word[0])
# {'a': ['apple', 'avocado'], 'b': ['banana']}
```

| Member | Result |
|---|---|
| `length`, `is_empty`, `is_not_empty` | Size checks |
| `first`, `last` | First or last item; `IndexError` if empty |
| `first_or_none`, `last_or_none` | The same, but `None` if empty |
| `where(func)`, `where_not(func)` | Items that match, or don't |
| `first_where(func)`, `last_where(func)` | First or last match, or `None` |
| `map(func)` | `func` applied to each item |
| `partition(func)` | Two lists: matches and the rest |
| `group_by(func)` | `RichDict` of lists |
| `chunk(size)` | Consecutive lists of up to `size` items |
| `unique(key=None)` | Duplicates removed, order kept |

## RichDict

```python
from richtypes import RichDict

scores = RichDict({"a": 1, "b": 2, "c": 3})  # or RichDict(a=1, b=2, c=3)

scores.first_key  # 'a'
scores.where(lambda k, v: v > 1)  # {'b': 2, 'c': 3}
scores.map_values(lambda v: v * 10)  # {'a': 10, 'b': 20, 'c': 30}
scores.pick("a", "b")  # {'a': 1, 'b': 2}
scores.omit("a")  # {'b': 2, 'c': 3}
scores.replace_key("a", "z")  # {'b': 2, 'c': 3, 'z': 1}
```

| Member | Result |
|---|---|
| `length`, `is_empty`, `is_not_empty` | Size checks |
| `first_key`, `first_value`, `first_item` | First entry; `IndexError` if empty |
| `first_key_or_none` | First key, or `None` if empty |
| `where(func)` | Items where `func(key, value)` is true |
| `map_values(func)` | `func` applied to each value |
| `pick(*keys)`, `omit(*keys)` | Only these keys, or all but these |
| `replace_key(old, new)` | Value moved to a new key |

## Changing in place

Methods return a new object and leave the original alone. `where`, `where_not` and `replace_key` can change it instead:

```python
numbers.where(is_even, inplace=True)  # returns None; numbers is now [2, 4]
```

Upgrading from 0.0.1? See the [breaking changes](https://github.com/sarvesh4396/richtypes/blob/main/CHANGELOG.md).

## Development

```bash
uv sync
uv run ruff check . && uv run ruff format --check . && uv run mypy src && uv run pytest
```

## License

MIT
