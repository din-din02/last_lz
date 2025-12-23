def r(star,sun):
    a=lambda star,sun: (star/sun)**1/2
    return a(star,sun)

def main():
    star=int(input('Введите светимость звезд:'))
    sun=3.86*10**33
    print('Средний радиус обитаемой зоны в астрономических единицах:',r(star,sun))
    b=r(star,sun)*149597870700
    print('Средний радиус обитаемой зоны в метрах:',b)

if __name__=="__main__":
    main()