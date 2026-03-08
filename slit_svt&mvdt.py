lt=[1,'apple',12.0,{1,2,3},('a','b','c')]
i=0
svdt=[]
mvdt=[]
while i<len(lt):
    if type(lt[i]) in [int,float,complex,bool]:
        svdt+=[lt[i]]
    else:
        mvdt+=[lt[i]]
    i+=1
print("svdt:-",svdt,"mvdt:-",mvdt)
