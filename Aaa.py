# 12
l,k,n=map(int,input().split());print((n-1)//(l*k)+1,(n-1)//k%l+1)
# 13
x,y=map(float,input().split());print(0<=x<=1,not 0<=x<=1,x>0 and y>0,x>0 or y>0,max(x,y)<=0,(x>0)^(y>0),sep='\n')
# 14
import turtle as q
q.speed(0);q.hideturtle();q.tracer(0)
for j,p in ((-140,((-1,-1),(1,-1),(1,1),(-1,1))),(140,((-1,1),(1,1),(0,0)))):
 q.up();q.goto(j+40*p[0][0],40*p[0][1]);q.down();q.color('black','skyblue');q.begin_fill()
 for a,b in p[1:]+p[:1]:q.goto(j+40*a,40*b)
 q.end_fill()
 for a,b,c,d in ((-100,0,100,0),(0,-100,0,100)):
  q.up();q.goto(j+a,b);q.down();q.goto(j+c,d)
 for a,b in ((-1,0),(1,0),(0,-1),(0,1)):
  q.up();q.goto(j+40*a+3,40*b-13);q.write(a or b)
 for a,b,s in ((100,0,'x'),(0,100,'y'),(3,-13,'0')):
  q.up();q.goto(j+a,b);q.write(s)
q.update();q.done()
# 15
x,y=map(float,input().split());print(abs(y-x)<=4)
# 16
x,y,z=map(float,input().split());t=x>0;print(t);t=0 in(x,y,z);print(t);t=x==y==z;print(t)
# 17
a,b=10,20;print(a==10 or b>10,a>5 and b>5 and a<20 and b<30,not(a<15) or b>20,sep='\n')
# 18a
x=abs(int(input()));print(not((x//100+x//10%10+x%10)%2))
# 18b
a,b,c=sorted(map(float,input().split()));print(0<a<b<c<a+b)