'''l=[1,2.0,3+4j,7,9,"abc"]
for i in l:
    if type(i)==int:
        print(i)'''


'''l=[1,2.0,3+4j,7,19,"abc",20]
for i in l:
    if type(i)==int and i>15:
        print(i)'''

'''s='R@m12Y#3'
out=''
for i in range(0,len(s)):
    if 'a'<=s[i]<='z':
        out+=chr(ord(s[i])-32)
    elif 'A'<=s[i]<='Z':
        out+=chr(ord(s[i])+32)
    else:
        out+=s[i]
print(out)'''

'''n=4
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)'''

'''s='R@m12Y#3'
for i in range(0,len(s),2):
    if 'a'<=s[i]<='z':
        print(s[i])'''

'''n=10
total=0
for i in range(1,n+1):
    total+=i
print(total)'''



'''n=10
total=0
avg=0
for i in range(1,n+1):
    total+=i
avg=total/n
print(avg)'''

'''a=[1,2,3,4,5,6]
s_e=0
s_o=0
for i in range(0,len(a)):
    if a[i]%2==0:
        s_e+=a[i]
    else:
        s_o+=a[i]
print(s_e)
print(s_o)'''


'''l1=[1,2,3,4]
l2=[2,3,4,5]
l=[]
for i in range(0,len(l1)):
    l+=[l1[i]*l2[i]]
print(l)'''

'''l1=[1,2,3,4]
l2=[2,3,4,5]
l=[]
for i in range(0,len(l1)):
    l+=[l1[i]+l2[i]]
print(l)'''

'''s="RaMaYaNa"
s1=''
s2=''
for i in range(0,len(s)):
    if 'a'<=s[i]<='z':
        s1+=s[i]
    elif 'A'<=s[i]<='Z':
        s2+=s[i]
print(s1)
print(s2)'''

'''
n=int(input('enter a number:'))
s=0
i=1
while i<n:
    if n%i==0:
        s+=i
    i+=1
if s==n:
    print('perfect nu')
else:
    print('not perfect')


n=153
d=n
p=len(str(n))
s=0
while n>0:
    digit=n%10
    s=s+digit**p
    n=n//10
print(s)
if s==d:
    print('armstrong nu')
else:
    print('not')


n=8
i=2
count=0
while i<n:
    if n%2==0:
        count+=1
    i+=1
print(count)
if count==0:
    print('prime')
else:
    print('Not')
        


i=10
s=''
while i<=50:
    if i==50:
        s=s+str(i)+'.'
    else:
        s=s+str(i)+','
    i=i+10
print(s)



l=[1,2,2+3j,4j,5]
lst=[]
i=0
while i<len(l):
    if type(l[i])==complex:
        lst+=[l[i]]
    i+=1
if len(lst)>=3:
    print(lst)
else:
    print(l)



s='apple'
sum=0
i=0
if len(s)%2!=0:
    while i<len(s):
        if i%2==0 and 'a'<=s[i]<='z':
            sum+=ord(s[i])
        i+=1
    print(sum)
else:
    print('the given string is even')
'''
#for

'''s='abcba'
st=''
for i in range(0,len(s)):
    st+=s[i]
if s==st:
    print("palindrom")
else:
    print("not a palindrom")'''


'''s='school'
st=''
for i in range(0,len(s)):
    st=s[i]+st
print(st)'''

'''l=[1,2,3,4,5,6,1,2,3,4]
l1=[]
for i in l:
    if i not in l1:
        l1+=[i]
print(l1)'''

#continue
'''
l="Python"
s=''
for i in range(0,len(l)):
    if 'a'<=l[i]<='z':
        s+=l[i]
    else:
        continue
print(s)'''

'''ps=123
while True:
    up=int(input("enter a password:-"))
    if up==ps:
        print("matching")
        break
    else:
        print("not matching reenter")
        continue'''
'''l=['abc',1,2.0,'xyz']
l1=[]
for i in range(0,len(l)):
    if type(l[i])==str:
        l1+=[l[i]]
    else:
        continue
print(l1)'''

'''s='ra1m7ya123'
for i in range(0,len(s)):
    if '0'<=s[i]<='9':
        print(s[i])
    else:
        continue'''

'''for i in range(1,11):
    if i%2==0:
        print(i)
    else:
        continue'''
#break
'''for i in range(1,11):
    if i%2==1:
        print(i)
        if i==5:
            break'''
s='malayalam'
'''s1='a'
n=3
c=0
for i in range(0,len(s)):
    if s1==s[i]:
        c+=1
        if c==n:
            print(i)
            break'''


'''n=6
for i in range(2,n+1):
    if i%2==0:
        print(i)
        break'''

'''n=10
for i in range(1,n):
    print(i)
    if i==6:
        break'''

#pass
'''for i in range(1,11):
    pass'''

    



