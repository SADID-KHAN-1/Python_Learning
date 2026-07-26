# marks1 = 94.4
# marks2 = 89.7
# marks3 = 89.5
# marks4 = 95.7
# marks5 = 92.2
# marks6 = 96.6
# marks7 = 97.8

#List in python 
#a build in data type that stores set of svlues
# it can store elenemts of different types(int,float,string,etc)
#list is mutible means changable
marks = [87,64,33,95,76]
student = ["karlon","roy","toby",343,"jouy"]
print(marks)
print(type(marks))
print(len(marks))
print(marks[0])
print(marks[1])
print(student)
student[0] = "itachi"
print(student)


#list slicing 
#similar to string slicing

score = [55,345,56,543,43,64,56,43]
print(score[1:4])
print(score[ :4])
print(score[1: ])
print(score[-3:-1])

#list methods
lists = [2,1,4,5,1,34,4,]
print(lists.append(5)) # add in last
print(lists.sort()) #give none but arange list
print(lists)       # give list in assending order
print(lists.sort(reverse=True))
print(lists)
print(lists.reverse())
print(lists)
print(lists.insert(1,6))
print(lists.remove(1)) #remove first occurrence of element
print(lists.pop(2)) #fremove idx 2 elements not 2
print(lists)
#remembers
movies = []
mov1 = input("enter  1st movie name:")
mov2 = input("enter  2nd movie name:")
mov3 = input("enter  3rd movie name:")
movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)
#or movies.append(input("enter 1st movie name :"))
#but can't do 
'''movies.append(mov1 = input("enter 1st number :"))
movies.append(mov1,mov2,mov3) not possible
also you can do 
movies.extend([mov1,mov2,mov3])'''

#nested list
movies = [
    ["Inception", "Interstellar"],   # first sublist
    ["Avengers", "Iron Man"],        # second sublist
    ["Parasite", "Oldboy"]           # third sublist
]

print(movies[0])      # ['Inception', 'Interstellar']
print(movies[0][1])   # Interstellar
