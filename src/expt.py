d = {}
a = ['tig', 'co', 'we']
b = [1, 2, 3]


for h,g in zip(a,b):
    d[h]=g
mylist = []
for k,v in d.items():
    mylist.append((v,k))

mylist_sorted = sorted(mylist, reverse=True)
print(mylist_sorted[:2])
# print(d.get('tig'))
# newlist = []
# for (k,v) in mylist_sorted:
