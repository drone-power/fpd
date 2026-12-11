import matplotlib.pyplot as plt

kp = 1.663
kd = 2.332

mass = 1.0
g = 9.81
dt = 0.01
frm = 200.0
target = 256.0

z = 0.0
zv = 0.0


time_history = []
z_history = []


for i in range(2000):
    delta = target - z
    f = kp * delta - kd * zv + g * mass
    
    if f < 0:
        f = 0
    elif f > frm:
        f = frm
        
    a = f/mass - g
    zv += a * dt
    z += zv * dt
    

    time_history.append(i * dt)
    z_history.append(z)


plt.figure(figsize=(10, 6))
plt.plot(time_history, z_history, color='blue', linewidth=2, label='Высота дрона')
plt.axhline(y=target, color='red', linestyle='--', label=f'Цель ({target} м)')

plt.title('Полет дрона с PD-регулятором')
plt.xlabel('Время (секунды)')
plt.ylabel('Высота (метры)')
plt.grid(True)
plt.legend()

plt.show()