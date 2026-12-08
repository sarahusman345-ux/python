#TASK1
def rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

print(rectangle(5, 3))

area, perimeter = rectangle(10, 4)
print(area, perimeter)
#TASK 2
def total_marks(*marks):

    if len(marks) == 0:
        return (0, 0, 0)

    total = sum(marks)
    count = len(marks)
    average = total / count

    return (total, count, average)


print(total_marks(80, 70, 90))
print(total_marks(65))
print(total_marks())
#TASK 3
def discount_price(price, discount=10):

    final_price = price - (price * discount / 100)

    return final_price


print(discount_price(1000))
print(discount_price(1000, 25))
print(discount_price(discount=50, price=800))

#TASK 4
def is_prime(n):

    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def primes_in_range(a, b):

    primes = []

    for num in range(a, b + 1):

        if is_prime(num):
            primes.append(num)

    return primes


print(primes_in_range(10, 30))
print(primes_in_range(24, 28))

#TASK 5
x = 10
y = 1

def f():
    x = 5
    return x * 2


def g():
    global x
    x = x + 1


def h(n):
    n = n + 100
    return n


print(f())
print(x)

g()
print(x)

print(h(y))
print(y)

# TASK 6
def sum_digits(n):

    if n == 0:
        return 0

    return (n % 10) + sum_digits(n // 10)


print(sum_digits(4253))
print(sum_digits(7))

#TASK 7

def power(base, exp):

    
    if exp == 0:
        return 1

    
    return base * power(base, exp - 1)


print(power(2, 5))
print(power(5, 0))
print(power(3, 4))

#TASK 8

count = 0

def fib(n):

    global count
    count = count + 1

    if n == 0:
        return 0

    elif n == 1:
        return 1

    else:
        return fib(n - 1) + fib(n - 2)


# First 8 Fibonacci numbers
result = []

for i in range(8):
    result.append(fib(i))

print(result)


# Reset counter
count = 0

answer = fib(4)

print("fib(4) =", answer, "using", count, "calls")

# TASK 9

def rev(s):

    if len(s) == 0:
        return ""

    return rev(s[1:]) + s[0]


def is_pal(s):

    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return is_pal(s[1:-1])


print(rev("python"))

print(is_pal("madam"))
print(is_pal("level"))
print(is_pal("hello"))

#TASK 10

def bs(lst, target, lo, hi):

    if lo > hi:
        return -1

    mid = (lo + hi) // 2

    print("checking index", mid, "value", lst[mid])

    if lst[mid] == target:
        return mid

    elif target < lst[mid]:
        return bs(lst, target, lo, mid - 1)

    else:
        return bs(lst, target, mid + 1, hi)


L = [5, 12, 18, 23, 34, 47, 56, 71]

print(bs(L, 47, 0, 7))

print(bs(L, 20, 0, 7))