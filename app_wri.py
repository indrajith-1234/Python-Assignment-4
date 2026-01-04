user_input=input("Enter text to write to the file : ")
with open("output.txt","wt") as fh :
    fh.write(user_input+ "\n")
print("Data successfully written to output.txt\n")

user_append_input=input("Enter additional text to append :")
with open("output.txt","at") as fh :
    fh.write(user_append_input)
print("Data successfully appended\n")

print("Final content of output.txt : \n")
with open("output.txt","rt") as fh :
    data=fh.read()
    print(data)
