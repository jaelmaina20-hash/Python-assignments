# Write a program that takes a string as input from the user and checks if it’s a palindrome (reads the same backward as forward). Ignore case sensitivity and punctuation.
# Write a program that opens an existing text file, reads its contents, and creates a new file with a different name, writing the copied content to the new file.
# Write a program that opens a text file and iterates through each line using a for loop, printing each line separately.
# # QN1
text = input("Enter a word: ")  
cleaned = text.replace(" ", "").lower()  
if cleaned == cleaned[::-1]: 
    print(f"'{text}' is a palindrome!") 
else: 
    print(f"'{text}' is not a palindrome.")

# QN2
fhand = open('mbox.txt', 'r')  
data = fhand.read()             
fhand.close()                   

newfile = open('mbox-copy.txt', 'w')   
newfile.write(data)                    
newfile.close()                     

print("Copy done!")

# QN3
fhand = open('mbox.txt', 'r')
for line in fhand:
    print(line)
fhand.close()
