import numpy as np

class Tensor(object): #создаем класс Tensor, наследуем от object
    def __init__(self, data, creators=None, operation_on_creation=None,  autograd=False, id=None):
        self.data = np.array(data)
        self.creators = creators
        self.operation_on_creation = operation_on_creation
        self.grad = None  # предварительное объявление поля градиента
        self.autograd = autograd
        # нам нужна информация о всех дочерних элементах тензора, т.е. элементах в создании которых участвовал данный тензор
        self.children = {}  # создаем словарь
        # если id пустой, то мы его генерируем
        if id is None:
            id = np.random.randint(0, 1000000000)
        self.id = id

        # проверяем есть ли для нашего тензора создатели и если есть, то сообщаем им о себе, добавляя в словарь дочерних элементах
        if creators is not None:
            for creator in creators:
                if self.id not in creator.children:
                    creator.children[self.id] = 1
                else:
                    creator.children[self.id] += 1  # если мы уже сообщади о себе, то просто увеличиваем количество детей от этого id

    def __add__(self, other):# объявим функцию сложения, которая будет возвращать новый тензор, как сумму двух тензоров
        if self.autograd and other.autograd:
            return Tensor(self.data + other.data, [self, other], "+", True)
        return Tensor(self.data + other.data)

    def __sub__(self, other):
        if self.autograd and other.autograd:
            return Tensor(self.data - other.data, [self, other], "-", True)
        return Tensor(self.data - other.data)

    def __mul__(self, other):
        if self.autograd and other.autograd:
            return Tensor(self.data * other.data, [self, other], "*", True)
        return Tensor(self.data * other.data)

    def __neg__(self):
        # При операции отрицания в функцию передается только объект, который должен стать отрицательным
        if self.autograd:
            return Tensor(self.data * -1, [self], "-1", True)
        return Tensor(self.data * -1)

    def __str__(self):# функция нужна для удобного вывода в консоль
        return str(self.data.__str__())

    def sum(self, axis):  # axis - это ось, по которой будем проводить суммирование
        if self.autograd:
            return Tensor(self.data.sum(axis), [self], "sum", True)  # вызываем операцию sum из библиотеки numpy
        return Tensor(self.data.sum(axis))

    def expand(self, axis, count_copies):  # функция расширения
        transpose = list(range(0, len(self.data.shape)))  # записываем индексы элементов тензора с заданной размерностью
        transpose.insert(axis, len(self.data.shape))  # В зависимости от выбранной оси количество элементов тензора будет в начале списка (нулевая ось) или вторым элементом списка (единичная ось). Данный кортеж необходим для дальнейшего транспонирования по осям
        expand_shape = list(self.data.shape) + [count_copies]  # определяем размерность будущего тензора после расширения
        expand_data = (self.data.repeat(count_copies).reshape(expand_shape))  # повторяем элементы тензора заданное количество раз и преобразуем к рассчитанной размерности
        expand_data = expand_data.transpose(transpose)  # в случае нулевой оси производим транспонирование в соответствии с кортежем, иначе не надо его производить.
        print(expand_data)

    # реализуем функцию обратного распространения при операции "+". Данная операция характеризуется неизменным градиентом. В случае другой операции градиент необходимо пересчитать
    def backward(self, grad=None, grad_origin=None):  # grad-origin - это тензор, созданный благодаря текущему тензору
        if self.autograd:
        # если градиент пустой, то мы создаем тензор, состоящий из одних единиц с размерностью data
            if grad is None:
                grad = Tensor(np.ones_like(self.data))
            if grad_origin is not None:
                if (self.children[grad_origin.id]) > 0:
                    self.children[grad_origin.id] -= 1
            if self.grad is None:
                self.grad = grad
            else:
                self.grad += grad  # суммируем старое и новое значения градиентов
            # теперь мы должны выполнить проверки и произвести вычисления
            if self.creators is not None and (self.check_grads_from_children() or grad_origin is None):

                if self.operation_on_creation == "+":  #
                    self.creators[0].backward(self.grad, self)
                    self.creators[1].backward(self.grad, self)

                elif self.operation_on_creation == "-":  # добавляем еще одно условие
                    self.creators[0].backward(self.grad, self)  # для уменьшаемого передаем производную со знаком +
                    self.creators[1].backward(self.grad.__neg__(), self)  # для вычитаемого передаем производную со знаком -

                elif self.operation_on_creation == "-1":  # добавляем еще одно условие
                    self.creators[0].backward(self.grad.__neg__(), self)  # делаем инверсию градиента

                elif self.operation_on_creation == "*":  # добавляем еще одно условие
                    self.creators[0].backward(self.grad * self.creators[1], self)
                    self.creators[1].backward(self.grad * self.creators[0], self)  #


    def check_grads_from_children(self):  # функция возвращает true когда все градиенты детей получены
        for id in self.children:
            if self.children[id] != 0:
                return False
            return True


a_1 = Tensor([[1,2,3], [4,5,6]])
a_2 = a_1.sum(0)
a_3 = a_1.sum(1)
print(a_2)

print(a_2.expand(1,2))


