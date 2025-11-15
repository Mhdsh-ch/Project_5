# 1:capitalize
def my_capitalize(text):
        first_char=text[0]
        if 'a' <= first_char <='z':
                first_char=chr(ord(first_char)-32)
                return first_char+text[1:]    
print("1:capitalize")
print(my_capitalize("mohadeseh"))
# 2:casefold
def my_casefold(text):
        first_char=text[0]
        if 'A' <= first_char <='Z':
                first_char=chr(ord(first_char)+32)
                return first_char+text[1:]    
print("2:casefold")
print(my_casefold("mohadeseh"))
# 3.count
def my_count(text,substring):
    counter = 0
    for i in range(len(text)):
        if text[i:].startswith(substring):
            counter += 1
    return counter
print("3:count")
print(my_count("mohadeseh","a"))
# 4.ends with
def my_endswith(text,suffix):
    if len(suffix) > len(text):
        return False
    return text[-len(suffix):] == suffix
print("4:ends with")
print(my_endswith("mohadeseh","e"))
# 5.find
def my_find(text,substring):
    sub_length = len(substring)
    for i in range(len(text) - sub_length + 1):
        if text[i:i + sub_length] == substring:
            return i  
    else:
       return -1 
print("5:find")
print(my_find("mohadeseh","m"))
# 6.index
def my_index(text,substring):
    sub_length = len(substring)
    for i in range(len(text) - sub_length + 1):
        if text[i:i + sub_length] == substring:
            return i  
    else:
       return ValueError("substring not found") 
print("6:index")
print(my_index("mohadeseh","z"))
# 7.is digit
def my_isdigit(text):
    for char in text:
        if not ('0' <= char <= '9'):
            return False
    else:
       return True
print("7:is digit")
print(my_isdigit("1404"))  
print(my_isdigit("14mohadeseh04"))
# 8.is lower
def my_islower(text):
        result=""
        for char in text:
           if char >='A' and char <='Z':
                return False
        return True
print("8:is lower")
print(my_islower("mohadeseh"))
print(my_islower("mohaDeseh"))
# 9.is upper
def my_isupper(text):
        result=""
        for char in text:
           if char >='a' and char <='z':
                return False
        return True
print("9:is upper")
print(my_isupper("MOHADESEH"))
print(my_isupper("MOHADESEh"))
# 10.is strip
def my_strip(text):
    end_index = len(text)
    for i in range(len(text) - 1, -1, -1):
        if text[i] != ' ':
            end_index = i + 1
            break
    return text[:end_index]
stripped_result = my_strip("  moh   ade   seh    ")
print("10:is strip")
print(f"'{stripped_result}'")
# 11.replace
def my_replace(text, old, new):
    result = ""
    i = 0
    while i < len(text):
        if text[i:i+len(old)] == old:
            result += new
            i += len(old)
        else:
            result += text[i]
            i += 1
    return result
print("11:replace")
print(my_replace("mohadeseh chatraei","chatraei","python developer"))
# 12.r split
def my_rsplit(text,sep=" "):
    parts = []
    current = ""
    for i in range(len(text)-1, -1, -1):
        if text[i:i+len(sep)] == sep:
            parts.append(current)
            current = ""
        else:
            current = text[i] + current
    parts.append(current)
    parts.reverse()
    return parts
print("12:r split")
print(my_rsplit("mohadeseh chatraei python developer"))
# 13.l split
def my_lsplit(text,sep=" "):
    parts = []
    current = ""
    for i in range(len(text)):
        if text[i:i+len(sep)] == sep:
            parts.append(current)
            current = ""
            i += len(sep) - 1
        else:
            current += text[i]
    
    parts.append(current)
    return parts
print("13:l split")
print(my_lsplit("mohadeseh chatraei python developer"))
# 14.swap case
def my_swapcase(text):
    result = ""
    for char in text:
        if 'a' <= char <= 'z':
            result += chr(ord(char) - 32)
        elif 'A' <= char <= 'Z':
            result += chr(ord(char) + 32)
        else:
            result += char
    return result
print("14:swap case")
print(my_swapcase("mohadeseh chatraei PYTON developer 1404"))