def r(S,s,h):
    V=1/3*h*(S+s+(S*s)**1/2)
    return V

def main():
    S=int(input('Введите площадь нижнего основания:'))
    s=int(input('Введите площадь верхнего основания:'))
    h=int(input('Введите высоту:'))
    print('Объём усеченной пирамиды:',r(S,s,h))

if __name__=="__main__":
    main()