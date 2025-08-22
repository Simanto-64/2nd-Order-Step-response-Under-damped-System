import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
#given value
zeta= 0.1
wn= 5
t= np.linspace(0,10,500)
#formula
wd=wn*np.sqrt(1-zeta**2)
phi=np.arccos(zeta)
y=1-(1/np.sqrt(1-zeta**2))*np.exp(-zeta*wn*t)*np.sin(wd*t+phi)
#2 types of needed figure
fig, (ax1, ax2)=plt.subplots(1,2,figsize=(13,5))
ax1.set_xlim(-.5, 3)
ax1.set_ylim(-.6, .6)
ax1.set_title(' Under-damped Spring Mass Damping System ')
ax1.set_aspect('equal')
ax1.axis('off')
# Add signature
fig.text(0.02, 0.02, 'Subel@Simanto (8/22/2025)',
         ha='left', va='bottom',
         fontsize=10, color='black', alpha=1)

#1st_figure_operation
#left wall
ax1.plot([-0.5,0],[-0.5,-0.5], lw=2 , color='black')
#spring
line_spring,=ax1.plot([],[], lw=3, color='red')
#damper
damper=plt.Rectangle((0, -0.05), 0.5, 0.1, fc='gray', ec= 'black')
ax1.add_patch(damper)
line_damper,= ax1.plot([],[], lw=2, color = 'black')
#mass
mass=plt.Rectangle((1,-0.25),0.4,0.5, fc='blue')
ax1.add_patch(mass)

#2nd figure operation
ax2.set_xlim(0,10)
ax2.set_ylim(0,2)
ax2.set_title('2nd Order Under-damped Step Response curve')
ax2.set_xlabel('time(s)')
ax2.set_ylabel('Response, y(t)')
ax2.grid(True)
ax2.axhline(1, color='red', linestyle='-.', label= 'final value= 1' )
(line_resp ,)= ax2.plot([],[], lw=2, color='blue', label=f'ζ={zeta}, wn ={wn}')
(point_resp,)= ax2.plot([],[], 'ro', markersize='6')
ax2.legend()

def init():
    line_spring.set_data([],[])
    line_damper.set_data([],[])
    mass.set_x(1)
    line_resp.set_data([],[])
    point_resp.set_data([],[])
    return line_spring, line_damper, mass, line_resp, point_resp

def update(frame):
    disp=y[frame]
    line_resp.set_data(t[:frame], y[: frame])
    point_resp.set_data([t[frame]],[y[frame]])
# spring update
    spring_x=np.linspace(0, 1+ disp, 20)
    spring_y = 0.1*np.sin(10*np.pi*spring_x/(1+disp)) if disp > 0 else np.zeros_like(spring_x)
    line_spring.set_data(spring_x, spring_y)
#damper update
    damper_start=[0.5,0]
    damper_end=[1+disp, 0]
    line_damper.set_data([damper_start[0], damper_end[0]], [damper_start[1], damper_end[1]])
#mass update
    mass.set_x(1+disp)


    return line_spring, line_damper, line_resp, point_resp, mass
anim=FuncAnimation(fig, update, frames=len(t), init_func=init, interval=15, blit=True)
anim.save('2nd Order Underdamped Step Response curve .mp4', writer='ffmpeg', fps=15)
plt.show()




