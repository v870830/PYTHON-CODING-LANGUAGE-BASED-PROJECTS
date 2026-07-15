def count_letter(word,letter):
    print("occurence of the ",letter,"in the word",word,"is=")
    count=0
    for el in word:
        if (el==letter):
            count+=1
    return count
x=count_letter("india","i")
print(x)





# program to count vowel in word-->
def count_vowel(word):
    print("word=",word)
    word=word.lower()
    return{v:word.count(v) for v in "aeiou"}
print(count_vowel("i love python programing"))