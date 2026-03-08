li=[1,-2,3,-4,-99,56]
i=0
pos=[]
neg=[]
while i<len(li):
    if li[i]>0:
        pos+=[li[i]]
    elif li[i]<0:
        neg+=[li[i]]
    i+=1
print("positive:-",pos,"negative:-",neg)
