# -*- coding: utf-8 -*-
"""
Created on Tue May 25 18:24:27 2021

@author: UDORILWELA RATSHIKHOPHA
"""
##########################################################################
#Takes in the values of a,b,c ina quadratic equation a^2x+bx+c=0
print( "Note: This works only for quadratic equations\n")
print("Value of a")
a=float(input())

print("Value of b")
b=float(input())

print("Value of c")
c=float(input())


#################################################################
#takes equattion and provides it in standard form for completing the square
z=b/a
k=(z/2)**2
w=-k*a

print('\nThis is the middle of the equations check for errors:')
print(str(a)+'('+"xx +" +str(z)+"x +" + str(k)+')'+'+ '+ str(c)+ '+'+str(w))


####################################################################
#completes the square
q=c+w
if q<0:
    q_sign=''
else:
    q_sign='+'
import math
new_k=math.sqrt(k)
if b>0:
    sign='+'
if b<0:
    sign='-'
#print(" ")
#print(" ")
print("\n\nThis is the final answer")
print(str(a)+'(x'+str(sign) +str(new_k)+')^2'+str(q_sign)+str(q))

print(' ')
x_turning_point=(-b)/(2*a)
if a<0:
    print('Maximun value is '+str(x_turning_point)+ ' because a is less than 0')
else: print('Minimun value is ' +str(x_turning_point)+ ' because a is greater than 0')



