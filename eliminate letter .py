def eliminate_letter(word,letter):
    print(word)
    print("after removing letter=",letter)
    print("string=",end="   ")
    newstr=""
    newstr=word.replace(letter,"")
    return newstr
print(eliminate_letter("hello"))


