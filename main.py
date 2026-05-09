list = [67, 69, 74895995, 6573]
print("The original list is: ", list)
count = 0
for i in list:
    count += i
print("The sum of the list is: ", count)
avg=count / len(list)
print("The average of the list is: ", avg)
list.sort()
print("The sorted list is: ", list)
print("The smallest element in the list is: ", list[0])
print("The largest element in the list is: ", list[-1])
