with open("data.txt", "w") as file:
   file.write("Advanced OS Lab\n")
   file.write("File Access Methods\n")
with open("data.txt", "r") as file:
   print(file.read())
