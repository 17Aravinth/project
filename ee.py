func=[]
for i in range (3):
    func.append(lambda :i)
for f in func:
    print(f())