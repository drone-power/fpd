import random

fi = open("t.txt", "w")

def upd(z, zv, g, f, m, dt):
    a = f/m-g
    zv += a*dt
    z += zv*dt
    return(z, zv)

def frc(kp, kd, d, g, m, v, frm):
    fr = kp*d-kd*v+g*m
    if fr < 0:
        fr = 0
    elif fr > frm:
        fr = frm
    return fr

def chk(delta):
    return abs(delta) < 0.05

mass = 1.0
g = 9.81
dt = 0.01
frm = 200.0

target = 30.0

z = 0.0
zv = 0.0

f = 0.0
kp = 38.0
kd = 36.9
c = 0
mn = 1000000
ne = 0

J = [[kp, kd]]
R = []
for h in range(99):
    J.append([J[0][0]+20*random.random()-10, J[0][1]+20*random.random()-10])

for j in range(100):
    for k in range(100):
        kp = J[k][0]
        kd = J[k][1]
        for i in range(4000):
            delta = target-z
            f = frc(kp, kd, delta, g, mass, zv, frm)
            z, zv = upd(z, zv, g, f, mass, dt)
            if chk(delta):
                c += 1
            else:
                c = 0
            # if not i%10:
            #     fi.write(f"{i:02}: {z} {zv} {f}\n" )
            if c >= 100:
                fi.write(str(i-100)+"\n")
                fi.write(str((kp, kd))+'\n')
                R.append(i-100)
                c = 0
                z = 0.0
                zv = 0.0
                break
            if i == 3999:
                R.append(1000000)
                c = 0
                z = 0.0
                zv = 0.0
    fi.write("\n")
    ne = 0
    fi.write(str(R[:])+'\n')
    for t in range(100):
        if mn > R[t]:
            mn = R[t]
            ne = t
    fi.write(str((mn, ne))+'\n')
    D = J[ne][:]
    J = []
    J.append(D)
    for h in range(99):
        J.append([J[0][0]+20*random.random()-10, J[0][1]+20*random.random()-10])
    R = []
    print(mn, ne)
    print(D)

fi.write(str(D))
fi.close()