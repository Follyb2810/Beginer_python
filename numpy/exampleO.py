#load dat from file
# f = open("data.txt")
#? 
# "r" - Read - Default value. Opens a file for reading, error if the file does not exist
# "a" - Append - Opens a file for appending, creates the file if it does not exist
# "w" - Write - Opens a file for writing, creates the file if it does not exist
# "x" - Create - Creates the specified file, returns an error if the file exists
# "t" - Text - Default value. Text mode
# "b" - Binary - Binary mode (e.g. images)
# Reading from file

# f = open("data.txt")

with open("data.txt", 'r') as f:
    print(f.read())

#? Writing to file
with open("data.txt", 'w') as f:
    for x in range(30):
        f.write(f"{x},")
        # f.write(f"{x}\n")

with open("data.txt", 'r') as f:
    print(f.read())
