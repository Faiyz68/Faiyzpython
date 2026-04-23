num = float(input('enter a number : '))
if num > 0:
    print('positive')
elif num < 0:
    print ('negative')
else:
    print('zero')
# This program checks if a number is positive, negative, or zero.
num = int (input(' enter a number : '))
if num == 1:
    print('monday')
elif num == 2:
    print('tuesday')
elif num == 3:
    print('wednesday')
elif num == 4:
    print('thursday')
elif num == 5:
    print('friday')
elif num == 6:
    print('saturday')
elif num == 7:
    print('sunday')
else:
    repeat = input('invalid input, do you want to try again? (yes/no): ')
    if repeat.lower() == 'yes':
        repeat = int (input(' enter a number : '))
print('Exiting program.')# This program maps numbers 1-7 to days of the week, with error handling for invalid input.
income= float(input('enter your annual income : '))
if income< 100000:
    tax = income * 0.01
elif income == 100000:
    tax = income - income*0.04
elif 100000 < income <= 500000:
    tax = income * 0.05
elif income > 5_00_000:
    tax = (500000*0.05) + ((income-500000)*0.02)    
print('your tax is : ', tax)
# This program calculates tax based on annual income with different tax brackets.   
n = int (input('enter a number (1-10): '))
while n < 1000:
    print(n)
    n = 2 * n
# This program prints numbers starting from user input, doubling each time, until it reaches one million.
while True:
    candy = input('enter a candy : ')
    if candy == 'DONE':
        print('thanks i have enough')
        break
    else:
        print('thanks i have candy now')
PASS1= input('enter ur password1 : ')
PASS2= input('re enter ur password2 : ')
while PASS1 != PASS2:
    PASS1 = input('enter ur password2 : ')
    PASS2 = input('re enter ur password2 : ')
print("your are all set")
n = int (input('enter a positive number : '))
total= 0
i = 1
while i <=n:
    total +=i
    i +=1
print('the total of the first ', n ,' natural numbers is : ', total)
f = 0
while f<10:
    f+=1
    if f==3:
        continue
    elif f==6:
        continue
    print(f)
print('the loop has terminated')
for i in range(0,5):
    print(i)
print('THE LOOP HAS TERMINATED')
for n in range (0,21):
    print(n)
print('THE LOOP HAS TERMINATED')
for i in range(0,21):
    if i % 2 == 0:
        print(i)
print('THE LOOP HAS TERMINATED')
for i in range(-5,6):
    print(i)
print('THE LOOP HAS TERMINATED')
int1 = int (input('enter an integer : '))
int2 = int (input('enter another integer'))
for i in  range (int1,int2+1):
    print(i)
print('THE LOOP HAS TERMINATED')
sen= input ('enter asentence : ')
count_e= 0
for c in sen:
    if c=='e':
        count_e+=1
print('the letter e has appeared ', count_e , ' times')
a=7
b=2
print(a//b , a % b)