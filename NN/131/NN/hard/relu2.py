import numpy as np

def neuralNetwork(inps, weights):
    return inps.dot(weights)

def relu(x):
    return (x > 0) * x

def reluderif(x):
    return (x > 0)

def get_error(true_prediction, prediction):
    return (true_prediction - prediction) ** 2
inps = np.array([[15,10],
                 [15,15],
                 [15,20],
                 [25,10]])

true_predictions = np.array([[10,20,15, 20]]).T
layer_hid_size = 3
layer_in_size = len(inps[0])
layer_out_size = len(true_predictions[0])
learning_rate = 0.00001
num_epochs = 1000
np.random.seed(100)
weights_h = 2 * np.random.random((layer_in_size, layer_hid_size)) - 1
weights_out = 2 * np.random.random((layer_hid_size, layer_out_size)) - 1

for epoch in range(num_epochs):
    layer_out_error = 0
    for inp in range (len(inps)):
        layer_in = inps[inp:inp+1]
        layer_hid = relu(layer_in.dot(weights_h))
        layer_out = layer_hid.dot(weights_out)
        layer_out_error += np.sum(layer_out - true_predictions[inp:inp+1])**2
        layer_out_delta = true_predictions[inp:inp+1] - layer_out
        layer_hid_delta = layer_out_delta.dot(weights_out.T)*reluderif(layer_hid)
        weights_out += learning_rate * layer_hid.T.dot(layer_out_delta)
        weights_h += learning_rate * layer_in.T.dot(layer_hid_delta)
        print("Predictions: %s, True predictions: %s" % (layer_out, true_predictions[inp:inp + 1]))

    print("Errors: %.4f" % layer_out_error)
    print("-------------")



