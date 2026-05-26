'''
l=[[1,2],[3,4],[5,6]]
m=list(map(lambda x: x.append(5),l))
print(l)
print(m)
'''

'''
l=[1,2,3,4,5,6,7,8]
m=list(filter(lambda x:x%2==0,l))
print(m)

'''

'''
l=[1,2,3,4,5,6,7,8]
m=list(filter(lambda x:x%2,l))
print(m) 
'''

'''
l=[1,2,3,4,5,6,7,8]
l=[3,6,1,2,5,9,12,16]
m=list(filter(lambda x:x%3,l))
print(m)

'''

s="hello"
s=list(filter(lambda x:x not in "AEIOU" "aeiou",s))
print(s)