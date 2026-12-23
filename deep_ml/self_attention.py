import numpy as np


def compute_qkv(X, W_q, W_k, W_v):
    """Compute Query, Key, Value matrices from input X and weight matrices."""
    Q = np.dot(X, W_q)
    K = np.dot(X, W_k)
    V = np.dot(X, W_v)
    return Q, K, V


def softmax_cols(data_in):
    # Exponentiate all of the values
    exp_values = np.exp(data_in)
    # Sum over columns
    denom = np.sum(exp_values, axis=0)
    # Compute softmax (numpy broadcasts denominator to all rows automatically)
    softmax = exp_values / denom
    # return the answer
    return softmax


def softmax(x):
    numerator = np.exp(x)


def self_attention(Q, K, V):
    """
    Compute scaled dot-product self-attention.

    Args:
        Q: Query matrix of shape (seq_len, d_k)
        K: Key matrix of shape (seq_len, d_k)
        V: Value matrix of shape (seq_len, d_v)

    Returns:
        Attention output of shape (seq_len, d_v)
    """
    # Your code here
    Q, K, V = np.array(Q), np.array(K), np.array(V)
    seq_len, d_k = Q.shape
    seq_len, d_v = V.shape
    A = Q @ K / np.sqrt(d_k)
    print(A)
    Z = softmax_cols(A)
    print(np.sum(Z, axis=0))
    print(Z)

    # return (softmax_cols(Q@K.T)/np.sqrt(d_k))*V
    Z = Z.T @ V
    print(f"{Z.shape}")
    return Z


Q = np.array([[1, 0], [0, 1]])
K = np.array([[1, 0], [0, 1]])
V = np.array([[1, 2], [3, 4]])

output = self_attention(Q, K, V)
print(output)


# def compute_qkv(X, W_q, W_k, W_v):
#     Q = np.dot(X, W_q)
#     K = np.dot(X, W_k)
#     V = np.dot(X, W_v)
#     return Q, K, V

X = np.array([[1, 2], [1, 0]])
W_q = np.array([[1, 0], [0, 1]])
W_k = np.array([[1, 0], [0, 1]])
W_v = np.array([[1, 2], [3, 4]])

Q, K, V = compute_qkv(X, W_q, W_k, W_v)
output = self_attention(Q, K, V)
print(np.round(output, 6).tolist())
