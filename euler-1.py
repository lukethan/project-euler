'''
If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6, and 9. The sum of these multiples is 23.

Find the sum of all the multiples of 3 or 5 below 1000.
'''

test_set = {1,1,2,3}
print(f"If this prints 1,2,3 rather than 1,1,2,3 then this is the correct instantiation of a set: {test_set}" )

multiples = set()

def super_cool_recursion(factor, max_number, counter):
#    print(factor)
#    print(max_number)
#    print(counter + factor)
    # while counter + factor < max_number: was the one that wouldnt work. max number 1000 with factor of 3 has 2^333 calls
    if counter + factor < max_number:
        # print(f"current factor = {factor} /n current counter = {counter} /n current sum = {counter + factor}")
        resultant = counter + factor 
        multiples.add(resultant)
        counter = counter + factor
        super_cool_recursion(factor, max_number, counter)
    return (multiples)


super_cool_recursion(3,1000,0)
super_cool_recursion(5,1000,0)
print(sum(multiples)) 


'''
Here is the AI explanation of what the while loop is doing with a max number 10 and factor of 3:

    call A (counter=0)
  loop: add 3 → call B (counter=3)
          loop: add 6 → call C (counter=6)
                  loop: add 9 → call D (counter=9) → nothing left, returns
                  C's loop done, returns
          B's loop keeps going: add 9 → call (counter=9) → returns
          B's loop done, returns
  A's loop keeps going: add 6 → call (counter=6)
                                  loop: add 9 → call → returns
  A's loop keeps going: add 9 → call → returns

'''
