import math
import turtle


ag = turtle.Turtle()
ag.color('blue')
dg = turtle.Turtle()
dg.color('red')
wn = turtle.Screen()
#wn.setup(width=800, height=600)

side_length = 10
long_diag = side_length * math.sqrt(4 + 2 * math.sqrt(2)) # R
medium_diag = side_length * (1 + math.sqrt(2)) # 2r
incircle_radius = side_length / 2 * (1 + math.sqrt(2)) #r

'''for i in range(8):
    dg.forward(side_length)
    dg.left(360 / 8)
for i in range(15):
    dg.up()
    dg.forward(side_length / 2)
    r = side_length / 2 * (1 + math.sqrt(2))
    side_length += 10
    r_new = side_length / 2 * (1 + math.sqrt(2))
    move = (r_new - r)
    dg.right(90)
    dg.forward(move)
    dg.right(90)
    dg.forward(side_length / 2)
    dg.left(180)
    dg.down()
    for j in range(8):
        dg.forward(side_length)
        dg.left(360 / 8)
'''

t = turtle.Turtle()
t.speed(0)
side = 1

for k in range(4):
    t.forward(side)
    t.right(90)

for j in range(300):
    t.up()
    t.forward(1)
    last_side = side
    side += 1
    t.left(90)
    t.forward((side - last_side) / 2)
    t.right(95)
    t.down()
    for i in range(4):
        t.forward(side)
        t.right(90)







wn.exitonclick()

#  l = 50 * √(4 + 2√2) for longest diagonal in an octagon
# r = m/2 = a/2 * (1 + √2) for circle inside oct
#Short diagonal s = a * √(2 + √2)
# Medium diagonal m = a * (1 + √2) 1

