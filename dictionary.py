#QUE : create a dictonary to store a student's name, age and city and print the dictonary.

dict1 ={"Name" :"Pradnya","Age":18,"City":"Pune"}
print(dict1)

#QUE :WAP to print all the keys of a dictionary.

dict1 ={"Name" :"Pradnya","Age":18,"City":"Pune","Grade":"A"}
print(dict1.keys())

#QUE :WAP to print all the values of a dictionary.

dict1 ={"Name" :"Pradnya","Age":18,"City":"Pune","Grade":"A"}
print(dict1.values())

#QUE : WAP to add new key-value pair to an existing dictionary.

dict1 ={"Name" :"Pradnya","Age":18,"Grade":"A"}
dict1["Branch"] = "Computer engg"
print(dict1)

#QUE : WAP to update to value of existing key in a dictionary.

student = {"Vivo":20000,"Oppo":18000,"Realme":12000}
student.update({"Vivo" : 30000})
print(student)

#QUE : WAP to check whether a given key exists in dictionary.

key = input("enter the key to check : ")
phone = {"vivo":20000,"oppo":18000,"realme":12000}

if key in phone :
    print("Exists")
else :
    print("not exists")

# QUE : WAP to remove key-value pair from dictionary.

dict1 ={"Name" :"Pradnya","Age":18,"Grade":"A"}
dict1.pop("Age")
print(dict1)

# QUE : WAP to count the total number of key-value pairs in a dictonary.

count = 0
phone = {"vivo":20000,"oppo":18000,"realme":12000}
print(len(phone))

#QUE : WAP to iterate through a dictonary and print all keys and their corresponding values.

dict3 ={"Name" :"Pradnya","Age":18,"Grade":"A"}
for key,value in dict3.items() :
    print(key,":",value)


#QUE : Create a dictonary of student names and marks,then find the student with the highest marks.

students = {"rahul":94,"amit":88,"priya":44,"prachi":99}   
high_marks = max(students.values())
print(high_marks)
