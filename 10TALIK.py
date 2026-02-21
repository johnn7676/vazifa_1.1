# 1
# s=input()
# upper=0
# lower=0
# for c in s:
#     if (c.isupper()):
#         upper+=1
#     else:
#         lower+=1
# if (upper>lower):
#     print(s.upper())
# else:
#     print(s.lower())
# n=int(input())
# # # # # 2
# # # # # # # n,k=map(int,input().split())
# # # # # # # for i in range(k):
# # # # # # #     if (n%10==0):
# # # # # # #         n=n//10
# # # # # # #     else:
# # # # # # #         n=n-1
# # # # # # # print(n)
# # # # # 3
# # # # # # # # s=input()
# # # # # # # # a=0
# # # # # # # # d=0
# # # # # # # # for c in s:
# # # # # # # #     if (c=='A'):
# # # # # # # #         a+=1
# # # # # # # #     else:
# # # # # # # #         d+=1
# # # # # # # # if (a>d):
# # # # # # # #     print("Anton")
# # # # # # # # elif (d>a):
# # # # # # # #     print("Danik")
# # # # # # # # else:
# # # # # # # #     print("Friendship")
# # # # # 4
# # # # # # # s=input()
# # # # # # # t=input()
# # # # # # # rev=""
# # # # # # # for i in range(len(s)-1, -1, -1):
# # # # # # #     rev+=s[i]
# # # # # # # if (rev==t):
# # # # # # #     print("YES")
# # # # # # # else:
# # # # # # #     print("NO")
# # # # # 5
# # # # # # n,h=map(int,input().split())
# # # # # # a=list(map(int,input().split()))
# # # # # # w=0
# # # # # # for x in a:
# # # # # #     if (x>h):
# # # # # #         w+=2
# # # # # #     else:
# # # # # #         w+=1
# # # # # # print(w)
# # # # # 6
# # # # # y=int(input())
# # # # # while True:
# # # # #     y+=1
# # # # #     s=str(y)
# # # # #     if (s[0]!=s[1] and s[0]!=s[2] and s[0]!=s[3] and s[1]!=s[2] and s[1]!=s[3] and s[2]!=s[3]):
# # # # #         print(y)
# # # # #         break
# # # # # 7
# # # # n=int(input())
# # # # a=list(map(int,input().split()))
# # # # if (1 in a):
# # # #     print("HARD")
# # # # else:
# # # #     print("EASY")
# # # # 8
# # # n=int(input())
# # # if (n%2==0):
# # #     print(n//2)
# # # else:
# # #     print(-(n+1)//2)
# # # 9
# # a=list(map(int,input().split()))
# # b=len(set(a))
# # print(4-b)
# # 10
# a=input()
# b=input()
# r=""
# for i in range(len(a)):
#     if (a[i]!=b[i]):
#         r+="1"
#     else:
#         r+="0"
# print(r)    