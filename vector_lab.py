#
class vector:
    #создаем инициализатор
    def __init__(self, *args):
        self.coord = list(args)

    #считаем размерность пространства с которым мы работаем
    def __len__(self):
        return len(self.coord)
    
    #сложение векторов тут мы используем i чтобы скокать по элементам 
    def __add__(self, other:'vector'): 

        if len(self) != len(other):
            print("Разные размерности векторов, подберите одинаковые")
        else:
            return vector([self.coord[i] + other.coord[i] for i in range (len(self))])
        
    #разность, тот же прицип
    def __sub__(self, other: 'vector'):
        if len.self != len.coord:
            print("Разные размерности векторов, подберите одинаковые")
            return vector([self.coord[i] - other.coord[i] for i in range (len(self))])
    
    #умножение так же, но уже для одного вектора
    def __mul__(self, r:float):
        res =[]
        for i in range (len(self)):
            mul1 = self.coord[i] * r
        res.append(mul1)
        return vector (res)  

    #умножение наоборот
    def __rmul__(r:float, self):
        res =[]
        for i in range (len(self)):
         mul1 =  r * self.coord[i] 
        res.append(mul1)
        return vector (res)  

    #деление на число
    def __truediv__(self, v:float):
        res_1 =[]

        if v == 0:
            print("Ошибка")
        else:
            for i in range (len(self)):
                 trdiv = self.coord[i] / v
                 res_1.append (trdiv)
            return vector (res_1)
    
    #обратное
    def __neg__(self):
        res_2 = []
        for i in range (len(self)):
            neg_1 = self.coord[i] * (-1)
            res_2.append (neg_1)
        return vector (res_2)

    #длина вектора
    def __abs__(self):
        res_3 = 0
        for i in range (len(self)):
            res_3 += self.coord[i] **2
        return res_3**0.5

    #сравнение векторов
    def __eq__(self, other: 'vector'):
        return self.coord == self.other

    #хэширование
    def __hash__(self):
        s = "".join(str(x) for x in self.coord)
        return hash(s)

    #обращаемся к элементу из координат
    def __getitem__(self, key):
        return self.coord[key]

    #итерация, грубо говоря работать со списком 
    def __iter__(self):
        return iter(self.coord) 
    
    #скалярное произведение
    def dot(self, other: 'vector'):
        if len(self) == len(other):
            print("Ошибка")
        else:
            return vector ([self.coord[i] * self.other[i] for i in range(len(self))])

    #   норм
    def norm(self):
        l= []
        for i in range (len(self)):
            a = self.coord[i] / self.__abs__
            l.append(a)
        return(l)







