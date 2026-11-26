import numpy as np
from keras.src.datasets import mnist

def neuralNetwork(inps, weights):
    return inps.dot(weights)

def relu(x):
    return (x > 0) * x

def reluderif(x):
    return (x > 0)

def get_error(true_prediction, prediction):
    return (true_prediction - prediction) ** 2

train_images_count = 1000
test_images_count = 10000
pixels_per_images = 28*28
digits_num = 10

(x_train, y_train),(x_test, y_test) = mnist.load_data()
train_images = x_train[0:train_images_count].reshape(train_images_count, pixels_per_images)/255
train_labels = y_train[0:train_images_count]
test_images = x_test[0:test_images_count].reshape(test_images_count, pixels_per_images)/255
test_labels = y_test[0:test_images_count]
# print(train_labels)