from field.field_element import  FieldElement, default_prime

p=default_prime
a=FieldElement(17, p)
b=FieldElement(19, p)
c=a*b

zero=FieldElement(0, p)
one=FieldElement(1,p)

#-------DEFAULT ERROR--------
a1=FieldElement(5, p)
a2=FieldElement(p+5, p)
assert a1==a2, "default error"

#-------ADDITIVE ERROR--------
b1=FieldElement(5, p)
assert b1+zero==b1, "additive error"
assert zero+b1==b1, "additive error"

#-------MULTIPLICATIVE ERROR---------
assert b1*one==b1, "Multiplicative Error"
assert one*b1==b1, "Multiplcative Error"

#------ADDITIVE INVERSE ERROR---------
assert b1 + (-b1)==zero, "add inv error"

#------MULTIPLICATIVE INVERSE ERROR---------
assert b1!=zero
assert b1*(one/b1)==one, "mul inv error"
assert (b1/b1)==one

#-------ASSOCIATIVITY ERROR---------
assert (a + b) + c == a + (b + c), "associativity error"
assert (a * b) * c == a * (b * c), "associativity error"

#-------DISTRICUTIVITY ERROR---------
assert a * (b + c) == (a * b) + (a * c), "Distibutivity error"


#-------CROSS ADDITION ERROR---------
p2 = 2**61 - 3
x1=FieldElement(5, p)
y1=FieldElement(5, p2)
try:
    _=x1+y1
    assert False, "cross addition should fail"
except ValueError:
    pass


a = FieldElement(17, p)
b = FieldElement(19, p)
assert a * b - c == zero
print("checked")