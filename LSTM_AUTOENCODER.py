import pandas as pd
import numpy as np
import keras
from keras import layers 
path="C://Users//OJAS//OneDrive//Desktop//PROJECT_ANOMALY_DETECTOR//final_training_testing_dataset.csv"
paths="C://Users//OJAS//OneDrive//Desktop//PROJECT_ANOMALY_DETECTOR//LSTM_AUTOENCODER"
df=pd.read_csv(path)
x_train=df.to_numpy()
seq_len=10
def make_window(x_train,seq_len):
    final_x_train=[]
    for t in range(0,(x_train.shape)[0]-seq_len):
        lists=list(x_train.iloc(t:t+seq_len+1))
        final_x_train.append(lists)
    return np.array(final_x_train)
final_train_vals=make_window(x_train,seq_len)
inputs=keras.Input(shape=(seq_len,22))
encoder=layers.LSTM(64,return_sequences=True)(inputs)
decoder=layers.LSTM(22,return_sequences=True)(encoder)
model=keras.Model(inputs=inputs,outputs=decoder)
model.compile(optimizer='adam',loss='mse')
model.fit(final_train_vals,final_train_vals,batch_size=20,epochs=500)
model.save(paths)
