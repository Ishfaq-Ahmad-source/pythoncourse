# String is a data type that store a sequence of characters
str1 = "This is a string" # As good programmer we use "" double quotes
str2 = 'This is also string'
str3 = """this is Ishfaq Ahmad and a data enthusiast,\nworking as a data analyst/data scientist"""
final_str = str1 +" "+ str2 # Concatenation of the string
print(final_str)
print(len(str1))  #len() is used to print the length of a particular string
print(len(str2))
print(len(str3))
# String Function:
print(str2.endswith("string"))
str3 = str3.capitalize() #capitalize() is used to  capitalize the string element
print(str3)
print(str2.replace("also", "and")) #Replace function is used to replace old occurrences
print(str1.replace("string", "quoteable"))
print(str3.find("data scientist")) # find() is used to find the particular section of string or word
print(str1.count("This"))
print(str2.count("string"))
print(str3.count("data"))
