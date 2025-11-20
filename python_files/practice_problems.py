#   Lincoln Anderson


def not_string(str):
    """
    Given a string, return a new string where "not" has been added to the front.
    However, if the string already begins with "not", return the string unchanged.
    not_string("cat") returns "notcat"
    not_string("not") returns not
    """
    if(str[:3] == 'not'):
        return str
    return "not"+str




def swap(lst):
    """
    Given a list, find the minimum element in the list and swap it with the first
    element in the list. Return the list.
    swap([5,4,3,2,1]) returns [1, 4, 3, 2, 5]
    """
    if min(lst)==lst[0]:
        return lst
    indexo=lst.index(min(lst))
    first=min(lst)
    lst[indexo]=lst[0]
    lst[0]=first
    return lst

def count_spaces(string):
    """
    Use comprehension to count the number of spaces in a string.
    *** Important: your code must use comprehensions and should not be more than
    two lines of code including the return statement ***
    count_spaces("the cow jumped over the moon") returns 5
    """
    return string.count(' ')

def sum67(nums):
    '''
    Return the sum of the numbers in the array, except ignore sections 
    of numbers starting with a 6 and extending to the next 7 
    (every 6 will be followed by at least one 7). 
    Return 0 for no numbers.
    sum67([1, 2, 2]) â†’ 5
    sum67([1, 2, 2, 6, 99, 99, 7]) â†’ 5
    sum67([1, 1, 6, 7, 2]) â†’ 4
    '''
    total = 0
    count = 0
    skipping = False

    while count < len(nums):
        if nums[count] == 6:
            skipping = True
        elif nums[count] == 7 and skipping:
            skipping = False
        elif not skipping:
            total += nums[count]
        count += 1

    return total
def minmaxdiff(nums):
    """
    Given an array length 1 or more of ints, return the difference between the largest
    and smallest values in the array.
    minmaxdiff([1,2,3,4,5]) returns 4
    """
    return max(nums)-min(nums)
    

print('not_string("cat") expected: notcat')
print('not_string("cat") actual:', not_string("cat"))

print('swap([5,4,3,2,1]) expected: [1, 4, 3, 2, 5]')
print('swap([5,4,3,2,1]) actual:',swap([5,4,3,2,1]))

print('count_spaces("the cow jumped over the moon") expected: 5')
print('count_spaces("the cow jumped over the moon") actual:', count_spaces("the cow jumped over the moon"))

print('sum67([1, 2, 2, 6, 99, 99, 7]) expected: 5')
print('sum67([1,2,2]) actual:', sum67([1, 2, 2, 6, 99, 99, 7]))

print('minmaxdiff([1,2,3,4,5]) expected: 4')
print('minmaxdiff([1,2,3,4,5]) actual:',minmaxdiff([1,2,3,4,5]))