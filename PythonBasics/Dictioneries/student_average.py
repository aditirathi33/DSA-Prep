# Problem Statement: Finding Student Average Marks

# You are given the marks of multiple students in a dictionary format, where each student’s name is stored as a key and their marks are stored as a list of values.

# Your task is to find the average marks of a particular student whose name is provided as input and print the result rounded to 2 decimal places.

# Input Format

# The first line contains an integer n, representing the number of student records.

# The next n lines contain:

# name mark1 mark2 mark3

# Each student has a name followed by their marks.

# The last line contains query_name, which is the name of the student whose average marks need to be calculated.

# Output Format

# Print the average marks of the student mentioned in query_name, rounded to 2 decimal places.

# Sample Input
# 3
# Krishna 67 68 69
# Arjun 70 98 63
# Beta 52 56 60
# Beta
# Sample Output
# 56.00


if __name__=='__main__':
    n=int(input())
    student_marks={}
    for _ in range(n):
        name,*line=input().split()
        scores=list(map(float,line))
        student_marks[name]=scores
    query_name=input()
    marks=student_marks[query_name]
    avg=sum(marks)/len(scores)

    print(f"{avg:.2f}")
