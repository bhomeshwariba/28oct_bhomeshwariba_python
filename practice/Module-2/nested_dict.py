stdata={'id':[1,2,3],
        'name':['bhumi','veer','het'],
        'sub':['python','php','java']}

#print(stdata)
#print(stdata['name'])
#print(stdata['name'][0])

"""for i in stdata.items():
    print(i)"""


for i,j in stdata.items():
    print(i,j[0])