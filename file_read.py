import os

if os.path.exists("sample.txt"):
    with open("sample.txt","rt") as fh:
        data=fh.read()
        print(data)
else:
    print("Error: The file 'sample.txt' does not exist.")