# დავალება 4.1

text = (input("შეიყვანეთ ტექსტი"))

encoded_text =text.encode()

print(encoded_text)


# დავალება 4.2

st = input("ჩაწერეთ ტექსტი")

st=st.strip()
st=st.lower()
st = st + " Python"
if "python" in st :
    st = st.replace("python", "Python")

print(st)


# დავალება 4.3

text = input("ჩაწერე ტექსტი")
print(text[:len(text)//2])


# დავალება 4.4
import re

text = input("ჩაწერე ტექსტი: ")


pattern = r"^(?=.*[a-zA-Z])(?=.*\d)[a-zA-Z\d]+$"

if re.match(pattern, text):
    print("სტრიქონი ვალიდურია!")
else:
    print("სტრიქონი არავალიდურია!")


# დავალება 4.5

text = input("ჩაწერე ტექსტი")
text_in_bytes = text.encode()

print("ბაიტებში: " , text_in_bytes)

decoded_text = text_in_bytes.decode()
print("ბაიტიდან სტრიქონში:" , decoded_text)


# დავალება 5.1
import sys

x = []

while True:
    simboloebi = input("ჩაწერე სიმბოლო (a, r, e): ")

    if simboloebi == "a":
        for i in range(3):
            sami_ricxvi = int(input("შეიყვანე რიცხვი: "))
            x.append(sami_ricxvi)

    elif simboloebi == "r":
        ricxvi = int(input("შეიყვანე რიცხვი წასაშლელად: "))
        if ricxvi in x:
            x.remove(ricxvi)
        else:
            print("ეს რიცხვი სიაში არ არის")

    elif simboloebi == "e":
        print("საბოლოო სია:", x)
        sys.exit(0)



   


# დავალება 5.2

my_list_1 = [43, '22', 12, 66, 210, ["hi"]]
print("210-ის ინდექსი:", my_list_1.index(210))

my_list_1[-1].append("hello")


my_list_1.pop(2)
print("წაშლის შემდეგ სია:", my_list_1)

my_list_2 = my_list_1.copy()
my_list_2.clear()

print("my_list_1:", my_list_1)
print("my_list_2:", my_list_2)


# დავალება 5.3

import re

phone_number = input("შეიყვანე ტელეფონის ნომერი: ")

pattern = r"^\(\d{3}\) \d{3}-\d{3}$"

if re.fullmatch(pattern, phone_number):
    print(phone_number)
else:
    print("Invalid format")

