# assert :

my_list=[2,4,6,9,10]
                            # AssertionError: i found an odd-one1. output
for password in my_list:
    assert password %2 ==0, f"i found an odd-one{password}"



age = int(input("Enter the age value :"))

if age < 0 :
    raise ValueError ("age must be greater then zero")


    
# Recursion : facotrial prblm :
'''  
def fact(number):
    if number == 0 or number == 1 :
        return 1
    else:
        return number * fact(number-1)

a=fact(5)
print(a)


# odd or even :

def odd_even(number):
    if number %2 == 0:
        return f"even:{number}"
    else:
        return f"odd:{number}"

b=odd_even(10)
print(b)'''
