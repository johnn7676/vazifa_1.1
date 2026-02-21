#s=input()
#a,b=map(int,input().split())
#c=a-1
#d=a+b
#kk=s[c:d]
#print(kk)
#s=input()
#kk=input()
#print(s.count(kk))
s=input()
kk=input()
c=0
for i in range (len(s)-len(kk)):
    if(s[i:i+len(kk)]==kk):
        c+=1
print(c)