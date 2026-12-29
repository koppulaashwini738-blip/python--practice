#sets does not allow duplications
A = {10, 20, 30, 40, 50}
B = {30, 40, 50, 60, 70}

print("Set A:", A)
print("Set B:", B)

# 2. Empty Set
empty_set = set()
print("Empty Set:", empty_set)

# 3. Accessing Elements
print("\nAccessing elements:")
for i in A:
    print(i)

# 4. Adding Elements
A.add(100)
print("\nAfter add:", A)

A.update([110, 120, 130])
print("After update:", A)

# 5. Removing Elements
A.remove(100)
print("\nAfter remove:", A)

A.discard(500)
print("After discard:", A)

popped = A.pop()
print("Popped element:", popped)
print("After pop:", A)

# 6. Union
print("\nUnion:", A.union(B))
print("Union operator:", A | B)

# 7. Intersection
print("Intersection:", A.intersection(B))
print("Intersection operator:", A & B)

# 8. Difference
print("Difference:", A.difference(B))
print("Difference operator:", A - B)

# 9. Symmetric Difference
print("Symmetric Difference:", A.symmetric_difference(B))
print("Symmetric Difference operator:", A ^ B)

# 10. Subset
X = {10, 20}
Y = {10, 20, 30, 40}

print("\nSubset:", X.issubset(Y))

# 11. Superset
print("Superset:", Y.issuperset(X))

# 12. Disjoint
M = {1, 2, 3}
N = {4, 5, 6}

print("Disjoint:", M.isdisjoint(N))

# 13. Copy
C = A.copy()
print("\nCopied Set:", C)

# 14. Membership Operators
print("20 in A:", 20 in A)
print("200 not in A:", 200 not in A)

# 15. Length
print("Length of A:", len(A))

# 16. Minimum and Maximum
numbers = {10, 20, 30, 40, 50}

print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sum:", sum(numbers))

# 17. Removing Duplicates
my_list = [10, 20, 10, 30, 20, 40, 50]
unique_values = set(my_list)

print("\nOriginal List:", my_list)
print("Unique Values:", unique_values)

# 18. Frozenset
F = frozenset([10, 20, 30, 40])

print("\nFrozen Set:", F)
print("Frozen Union:", F.union({50, 60}))
print("Frozen Intersection:", F.intersection({20, 30}))

# 19. Clear
C.clear()
print("\nAfter clear:", C)