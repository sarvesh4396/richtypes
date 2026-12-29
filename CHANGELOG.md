# Changelog

This project follows [Semantic Versioning](https://semver.org).

## 0.1.0

### Breaking changes

- `RichList` takes an iterable, like `list`. Replace `RichList(1, 2, 3)` with `RichList([1, 2, 3])` or `RichList.of(1, 2, 3)`. A call with one iterable, such as `RichList("ab")`, no longer wraps it in a list.
- `where`, `where_not` and `replace_key` return a new object by default. Pass `inplace=True` to modify the original, which was the previous default.
- `RichDict.first_key_or_none` returns the key, not a one-item dict.
- Copies are shallow. `where(..., inplace=False)` and `replace_key(..., inplace=False)` used to deep-copy the contents.
- Python 3.11 or newer is required.

### Added

- `RichList`: `of`, `map`, `partition`, `group_by`, `chunk`, `unique`.
- `RichDict`: `where`, `map_values`, `pick`, `omit`.
- `RichDict` accepts a mapping or key/value pairs, like `dict`.
- Type information for type checkers.

### Fixed

- Slicing, `+`, `*` and `copy` on a `RichList`, and `|` and `copy` on a `RichDict`, keep the rich type.

## 0.0.1

- First release.
