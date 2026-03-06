def f(x):
    y=x**2/2
    return y


a=0
b=3
n=4
deltaX=(b-a)/n

Area=0
x=a
while x<b:
    Area+=deltaX*f(x)
    x+=deltaX

trueArea=((b**3/6)-(a**3/6))
print(f"the area under the curve is {Area}as exact true area is {trueArea}")