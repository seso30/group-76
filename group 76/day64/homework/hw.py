
# 1)

def greet(name):
    return("გამარჯობა", name)

print(greet("მარი"))
print(greet("სესო"))
print(greet("ანა"))

# 2)

def sum_num(num1 , num2):
    return( num1 + num2)

print(sum_num(5 , 4))
print(sum_num(7 , 6))
print(sum_num(0 , 8))

# 3)

def squere(num):
    return(num * num)

print(squere(3))
print(squere(4))
print(squere(9))

# 4)

def agechack(age):
    if age >= 18:
        return("სრულწლოვანი ხარ")
    else:
        ("არ ხარ სრულ წლოვანი")

        print(agechack(9))
        print(agechack(16))
        print(agechack(21))

# 5)


# 6)

def multiply(num1 , num2):
    return(num1 * num2)

print(multiply(2 , 5))
print(multiply(9 , 3))
print(multiply(8 , 7))

# 7)

def  check(score):
    if score >= 90:
        return("შესანიშნავი ქულა")
    elif score >= 70 and score <= 89:
        return("კარგი ქულა")
    elif score >= 50 and score <= 69:
        return("დამაკმაყოფილებელი ქულა")
    else:
        return("ჩაჭრილი")
    
print(check(97))
print(check(44))
print(check(65))

# 8)
def nummber(num):
    if num % 2 == 0:
        return("ლუწია")
    else:
        return("კენტია")
    
print(nummber(5))
print(nummber(99))
print(nummber(7))

# 9)

def letter(name):
    return(name[0])

print(letter("Mari"))
print(letter("Seso"))
print(letter("Ana"))

# 10)

def avareg(num1, num2, num3):
    return(num1 + num2 + num3)/3
 
print(print(3,4,6))
print(print(7,8,9))
print(print(3,5,2))

# 11)

def chackp(password):
    if password =="python123":
        return("წვდომა დაშვებულია")
    else:
        return("არასწორია პაროლი")

print(chackp("python"))
print(chackp("123"))
print(chackp("python123"))

# 12)


    