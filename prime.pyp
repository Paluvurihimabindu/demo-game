import math
def is_prime(n):
   if n <= 1:
       return False
   for i in range(2, int(math.sqrt(n)) + 1):
       if n % i == 0:
           return False
   return True
# Example Usage
print(is_prime(29)) # Output: True
print(is_prime(30)) # Output: False
#printing the prime numbers
