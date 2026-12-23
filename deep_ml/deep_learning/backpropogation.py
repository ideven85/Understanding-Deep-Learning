"""Write a Python function that simulates a single neuron with
sigmoid activation, and implements batch backpropagation to update
 the neuron's weights and bias.
 The function should take a list of feature vectors,
  associated true binary labels, initial weights,
   initial bias, a learning rate, and the number of epochs.
   Use full-batch gradient descent: in each epoch, perform a single forward pass
   over all training examples,
   compute the MSE loss and its gradients averaged across the entire batch,
   then apply one weight and bias update per epoch.
    Record the MSE before each update (i.e., using the weights at the start of the epoch),
     so mse_values has length equal to epochs.
Return the updated weights, bias, and the list of MSE values,
 each rounded to four decimal places."""

import numpy as np


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


import math


def single_neuron_model(
    features: list[list[float]], labels: list[int], weights: list[float], bias: float
) -> (list[float], float):

    # Your code here
    probabilities = sigmoid(np.matmul(features, weights) + bias)

    labels = np.array(labels)
    mse = np.mean((probabilities - labels) ** 2)
    return probabilities, mse


def train_neuron(
    features: np.ndarray,
    labels: np.ndarray,
    initial_weights: np.ndarray,
    initial_bias: float,
    learning_rate: float,
    epochs: int,
) -> (np.ndarray, float, list[float]):
    # Your code here
    """
    Write a Python function that simulates a single neuron with sigmoid activation,
     and implements batch backpropagation to update the neuron's weights and bias.
     The function should take a list of feature vectors, associated true binary labels,
      initial weights, initial bias, a learning rate, and the number of epochs.
      Use full-batch gradient descent:

       in each epoch, perform a single forward pass over all training examples,
       compute the MSE loss and its gradients averaged across the entire batch,
       then apply one weight and bias update per epoch.
        Record the MSE before each update (i.e., using the weights at the start of the epoch), so mse_values has length equal to epochs.
       Return the updated weights, bias, and the list of MSE values, each rounded to four decimal places.
    """
    for epoch in range(epochs):
        # logits,mse_values = single_neuron_model(features.tolist(),labels.tolist(),initial_weights.tolist(),initial_bias)
        y_hat = sigmoid(features @ initial_weights.T) + initial_bias

    return updated_weights, updated_bias, mse_values


features = [[0.5, 1.0], [-1.5, -2.0], [2.0, 1.5]]
labels = [0, 1, 0]
weights = [0.7, -0.4]
bias = -0.1

print(single_neuron_model(features, labels, weights, bias))

features = [[1.0, 2.0], [2.0, 1.0], [-1.0, -2.0]]
labels = [1, 0, 0]
initial_weights = [0.1, -0.2]
initial_bias = 0.0
learning_rate = 0.1
epochs = 2
