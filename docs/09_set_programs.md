# Set Operations
The project uses sets for unique categories and authors:
```python
unique_categories = {book["category"] for book in library}
```
Standard Unit 2 operations:
```python
a | b  # union
a & b  # intersection
a - b  # difference
```
