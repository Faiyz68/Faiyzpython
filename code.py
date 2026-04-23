result = 0
for i in range (100):
    if i == 45:
        continue
    elif i >= 45:
        result+=i
    elif i <= 45:
        result -=i 
print(result)


def helloworld(name, age, hobby):
    print('hello',name,'how are you i see you turned',age,'years old you must be interested in',hobby,'on your age')
helloworld('simon',45,'GOLF')
def cals(num1,num2):
    avg=(num1+num2)/2
    dif= num1 - num2
    add= avg + dif
    sub = avg - dif 
    mult = avg * dif
    print('avg is',avg,',dif is',dif,',add is',add,',sub is ',sub,',mult is ',mult)
cals(6567,4324)
list=[23,43,53,63,73,83,93,103]
print(len(list))
print (list[1])
print(list[-1])
print(list[4])
#how can a ride company relate all the differrences and relation between two different rides of a single driver
helloworld('jef',38,'tennis')
cals(700,544)
print([4])
list[4]='fruit'
print(list[4])
for i in range(10):
    if i ==5:
        break
    print(i)
result = 0
for i in range(1,5):
    if i%2==0:
        result+=1
    else :
        result-=1
print(result)