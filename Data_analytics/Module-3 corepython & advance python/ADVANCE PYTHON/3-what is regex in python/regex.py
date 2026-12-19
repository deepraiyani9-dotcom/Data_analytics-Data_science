
# python regular expression use serarch match ,validate,express, extract , and modify text base on pasific pattarn

# 2. python provides the bult-in **re** module to work with regular expressions. 
# 3. in python regex simpify text processing oprations by allowing us to define patterns.
# 4. reEX ARE PROVIDES re modulo for working with regex and it contains some function for 

#     -seraching
#     -matching
#     -extracting
#     -splitting
#     -replacing
# text in regex.

# **example:**

# from logging import exception
# import re
# texts='tops tecHnology is a leading IT company in India'

# # match or  search the pattern in the text
# # match = re.search(r'there', texts)
# # print("your match is:", match)

# #exception handling
# try:
#     match = re.search(r'threr', texts)
#     print("your match is:", match)
# except exception as e:
#     print("No match found.", e)


# second example:

# import re
# tech = 'tops tecHnology is a leading IT company in India'

# match = re.search(r'depe', tech)
# if match:
#     print("Match found:", match.group())
# else:
#     print("No match found.")

# re module  : used for regex

# import re
# text="there 38 students in the class and 2 teachers in the class 22"

# # pattern = r'\d+'  # pattern to match one or more digits
# res=re.findall(r'\d+', text)  
# print("your result is:", res)  


# match character used in regex


import re
text ="Python is a programming language"
res = re.findall(r"[A-Z]",text)
print("your result is:", res)