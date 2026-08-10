sq = []
for i in range(10, 101):
    if i % 2 != 0:
        sq.append(i*i)
print(sq)

squares = [i*i for i in range(10, 101) if i % 2 != 0]
print(squares)



matrix  = [[1,2,3], [4,5,6], [7,8,9]]

single_list = []
for row in matrix:
    for num in row:
        single_list.append(num)
print(single_list)

#Two "for" clauses = nested loops, left to right
flat = [num for row in matrix for num in row]

print(flat)  



scores = [95, 42, 78, 60, 88, 31]

#if/else Before the "for" = conditional expression (runs for every item)
results = ["pass" if s >= 60 else "fail" for s in scores]
print(results)

readings = [12, 45, 3 , 67, 89, 21, 5]
processed1 = []
for r in readings:
    squared = r*r
    if squared > 100:
        processed1.append(squared)

print(processed1)

# := lets you compute AND reuse a value in one step (Python 3.8+)
processed = [squared for r in readings if (squared := r*r) > 100]

print(processed)
