# Task (7/12): Draw on canvas
from tkinter import *
from model import *
import time 



root = Tk()
canvas = Canvas(root, bg="white", width=800, height=600)
canvas.pack()

# o = canvas.create_oval(80, 30, 140, 150, fill="blue")

#canvas.update_idletasks() # <-- add this line if you see a blank window!

# input()


# Task (8/12): Define a new function to_canvas_coords(canvas, u)


def to_canvas_coords(canvas, u):
    y_scale=canvas.winfo_reqheight()/20      #får ut hur hög canvasen är i pixlar samt skalar om
    H=canvas.winfo_reqheight()
    W=canvas.winfo_reqwidth()
    # x_scale=W/H*y_scale  Behövs ej blev fel
    y_coords=H/2-u.y*y_scale
    x_coords=W/2+u.x*y_scale
    vec=Vec(x_coords,y_coords)
    return vec


    

#######################################
### NB. Task 9 is done in model.py. ###
#######################################

# Task (10/12): Define a new function move_oval_to(o, u1, u2)

def move_oval_to(canvas, o, u1, u2):
    position1= to_canvas_coords(canvas, u1)
    position2= to_canvas_coords(canvas, u2)
    x1=position1.x
    y1=position1.y
    x2=position2.x
    y2=position2.y
    canvas.coords(o,x1,y1,x2,y2)

# Task (11/12): Define a new function create_oval(canvas, particle)


def create_oval(canvas, particle):
    u1,u2=Particle.bounding_box(particle)
    x1=u1.x
    y1=u1.y
    x2=u2.x
    y2=u2.y
    o=canvas.create_oval(x1,y1,x2,y2,fill="blue")
    move_oval_to(canvas, o,u1,u2)
    return o



# Task (12/12): Define a function simulation_loop(f, timestep, particles)


def simulation_loop(f, timestep, particles):
    ovals=[]
    #t=0
    for i in range(len(particles)):
        ovals.append(create_oval(canvas, particles[i]))
    last_update = time.time()
    # canvas.update
    while True:
        #t=t+1
        f(timestep,particles)
        for p in particles:
            Particle.inertial_move(p,timestep)

        if time.time()-last_update>1/100:
            i=0
            for i in range(len(particles)):
                u1,u2=Particle.bounding_box(particles[i])
                move_oval_to(canvas,ovals[i],u1,u2)
            canvas.update()
            last_update=time.time()
        else:
            pass



            
            
