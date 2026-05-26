# Problem Statement: List Comprehension Coordinates

# You are given four integers x, y, z, and n.

# The values x, y, and z represent the maximum limits of a 3D cuboid grid. You need to generate all possible coordinate points [i, j, k] such that:

# 0 <= i <= x
# 0 <= j <= y
# 0 <= k <= z

# However, you must exclude all coordinate points where the sum of i, j, and k is equal to n.

# Your task is to print the final list of valid coordinates in lexicographic increasing order using list comprehension.

x=int(input())
y=int(input())
z=int(input())
n=int(input())


#using loops
# r=[]
# for i in range (x+1):
#     for j in range (y+1):
#         for k in range(z+1):
#             if (i+j+k)!=n:
#                 r.append([i,j,k])
# print(r)


#Using List Comprehension

r=[[i,j,k] for i in range(x+1) for j in range(y+1) for k in range(z+1) if (i+j+k)!=n]
print(r)