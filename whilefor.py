print ('hello')
pass1 = input ('enter ur password1 : ')
pass2= input('enter ur password2 : ')
while True:
    if pass1 == pass2:
        print('your are all set')
        break
    else:
        repeat = input('passwords do not match, do you want to try again? (yes/no): ')
        if repeat.lower() == 'yes':
            pass1 = input ('enter ur password1 : ')
            pass2= input('enter ur password2 : ')
n = int (input ('enter a positive number : '))
total=0
i=1
for i in range (1, n+1):
    total+=i
    i+=i
print('THE TOTAL NUMBER OF', n , 'natural numbers is', total)
word = input('enter a word : ')
for i in range (5):
    print(word, end= ' ')
i = 0
while i < 10:
    i+=1
    if i ==3 or i ==6:
        continue
    print(i)
print('THE LOOP HAS TERMINATED')
count= -5
while count <=5:
    print(count)
    count+=1 
print('THE LOOP HAS TERMINATED')
N = int(input('enter a positive integer : '))
total = 0
i =1
while i <=N:
    total+=i
    i+=1
print('the total numbers of ', N , 'NATURAL NUmbers is', total)
cont= 0
while cont <10:
    cont+=1
    if cont % 2 ==0:
        continue
    print('teh numbers are', cont)
count = 0
while count <10:
    if count ==9:
        break
    print(count)
    count+=1