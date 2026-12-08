from math import sin, tan, log, pi

A, B = 0, pi/6
YA, YB = 2, 2.5-0.5*log(3)

def exact(x):
    s = sin(x)
    return s+2-s*log((1+s)/(1-s))

def f(x, y, z):
    return tan(x)*z-2*y

def integrate(n, eta):
    h = (B-A)/n
    x = [A+i*h for i in range(n+1)]
    y, z = [YA], eta
    for t in x[:-1]:
        v = y[-1]
        k1, l1 = z, f(t,v,z)
        k2 = z+h*l1/2
        l2 = f(t+h/2,v+h*k1/2,z+h*l1/2)
        k3 = z+h*l2/2
        l3 = f(t+h/2,v+h*k2/2,z+h*l2/2)
        k4 = z+h*l3
        l4 = f(t+h,v+h*k3,z+h*l3)
        y.append(v+h*(k1+2*k2+2*k3+k4)/6)
        z += h*(l1+2*l2+2*l3+l4)/6
    return x,y


def shooting(n, eps=1e-12):
    e0, e1 = 0.0, 2.0
    r0 = integrate(n,e0)[1][-1]-YB
    for _ in range(100):
        x,y = integrate(n,e1)
        r1 = y[-1]-YB
        if abs(r1) < eps:
            return x,y,e1
        if abs(r1-r0) < 1e-15:
            raise ValueError('Нулевой знаменатель метода секущих')
        e0,e1,r0 = e1,e1-r1*(e1-e0)/(r1-r0),r1
    raise RuntimeError('Метод стрельбы не сошелся')


def sweep(a,b,c,d):
    n = len(b)
    p,q = [0.0]*n,[0.0]*n
    p[0],q[0] = -c[0]/b[0],d[0]/b[0]
    for i in range(1,n):
        den = b[i]+a[i]*p[i-1]
        p[i] = -c[i]/den
        q[i] = (d[i]-a[i]*q[i-1])/den
    y = [0.0]*n
    y[-1] = q[-1]
    for i in range(n-2,-1,-1):
        y[i] = p[i]*y[i+1]+q[i]
    return y


def finite_difference(n):
    h = (B-A)/n
    x = [A+i*h for i in range(n+1)]
    a,b,c,d = ([0.0]*(n+1) for _ in range(4))
    b[0]=b[n]=1
    d[0],d[n]=YA,YB
    for i in range(1,n):
        a[i]=1+h*tan(x[i])/2
        b[i]=-2+2*h*h
        c[i]=1-h*tan(x[i])/2
    return x,sweep(a,b,c,d)


def main():
    n = int(input('Число интервалов (например 10): ') or '10')
    if n < 2:
        raise ValueError('Нужно минимум два интервала')
    x,y,eta = shooting(n)
    _,fine,eta2 = shooting(2*n)
    print(f'Стрельба: eta(h)={eta:.12f}, eta(h/2)={eta2:.12f}')
    for name,p,coarse,small in [('Стрельба',4,y,fine),('Конечные разности',2,finite_difference(n)[1],finite_difference(2*n)[1])]:
        print('\n',name,'p =',p)
        print('x        y(h)          y(h/2)        exact         error(h)      Runge(h/2)')
        for i,t in enumerate(x):
            print(f'{t:7.4f} {coarse[i]:14.9f} {small[2*i]:14.9f} {exact(t):14.9f} {abs(coarse[i]-exact(t)):12.3e} {abs(small[2*i]-coarse[i])/(2**p-1):12.3e}')
        print('Max error h:',max(abs(v-exact(t)) for t,v in zip(x,coarse)))


if __name__ == '__main__':
    main()
