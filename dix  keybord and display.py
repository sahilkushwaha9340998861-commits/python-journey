x={}
print('how many elements',end='')
n=int(input())
for i in range (n):
    print('enter key:',end='')
    k=input()
    print('enter values :',end='')
    v=input ()
    x.update({k:v})
    print('the dictionary is',x)
