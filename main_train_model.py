"""
    train the GMM_HMM and XGB_HMM model
    then generate the state_proba
    then train the LSTM model
"""

# deterministic seeding for reproducibility
import os
import random
import numpy as np
import tensorflow as tf
from config import SEED

os.environ['PYTHONHASHSEED'] = str(SEED)
os.environ['TF_DETERMINISTIC_OPS'] = '1'
random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)

from train_model.train_HMM_model import train_HMM_model
from train_model.train_LSTM_model import train_LSTM_model

if __name__ == '__main__':

    n_states = 3
    train_HMM_model(n_states)

    train_LSTM_model()
