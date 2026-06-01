import math
import turtle


ag = turtle.Turtle()
ag.color('blue')
dg = turtle.Turtle()
dg.color('red')
dg.pensize(2)
wn = turtle.Screen()
wn.setup(width=800, height=600)

draw_length = 10
long_diag = draw_length * math.sqrt(4 + 2 * math.sqrt(2)) # R
medium_diag = draw_length * (1 + math.sqrt(2)) # 2r
incircle_radius = draw_length / 2 * (1 + math.sqrt(2)) #r


# Long Diagonal = 50 * √(4 + 2√2) for longest diagonal in an octagon
# R (Circle ouside oct) = Long diagonal /2
# Short diagonal s = a * √(2 + √2)
# Medium diagonal m = a * (1 + √2) 1
# r(circle inside oct)  = medium_diag / 2

