
#QUE :Create the list of 10 members and print the all elements.

list = ["Pradnya","Ashwin","Sarthak","Aditya","Yash","Kartik","Govind","Radha","Krishna","Shital"]
print(list)

#QUE :WAP to find largest element in a list.

list2 = [11,98,65,87,38,92]
print(max(list2))

#QUE :WAP to find smallest element in a list.

list2 = [11,98,65,87,38,92]
print(min(list2))

#QUE :WAP to calculate sum of all elements in list.

list3 = [11,98,65,87,38,92]
calc = sum(list3)
print(calc)

#QUE :WAP to calculate average of all elements in list.

list4 = [11, 98, 65, 87, 38, 92]

avg = sum(list4) / len(list4)

print(avg)


#QUE :WAP to count how many even numbers are present in a list.

list5 = [11, 98, 65, 87, 38, 92]
count = 0
for i in list5:
    if i % 2 == 0 :
        count += 1

print(count)

#QUE :WAP to create new list containing only the odd numbers from and existing list.

list6 = [11, 98, 65, 87, 38, 92,77,91]
odd_num = []
for i in list6 :
    if i % 2 != 0 :

     odd_num.append(i)
print(odd_num)   


#QUE :WAP to find whether a given element exists in a list.

list7 = [11, 98, 65, 87, 38, 92,77,91]
element = int(input("enter the element : "))
if element in list7 :
    print("exist")
else :
    print("not exist")


#QUE :WAP to reverse a list without using built-in reverse function.

list7 = [11,22,33,44,55,66,77,88,99]
print(list7[::-1])

#QUE :WAP to find the second largest element in the list.

list7 = [11,22,33,44,55,66,77,88,99]
list7.sort()
print(list7[-2])

