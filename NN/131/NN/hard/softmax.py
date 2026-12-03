import numpy as np

def neuralNetwork(inps, weights):
    return inps.dot(weights)

def relu(x):
    return (x > 0) * x

def reluderif(x):
    return (x > 0)

def sigmoid(x):
    return 1/(1+np.exp(-x))

def sigmoid_deriv(x):
    return x*(1-x)

def softmax(x):#здесь x - это целый вектор
    exp = np.exp(x) #Рассчитываем экспоненту для входного вектора
    return exp/np.sum(exp, axis=1, keepdims=True)

def get_error(true_prediction, prediction):
    return (true_prediction - prediction) ** 2

x = np.array([
    [0,0,0,0], # 0
    [0,0,0,1], # 1
    [0,0,1,0], # 2
    [0,0,1,1], # 3
    [0,1,0,0], # 4
    [0,1,0,1], # 5
    [0,1,1,0], # 6
    [0,1,1,1], # 7
    [1,0,0,0], # 8
    [1,0,0,1]  # 9
])
# массив правильных ответов
y = np.array([
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    ])

#задаем параметры нейронной сети
input_size = len(x[0])
hidden_size = 15 # увеличим количество нейронов на скрытом слое
output_size = len(y[0])

#фиксируем генератор случайных чисел
np.random.seed(1)
weight_hid = np.random.uniform(size=(input_size, hidden_size))
weight_out = np.random.uniform(size=(hidden_size, output_size))

learning_rate = 0.1
epochs = 1000 #простые вычисления и обучение построим на всем наборе входных данных

for epoch in range(epochs):
    layer_hid = sigmoid(np.dot(x, weight_hid))
    layer_out = softmax(np.dot(layer_hid, weight_out))
    error = get_error(layer_out, y)
    layer_out_delta = (layer_out - y)/len(layer_out)
    layer_hidden_delta = layer_out_delta.dot(weight_out.T) * sigmoid_deriv(layer_hid)
    # подгоняем веса
    weight_out -= learning_rate * layer_hid.T.dot(layer_out_delta)
    weight_hid -= learning_rate * x.T.dot(layer_hidden_delta)
    # каждую 1000 эпоху будем выводить ошибку
    if epoch % 1000 == 0:
        error = np.mean(error)
        print(f"Epoch: {epoch}, Error: {error}")


def predict(inp):
    layer_hid = sigmoid(inp.dot(weight_hid))
    layer_out = (layer_hid.dot(weight_out))
    print(layer_out)
    return np.argmax(layer_out)

for inp in x:
    print("------------------------------------")
    print(f"Предсказанная цифра для {inp}:", predict(np.array([inp])))

