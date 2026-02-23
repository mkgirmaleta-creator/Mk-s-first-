n=int(input())
a=list(map(int, input().split()))
l=0
cl=0
ml=0

for r in range(1,n):
    if a[r-1]>a[r]:
        l=r
        cl=0
    cl+=1
    ml=max(ml, cl)

print(ml)

