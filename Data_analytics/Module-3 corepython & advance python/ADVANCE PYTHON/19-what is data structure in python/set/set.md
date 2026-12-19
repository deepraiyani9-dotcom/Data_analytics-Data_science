# Python Sets

## Definition

A **set** is a built-in Python collection for storing unique, hashable items. Sets are **mutable**, meaning you can add or remove items after creating one. They are **unordered**, so they have no indexes or slices, and you should not rely on their display or iteration order.

Create a non-empty set with curly braces or the `set()` constructor. Use `set()` for an empty set because `{}` creates an empty dictionary:

```python
numbers = {1, 2, 3}       # curly braces
also_numbers = set([1, 2, 3])
empty_set = set()
empty_dict = {}
```

Duplicate items are discarded automatically. Items must be hashable: numbers and strings can be members, but lists and dictionaries cannot. Use a `frozenset` if you need an immutable set.

## Creating Sets

Use curly braces with comma-separated items, or use `set()` with an iterable:

```python
colors = {"red", "blue", "green"}
letters = set("hello")       # {'h', 'e', 'l', 'o'}; duplicates removed
from_list = set([1, 2, 2, 3]) # {1, 2, 3}
```

An empty pair of braces creates a dictionary, not a set. Use `set()` for an empty set:

```python
empty_set = set()
empty_dict = {}
```

## Unique Items and Membership

Duplicate values are automatically discarded. Use `in` or `not in` to test membership:

```python
items = {2, 2, 4, 6}
print(items)        # {2, 4, 6}
print(4 in items)   # True
print(5 not in items)  # True
```

## Adding and Updating Items

`add()` inserts one item. `update()` inserts items from one or more iterables:

```python
items = {1, 2}
items.add(3)
items.update([4, 5], {6})
print(items)  # {1, 2, 3, 4, 5, 6} (order may vary)
```

## Removing Items

- `remove(item)` removes an item and raises `KeyError` if it is absent.
- `discard(item)` removes an item if present and does nothing if absent.
- `pop()` removes and returns an arbitrary item; it raises `KeyError` if the set is empty.
- `clear()` removes all items.

```python
items = {1, 2, 3}
items.remove(2)
items.discard(9)  # no error
removed = items.pop()  # arbitrary item
items.clear()
```

## Size and Iteration

Use `len()` for the number of items and a `for` loop to visit them. Since sets are unordered, do not rely on iteration order.

```python
languages = {"Python", "Java", "C++"}
print(len(languages))
for language in languages:
	print(language)
```

## Set Operations

Given two sets, `a` and `b`:

| Operation | Meaning | Method | Operator |
|---|---|---|---|
| Union | Items in either set | `a.union(b)` | `a \| b` |
| Intersection | Items in both sets | `a.intersection(b)` | `a & b` |
| Difference | Items in `a`, but not `b` | `a.difference(b)` | `a - b` |
| Symmetric difference | Items in either set, but not both | `a.symmetric_difference(b)` | `a ^ b` |

```python
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)  # {1, 2, 3, 4, 5}
print(a & b)  # {3}
print(a - b)  # {1, 2}
print(a ^ b)  # {1, 2, 4, 5}
```

These operations also have in-place forms: `|=`, `&=`, `-=`, and `^=`.

```python
a = {1, 2}
a |= {2, 3}
print(a)  # {1, 2, 3}
```

## Set Comparisons

- `a <= b` or `a.issubset(b)`: every item in `a` is in `b`.
- `a < b`: `a` is a proper subset of `b` (and is not equal to it).
- `a >= b` or `a.issuperset(b)`: every item in `b` is in `a`.
- `a > b`: `a` is a proper superset of `b`.
- `a.isdisjoint(b)`: the sets have no items in common.

```python
a = {1, 2}
b = {1, 2, 3}
print(a.issubset(b))     # True
print(b.issuperset(a))   # True
print(a.isdisjoint({8})) # True
```

## Copying and Comprehensions

`copy()` makes a shallow copy. A set comprehension creates a set from an expression and optional condition:

```python
original = {1, 2}
copied = original.copy()
squares = {number ** 2 for number in range(5)}
even_squares = {number ** 2 for number in range(6) if number % 2 == 0}
print(squares)       # {0, 1, 4, 9, 16}
print(even_squares)  # {0, 4, 16}
```

## Frozenset

A **frozenset** is an immutable set. Its items cannot be added or removed, and it can be used as a dictionary key or as an item in another set (provided its contents are hashable).

```python
fixed = frozenset([1, 2, 2, 3])
print(fixed)  # frozenset({1, 2, 3})
print(fixed | {4})  # frozenset({1, 2, 3, 4}); returns a new frozenset
```

## Important Notes

- Set items must be hashable: numbers, strings, and tuples of hashable items can be members; lists and dictionaries cannot.
- Sets are unordered, so they have no positional indexes or slices.
- Use a list when order or duplicate values matter; use a set when uniqueness and fast membership checks are useful.
