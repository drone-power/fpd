import random

fi = open("t.txt", "w")

def upd(z, zv, g, f, m, dt):
    a = f/m-g
    zv += a*dt
    z += zv*dt
    return(z, zv)

def frc(kp, kd, kp2, kd2, d, g, m, v, frm):
    fr = kp*d-kd*v+g*m-kp2*d**2-kd2*v**2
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

T = [1000.0, 20.0, 300.0, 400.0, 50.0, 300.0, 75.0, 74.3, 1437.0, 2000.0]

z = 0.0
zv = 0.0

f = 0.0
kp = 9.669
kd = 4.721
kp2 = 0.00175
kd2 = 0.40611
c = 0
mn = 1000000
ne = 0

J = [[kp, kd, kp2, kd2]]
R = []
for h in range(99):
    J.append([J[0][0]+random.random()-0.5, J[0][1]+random.random()-0.5, J[0][2]+0.01*random.random()-0.005, 0.01*J[0][3]+random.random()-0.005])

for j in range(50):
    for k in range(100):
        kp = J[k][0]
        kd = J[k][1]
        kp2 = J[k][2]
        kd2 = J[k][3]
        R.append(0)
        for target in T:
            c = 0
            z = 0.0
            zv = 0.0
            for i in range(4000):
                delta = target-z
                f = frc(kp, kd, kp2, kd2, delta, g, mass, zv, frm)
                z, zv = upd(z, zv, g, f, mass, dt)
                if chk(delta):
                    c += 1
                else:
                    c = 0
                # if not i%10:
                #     fi.write(f"{i:02}: {z} {zv} {f}\n" )
                if c >= 100:
                    fi.write(str(i-100)+"\n")
                    fi.write(str((kp, kd, kp2, kd2))+'\n')
                    R[-1] += i-100
                    break
                if i == 3999:
                    R[-1] += 1000000
            if R[-1] >= 1000000:
                break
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
        J.append([J[0][0]+random.random()-0.5, J[0][1]+random.random()-0.5, J[0][2]+0.01*random.random()-0.005, 0.01*J[0][3]+random.random()-0.005])
    R = []
    print(j, mn, ne)
    print(D)

fi.write(str(D))
fi.close()