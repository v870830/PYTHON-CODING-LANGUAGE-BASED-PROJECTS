def eval_poly(p,x):
    sum=0
    for power in p:
        sum=sum+p[power]*x**power
    print("the value of polynomial after evalution=",sum)
p={0:-2,2:1,3:3}
eval_poly(p,2)
# ask to teacher