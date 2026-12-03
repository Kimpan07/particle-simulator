from view import *
from model import *
R = 7
p1 = to_canvas_coords(canvas, Vec(-R, R))
p2 = to_canvas_coords(canvas, Vec(R, -R))
canvas.create_oval(p1.x, p1.y, p2.x, p2.y, outline="gray", fill="", width=2)

n = 10
particles = []
for i in range(n):
    theta = i*2*math.pi/(2*n)
    u = Vec(math.cos(theta),math.sin(theta))
    pos = 5 * u
    vel = -1 * u 
    particles.append(Particle(1,pos,vel,0.2))

def circular_arena(dt, particles, k, R):
    for p in particles:
        a=Vec.get_coords(p.position)
        x=a[0]
        y=a[1]
        r=math.sqrt(x**2+y**2)
        if r>R:
            f=Vec.__rmul__(p.position, k*(R-r)/r)
            Particle.apply_force(p,dt,f)
        else:
            pass

def force(dt, particles):
    circular_arena(dt, particles, k=100000, R=7)
    
simulation_loop(force, 0.00003, particles)


