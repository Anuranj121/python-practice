list=[("rathessh","cse",28000),("sumesh","ece",30000),("suni","eee",40000)]
treshould=30000
max=1
total=0
count=0
for tup in list:
    name=tup[0]
    brand=tup[1]
    salary=tup[2]
    total=total+salary
    count=count+1
    average=total/count
    if salary>max:
        max=salary
    if salary>treshould:
        print(tup)
print(max)
print(total)
print(count)
print(average)
