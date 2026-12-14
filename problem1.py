#reads a list and returns True if all elements in the list are less than 6 and False otherwise
def for_for_all(some_list):
"""
class example
def maxval(some_list):
  max_val= None
  for val in some_list:
    if val > max_val:
      max_val = val
  return max_val
  
>>> for_for_all([1, 5, 3, 4])
True
>>> for_for_all([2, 4, 5, 1])
True
>>> for_for_all([4, 5, 6, 0])
False
>>> for_for_all([5, 3, 7, 5])
False
"""

result = True
for i in some_list:
  if (i<6)==False:
    result = False
return result

#  reads a list and returns True if at least one element in the list is less than 6 and False otherwise
def for_for_some(some_list):
"""
>>> for_for_some([9, 4,6, 8])
True
>>> for_for_some([3, 6, 7, 2])
True
>>> for_for_some([12, 9, 8, 10])
False
>>> for_for_some([13, 8, 11, 10])
False
"""
result = False
for i in some_list:
  if i<6:
    result=True
return result
