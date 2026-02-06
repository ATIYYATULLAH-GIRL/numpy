import numpy as np

arr=np.array([1,2,3,6,4,5])
print(arr)

print(type(arr))

print(arr[3])

print(arr[2:5])

print(arr.dtype)

arr1=np.array([1,2,3,4],dtype="S")
print(arr1)
print(arr1.dtype)

arr2=np.array([[1,2,3,4],[5,6,9,8]])
print(arr2)
print(arr2.shape)

arr3=np.array([1,5,6,9,7,3,2,1,8,9,12,11])
newarr=arr3.reshape(2,6)
print(newarr)

for x in arr3:
    print(x)

arr4=np.concatenate((arr,arr1))
print(arr4)

data_type=[("name","S15"),("class",int),("height",float)]
student_details=[("Atiyyatullah",8,52.5),("Lindani",6,12.5),("Sana",12,56)]

students=np.array(student_details,dtype=data_type)
print("Original Students",students)

print("Sort by height",np.sort(students,order="height"))