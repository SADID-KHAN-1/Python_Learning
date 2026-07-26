# file i/o in python
#python can be used to perform operations on a file(read & write data)

# types of all files
#1.Text FIles: .txt, .docx , .log etc
# 2.Binary Files: .mp4 .mov .png .jpeg etc
# open , read & close file 
# We have to open a file before reading or writing.
# by defoult mode is read
# f = open("file_name","mode") #r:read .w:write mode

# f.close()    # to close file


# f = open("demo.txt","r")

# data = f.read() #its give all file of data
# print(data)
# print(type(data))

# f.close() #   if we open any file . we should close

'''
"r" = open for reading(default)
"w" = open for writing , truncating the file first .erase befor all data
"x" = create a new file and open it for writing 
"a" = open for writing , appending to the end of the file if it exists.your past all data will same and new data add after all document.
"b" = binary mode
"t" = text mode(default)
"+" = open a disk file for updating (reading and writing)
'''
# you can use those command combine
'''
f = open("demo.txt","r")

data = f.read() #its give  file all data
data1 = f.read(5) #went to read first 5 latter
data2 = f.readline()   # read one line at a time .
print(data)
print(type(data))

f.close() #   if we open any file . we should close
'''
# what my code was  it should print text multiple time but when you first read file your  carsor/pointer move in last so when you went to print secound time carsor position in last of document line.thats why dint show anything.
'''
f = open("demo_for_wrint","w")
f.write("i open in write mode so my past all text will be erage")

f.close()
'''
f = open("demo_for_wrint","a")
f.write("i open in append mode so my new data will append in last")
f.close()

'''
| **Mode** | **Meaning** | **Behavior** |
| --- | --- | --- |
| ``r`` | Read | Opens file for reading. Error if file doesn’t exist. |
| ``w`` | Write | Creates new file or overwrites existing file. |
| ``a`` | Append | Opens file for writing, adds content at end. Creates file if missing. |
| ``r+`` | Read + Write | Opens file for reading and writing. Error if file doesn’t exist. |
| ``w+`` | Write + Read | Creates new file or overwrites existing file, allows reading too. |
| ``a+`` | Append + Read | Opens file for reading and appending. Creates file if missing. |
| ``rb`` | Read Binary | Opens file in binary mode for reading. |
| ``wb`` | Write Binary | Opens file in binary mode for writing. Creates/overwrites file. |
| ``ab`` | Append Binary | Opens file in binary mode for appending. |
| ``rb+`` | Read + Write Binary | Opens file in binary mode for reading and writing. |
| ``wb+`` | Write + Read Binary | Opens file in binary mode for writing and reading. |
| ``ab+`` | Append + Read Binary | Opens file in binary mode for appending and reading. |

# Write mode
with open("example.txt", "w") as f:
    f.write("Hello World\n")

# Read mode
with open("example.txt", "r") as f:
    print(f.read())

# Append mode
with open("example.txt", "a") as f:
    f.write("Another line\n")

# Binary read mode
with open("image.png", "rb") as f:
    data = f.read()


'''

# # with syntex
# with open ("demo.txt","a") as f: # when use with no need to close
#     data = f.read()

# to deleting a file
# use the os module
# module (like a code library) is a file written by another programmer that generally has a functions we can use.

'''
import os
os.remove(filename)

'''