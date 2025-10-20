### output ##
# To display text in the console, we can use the print() function
print()


# The print function can print diffrent types of data likes strings and integers
print("string")
print(10+3)


#we can print multiple things in one print statment by separating them with commas.
#by default, the print function will separate the values with a space, but we can change
#this by providing a separator argument
print("string", 100 + 3)
print("string", 100 + 3, sep="-")



#sometimes we may want to write a quote in our strings. if we just put a quotation marks,
#it will cause some errors. to fix this we must use the escape character. backslash \.
#backslash is located underneath the backspace key.
print("now i can write quotes \"and they will not cause any problems\".")



# if we want our test to go to the next line we can use the newline character \n
# by default, the print function inserts a newline at the end, but we can change
# this by providing an ending argurement.
print("line1\n 2\nline 3")
print("this line should be below line 3.")



print("line 1", end="-")
print("this line should be next to line 1")


### varible

#if your strings are getting to long you can hit enter to go down to the sect line
#this will only affect the code if you want to affect the output in the console
#you will need to ise the newline character
print("really long string that goes way past rhw gray line and should probably be split into multiple lines")



print("this new line is also really long, but we have separted it intp multiple lines to help  "
      "make reading our code a lot way easier this time did a place newline characters here spit will look like it"
      "")





###input###
# To get information from the person using the program we can use the input() function.
# The input function will display what we write for it's prompt. Then wait for the user to
# hit the enter key.
input("Please hit enter.")

# By default, the input function does not include a newline character at the end of the string.
input("The words you type will be right next to this.")
input("The words you type will be under this.\n")

# Unless we save the return value from the input function to a variable, the information
# that the user types will just be erased.
input("The words you type will not be remembered.\n")
response = input("The words you type will be saved to a variable called response, and can be"
                 "printed later.\n")
print(f"You typed: {response}")

# The input function returns anything the user types as a string. Number will be considered strings.
# When trying to add two strings together they will be concatenated.
num1 = input("Please enter a number.\n")
num2 = input("Please enter a number.\n")
print(f"If I try to add {num1} and {num2}, they will be concatenated like this: {num1 + num2}")

# To get the numbers that the user types into a workable format we can use the int() function
# to convert them. Make sure to specify that the user should not type any commas because they
# will cause the program to crash.
num1 = int(num1)
num2 = int(num2)

print(f"If I try to add {num1} and {num2}, they will add properly: {num1 + num2} ")