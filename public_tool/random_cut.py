import numpy as np


def random_cut(X, y, k_fold=5, seed=None):
    # 随机切片，用于CV
    # output:
    #     X_train, y_train, X_valid, y_valid

    rng = np.random.RandomState(seed)
    idx = rng.permutation(X.shape[0])
    temp_index = int(len(idx) / k_fold)
    X_train, y_train = X[idx[temp_index:]], y[idx[temp_index:]]
    X_valid, y_valid = X[idx[:temp_index]], y[idx[:temp_index]]

    return X_train, y_train, X_valid, y_valid
