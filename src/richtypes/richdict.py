"""A dict with extra query and transformation methods."""

from collections.abc import Callable
from typing import Any, Literal, Self, TypeVar, overload

K = TypeVar("K")
V = TypeVar("V")
U = TypeVar("U")


class RichDict(dict[K, V]):
    """A drop-in `dict` with extra methods. Copies are always shallow."""

    def __or__(self, other: dict[Any, Any], /) -> "RichDict[Any, Any]":
        if not isinstance(other, dict):
            return NotImplemented
        return type(self)({**self, **other})

    def __ror__(self, other: dict[Any, Any], /) -> "RichDict[Any, Any]":
        if not isinstance(other, dict):
            return NotImplemented
        return type(self)({**other, **self})

    def copy(self) -> Self:
        """Return a shallow copy."""
        return type(self)(self)

    @property
    def length(self) -> int:
        """The number of items."""
        return len(self)

    @property
    def is_empty(self) -> bool:
        """True if the dict has no items."""
        return not self

    @property
    def is_not_empty(self) -> bool:
        """True if the dict has at least one item."""
        return bool(self)

    @property
    def first_key(self) -> K:
        """The first key. Raises IndexError if the dict is empty."""
        for key in self:
            return key
        raise IndexError("dict is empty")

    @property
    def first_value(self) -> V:
        """The value of the first key. Raises IndexError if the dict is empty."""
        return self[self.first_key]

    @property
    def first_item(self) -> dict[K, V]:
        """The first item as a one-key dict. Raises IndexError if the dict is empty."""
        return {self.first_key: self.first_value}

    @property
    def first_key_or_none(self) -> K | None:
        """The first key, or None if the dict is empty."""
        return next(iter(self), None)

    @overload
    def replace_key(self, old_key: K, new_key: K, inplace: Literal[False] = False) -> Self: ...
    @overload
    def replace_key(self, old_key: K, new_key: K, inplace: Literal[True]) -> None: ...
    def replace_key(self, old_key: K, new_key: K, inplace: bool = False) -> Self | None:
        """Move the value of `old_key` to `new_key`, overwriting any value already there.

        A key that is new to the dict goes to the end.

        Returns a new dict, or None if `inplace` is true and this dict was modified.

        Raises:
            KeyError: If `old_key` is not in the dict.
        """
        target = self if inplace else self.copy()
        target[new_key] = target.pop(old_key)
        return None if inplace else target

    def where(self, func: Callable[[K, V], object]) -> Self:
        """Return a new dict with the items for which `func(key, value)` is true."""
        return type(self)({key: value for key, value in self.items() if func(key, value)})

    def map_values(self, func: Callable[[V], U]) -> "RichDict[K, U]":
        """Return a new dict with `func` applied to each value."""
        return RichDict({key: func(value) for key, value in self.items()})

    def pick(self, *keys: K) -> Self:
        """Return a new dict with only the given keys. Missing keys are ignored."""
        return type(self)({key: self[key] for key in keys if key in self})

    def omit(self, *keys: K) -> Self:
        """Return a new dict without the given keys. Missing keys are ignored."""
        return type(self)({key: value for key, value in self.items() if key not in keys})
