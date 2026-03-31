print("#Copy and paste pi form here: π into <operation> and type '1' into 'Other number'!")

import time

time.sleep(1.29)

print("#Wait for the end if wanted to do square root. Do it by <math.sqrt(number)>")

import time

time.sleep(2.9)

print("#wait for end if wanted to do round number upward to nearest integer. Do it by <math.ceil(number)>")

import time

time.sleep(2.9)

print("#wait for end if wanted to do round number downward to nearest integer. Do it by <math.floor(number)>")

import time

time.sleep(2.9)

print("If you want cube root wait for end and type:")

import time

time.sleep(2.9)

print("<cube_root(number))>")

import time

time.sleep(2.9)

print("However if you wish to convert fractions into percentages simply do not type <%> and do type ,in the 'operation', <of> to show the fist number as the numerator in the fraction and the second as the denominator!")

import time

time.sleep(1.9)

NUM1 = int(input("Number:"))

txt = str(input("operation:"))

NUM2 = int(input("Other number:"))

print("calculating...")

import time

time.sleep(2.9)

import math

if "*" in txt:
          print(NUM1*NUM2)

if "/" in txt:
          print(NUM1/NUM2)

if "+" in txt:
    print(NUM1+NUM2)

if "-" in txt:
    print(NUM1-NUM2)

if "pow" in txt:    
    print(pow(NUM1, NUM2))

if "π" in txt:
    print(3.14159265359*NUM1)
if "of" in txt:
    print((NUM1/NUM2)*100)
time.sleep(3)

print("Thank you for using DST calculator")
