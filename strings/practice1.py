#program1:Vowels and Consonants
def program1():
    name = input("Enter your name: ")
    v = 0
    c = 0
    for i in name:
        if i in "aeiou":
            v += 1
        else:
                c += 1
    print("Number of vowels:", v)
    print("Number of consonants:")


#program2:no.of charecters
def program2():
    str1 = "Jakeer"
    print(len(str1))  



#program3:reverse a string 
def program3():
    s = input("Enter a string:")
    print(s[::-1])    

#program4:polindram
def program4():
    a = input("Enter a string:")
    temp = a 
    b = a[::-1]
    if temp == b:
        print("Given string is a polindram")
    else:
        print("Given string is not a polindram")

#program5:Count of uppercase and lowercase letters
def program5():
    a = input("Enter a string")
    upper = 0
    lower = 0
    for i in a:
        if i.isupper():
            upper += 1
        elif i.islower():
            lower += 1
    print("Uppercase:",upper)
    print("Lowercase:",lower)


#program6: To count words in a sentence
def program6():
    s = input("Enter a sentence")
    words = s.split() 
    print("No.of words in your sentence :",len(words) )


#program7: Frequncy of a charecter
def program7():
    v = "Banana"
    print (v.count("a"))

#program8: first non repeating charecter
def program8():
    n = "aabbgee"
    for  i in n:
        if n.count(i) == 1:
            print(i)
            break
    else :
        print(-1)

#program9 : most repeated charecter
def program9():
    n = "programing"
    max = 0
    for i in n:
        s = n.count(i)
        if s > max :
            max = s
            r = i
    print(r)

#program10 :removing duplicate charecters
def program10():
    n = "common"
    result = "" 
    for  i in n:
        if i not in result:
            result +=i
    print(result)


program10()

    


                    


   
