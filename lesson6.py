#insertion sort
list=[3,25,6,54,89,10,34]
for i in range(1,len(list)):
    num=list[i]
    j=i-1
    while j != -1 and num < list[j]:
        list[j+1]=list[j]
        j-=1     
    list[j+1]=num
    print(list)