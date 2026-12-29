weather=(1,0,0,0,1,1,0)
sunny=0
rainy=0
for i in range(0,7):
    if weather[i]==0:
        rainy+=0
    else:
        sunny+=0
if sunny>rainy:
    print("good weather")
else:
    print("bad weather")