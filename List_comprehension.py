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