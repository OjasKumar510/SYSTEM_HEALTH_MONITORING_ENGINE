import os
import pandas as pd
import numpy as np
import keras
from keras import layers
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler(feature_range=(-1, 1))
#base_dir = os.path.dirname(os.path.abspath(__file__))
path ="//Users//omdeshmukh//Desktop//VS-CODE//personal project//final_training_testing_dataset.csv"
paths ="//Users//omdeshmukh//Desktop//VS-CODE//personal project//LSTM_AUTOENCODER.keras"
#/Users/omdeshmukh/Desktop/VS-CODE/personal project/LSTM_AUTOENCODER.py
#scaler = StandardScaler()

df = pd.read_csv(path, index_col=0)
x_scaled = scaler.fit_transform(df)
x_train = df
x_train = pd.DataFrame(x_scaled, columns=df.columns, index=df.index)
seq_len = 10


def make_window(x_train, seq_len):
    final_x_train = []
    for t in range(0, x_train.shape[0] - seq_len):
        final_x_train.append(x_train.iloc[t : t + seq_len])
    return np.array(final_x_train)


final_train_vals = make_window(x_train, seq_len)
inputs = keras.Input(shape=(seq_len, x_train.shape[1]))
encoder = layers.LSTM(64, return_sequences=True)(inputs)
decoder = layers.LSTM(x_train.shape[1], return_sequences=True)(encoder)
model = keras.Model(inputs=inputs, outputs=decoder)
model.compile(optimizer="adam", loss="mse")
model.fit(final_train_vals, final_train_vals, batch_size=20, epochs=500)
model.save(paths)
