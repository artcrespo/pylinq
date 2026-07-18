# references:
# https://markheath.net/post/python-equivalents-of-linq-methods
# https://www.tutorialspoint.com/python/python_generics.htm#:~:text=In%20Python%2C%20generics%20is%20a,used%20with%20different%20data%20types.
from abc import ABC
from collections.abc import Collection
from numbers import Number
from typing import List, TypeVar, Generic, Callable, Self, Any, Iterator, Type

from pylinq.exceptions import InvalidOperationException

# TIn = TypeVar('TIn')
# TOut = TypeVar('TOut')
TEnumerable = TypeVar("TEnumerable", bound="Enumerable")


class Enumerable:

    def __init__(self, source: List):
        self._source = source
        self._source_shadow_copy = list(source)
        self._source_shadow_copy_iter = Any
        self._transformations = []

    def __iter__(self) -> Iterator:
        for t in self._transformations:
            t()
        self._source_shadow_copy_iter = self._source_shadow_copy.__iter__()
        return self._source_shadow_copy_iter

    def __next__(self):
        return self._source_shadow_copy_iter.__next__()

    def __where(self, selector: Callable[[Any], bool]) -> None:
        self._source_shadow_copy = list(filter(selector, self._source_shadow_copy))

    def where(self, selector: Callable[[Any], bool]) -> Self:
        self._transformations.append(lambda: self.__where(selector))
        return self

    def order_by(self, order: Callable[[Any], Any]) -> Self:
        self._transformations.append(lambda: self._source_shadow_copy.sort(reverse=False, key=order))
        return self

    def order_desc_by(self, order: Callable[[Any], Any]) -> Self:
        self._transformations.append(lambda: self._source_shadow_copy.sort(reverse=True, key=order))
        return self

    def select(self, selector: Callable[[Any], Any]) -> TEnumerable:
        return Enumerable([selector(x) for x in self])

    def last_or_default(self, default=None) -> Any | None:
        last_item = default
        for s in self:
            last_item = s
        return last_item

    def single_or_default(self, selector: Callable[[Any], bool], default=None) -> Any | None:
        result = list(filter(selector, self))

        if len(result) > 1:
            raise InvalidOperationException('The input sequence contains more than one element.')

        if len(result) > 0:
            return result[0]
        else:
            return default

    def count(self) -> Number:
        return len(list(self))

# def last_or_default(sequence, default=None):
#     last_item = default
#     for s in sequence:
#         last_item = s
#     return last_item
#
#
# def single_or_default(sequence: List[T], selector: Callable[[T], bool], default=None) -> T:
#     result = list(filter(selector, sequence))
#
#     if len(result) > 1:
#         raise InvalidOperationException('The input sequence contains more than one element.')
#
#     if len(result) > 0:
#         return result[0]
#     else:
#         return default
#
#
# def where(sequence: List[T], selector: Callable[[T], bool]) -> List[T]:
#     result = list(filter(selector, sequence))
#     return result
#
#
# def select(sequence, selector):
#     return [selector(x) for x in sequence]
