# 1.დავალება(1)

x = float(input("შეიტანეთ პირველი რიცხვი: "))
y = float(input("შეიტანეთ მეორე რიცხვი: "))

print("მიმატება:", x + y)
print("გამოკლება:", x - y)
print("გამრავლება:", x * y)
print("ჩვეულებრივი გაყოფა:", x / y)
print("მთელზე გაყოფა:", x // y)
print("ნაშთის აღება:", x % y)
print("ახარისხება:", x ** y)


# 1.დავალება(2)

d1 = float(input("შეიტანეთ რომბის პირველი დიაგონალის სიგრძე"))
d2 = float(input("შეიტანეთ რომბის მეორე დიაგონალის სიგრძე"))

print("რომბის ფართობი:", (d1 * d2) / 2)

# 1.დავალება(3)

x=float(input("შეიტანეთ მეტრების რაოდენობა"))

print("სანტიმეტრებში:" , x * 100)
print("დეციმეტრებში:" , x * 10)
print("მილიმეტრებში:" , x * 1000)
print("მილში:" , x / 1609)

# 1.დავალება(4)

x=float(input("შეიტანეთ სამკუთხედის სიმაღლის მნიშვნელობა"))
y=float(input("შეიტანეთ სამკუთხედის ფუძის მნიშვნელობა"))

print("სამკუთხედის ფართობია:" , (x * y) / 2)

# 1.დავალება(5)


x=int(input("შეიტანე ორნიშნა რიცხვი"))
print("ციფრთა ჯამი:" , (x // 10) + (x % 10))



# 2.დავალება(1)


num_list = [44, 23, 11, 8, 20, 56, 33, 55]

number=float(input("enter a number"))

if number in num_list :
  print(" the number is in list ")
else: 
  print("the number is not in list")


# 2.დავალება(2)

number=int(input("eneter an integer"))

if number % 2 == 0 :
  print("the number is even")
else :
  print("the number is odd")


# 2.დავალება(3)

st1=input("ჩაწერეთ სიტყვა-")
st2=input("ჩაწერეთ სიტყვა-")

if st1 is st2 :
  print("same object")
else : 
  print("different objects")

# 2.დავალება(4)

num_list= [44, 23, 11, 8, 20, 56, 33, 55]

x=float(input("შეიტანე რიცხვი"))

if  num_list[2]< x < num_list[-1] :
    print ("More than list elements")
elif  x == num_list[5] :
    print("equal")
else: 
    print("None of the conditions were met")


