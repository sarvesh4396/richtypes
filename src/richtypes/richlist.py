"""A list with extra query and transformation methods."""

from collections.abc import Callable, Hashable
from typing import Any, Literal, Self, SupportsIndex, TypeVar, overload

from .richdict import RichDict

T = TypeVar("T")
U = TypeVar("U")
K = TypeVar("K", bound=Hashable)


class RichList(list[T]):
    """A drop-in `list` with extra methods. Copies are always shallow."""

    @classmethod
    def of(cls, *items: T) -> Self:
        """Create a list from the given items: `RichList.of(1, 2, 3)`."""
        return cls(items)

    @overload
    def __getitem__(self, index: SupportsIndex, /) -> T: ...
    @overload
    def __getitem__(self, index: slice, /) -> Self: ...
    def __getitem__(self, index: SupportsIndex | slice, /) -> T | Self:
        if isinstance(index, slice):
            return type(self)(super().__getitem__(index))
        return super().__getitem__(index)

    def __add__(self, other: list[Any], /) -> "RichList[Any]":
        if not isinstance(other, list):
            return NotImplemented
        return type(self)(super().__add__(other))

    def __mul__(self, count: SupportsIndex, /) -> Self:
        return type(self)(super().__mul__(count))

    __rmul__ = __mul__

    def copy(self) -> Self:
        """Return a shallow copy."""
        return type(self)(self)

    @property
    def length(self) -> int:
        """The number of items."""
        return len(self)

    @property
    def is_empty(self) -> bool:
        """True if the list has no items."""
        return not self

    @property
    def is_not_empty(self) -> bool:
        """True if the list has at least one item."""
        return bool(self)

    @property
    def first(self) -> T:
        """The first item. Raises IndexError if the list is empty."""
        return self[0]

    @property
    def first_or_none(self) -> T | None:
        """The first item, or None if the list is empty."""
        return self[0] if self else None

    @property
    def last(self) -> T:
        """The last item. Raises IndexError if the list is empty."""
        return self[-1]

    @property
    def last_or_none(self) -> T | None:
        """The last item, or None if the list is empty."""
        return self[-1] if self else None

    @overload
    def where(self, func: Callable[[T], object], inplace: Literal[False] = False) -> Self: ...
    @overload
    def where(self, func: Callable[[T], object], inplace: Literal[True]) -> None: ...
    def where(self, func: Callable[[T], object], inplace: bool = False) -> Self | None:
        """Keep the items for which `func` is true.

        Returns a new list, or None if `inplace` is true and this list was modified.
        """
        kept = [item for item in self if func(item)]
        if inplace:
            self[:] = kept
            return None
        return type(self)(kept)

    @overload
    def where_not(self, func: Callable[[T], object], inplace: Literal[False] = False) -> Self: ...
    @overload
    def where_not(self, func: Callable[[T], object], inplace: Literal[True]) -> None: ...
    def where_not(self, func: Callable[[T], object], inplace: bool = False) -> Self | None:
        """Keep the items for which `func` is false.

        Returns a new list, or None if `inplace` is true and this list was modified.
        """
        kept = [item for item in self if not func(item)]
        if inplace:
            self[:] = kept
            return None
        return type(self)(kept)

    def first_where(self, func: Callable[[T], object]) -> T | None:
        """Return the first item for which `func` is true, or None."""
        return next((item for item in self if func(item)), None)

    def last_where(self, func: Callable[[T], object]) -> T | None:
        """Return the last item for which `func` is true, or None."""
        return next((item for item in reversed(self) if func(item)), None)

    def map(self, func: Callable[[T], U]) -> "RichList[U]":
        """Return a new list with `func` applied to each item."""
        return RichList(func(item) for item in self)

    def partition(self, func: Callable[[T], object]) -> tuple[Self, Self]:
        """Split into (items for which `func` is true, all other items)."""
        matching: list[T] = []
        rest: list[T] = []
        for item in self:
            (matching if func(item) else rest).append(item)
        return type(self)(matching), type(self)(rest)

    def group_by(self, func: Callable[[T], K]) -> RichDict[K, Self]:
        """Group items by the key `func` returns, in order of first appearance."""
        groups: dict[K, list[T]] = {}
        for item in self:
            groups.setdefault(func(item), []).append(item)
        return RichDict({key: type(self)(items) for key, items in groups.items()})

    def chunk(self, size: int) -> "RichList[Self]":
        """Split into consecutive lists of `size` items; the last may be shorter.

        Raises:
            ValueError: If `size` is less than 1.
        """
        if size < 1:
            raise ValueError("size must be at least 1")
        return RichList(self[start : start + size] for start in range(0, len(self), size))

    def unique(self, key: Callable[[T], Hashable] | None = None) -> Self:
        """Return the items without duplicates, keeping the first of each.

        Items must be hashable unless `key` returns a hashable value for them.
        """
        first_by_key: dict[Any, T] = {}
        for item in self:
            first_by_key.setdefault(item if key is None else key(item), item)
        return type(self)(first_by_key.values())
