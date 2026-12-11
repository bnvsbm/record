set1 = {'chips', 'fruit', 'juice', 'biscuits', 'cake'}
set1.add('chocolate')
print(set1)

set2 = {'milk', 'brownie', 'fruit', 'chocolate'}
print(set1.intersection(set2))

import array
a = array.array('i',[5,7,8,9,7,18,5])
b = array.array('i',[10,11,13,17,10,11,15])
a.insert(1,11)
print(a)
print(a.count(7))
a.reverse()
print(a)