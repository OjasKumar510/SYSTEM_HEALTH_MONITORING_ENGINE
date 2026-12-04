import os
import pandas as pd
import numpy as np
import keras
from keras import layers
from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler(feature_range=(-1, 1))
base_dir = os.path.dirname(os.path.abspath(__file__))
test_path = os.path.join(base_dir, "final test dataset.csv")
model_path = os.path.join(base_dir, "personal project", "LSTM_AUTOENCODER.keras")
#/Users/omdeshmukh/Desktop/VS-CODE/personal project/LSTM_AUTOENCODER.py
#scaler = StandardScaler()

df = pd.read_csv(test_path, index_col=0)
x_scaled = scaler.fit_transform(df)
x_test = df
x_test = pd.DataFrame(x_scaled, columns=df.columns, index=df.index)
seq_len = 10


def make_window(x_test, seq_len):
    final_x_test = []
    for t in range(0, x_test.shape[0] - seq_len):
        final_x_test.append(x_test.iloc[t : t + seq_len])
    return np.array(final_x_test)
final_x_test=make_window(x_test,seq_len)
model = keras.models.load_model(model_path)
x_test_predict = model.predict(final_x_test, batch_size=seq_len)

error_list=[]
def calc_mse(x_test_1,x_test_2,error_list):
    val=0
    for i in range(len(x_test_1)):
        temps=0
        for j in range(len(x_test_1[0])):
            temp=0
            for t in range(len(x_test_1[0][0])):
                temp+=(x_test_1[i][j][t]-x_test_2[i][j][t])**2
            error_list.append(temp/len(x_test_1[0][0]))
        #val+=temps/len(x_test_1[0])
    #val/=len(x_test)
    return error_list
error_list=calc_mse(final_x_test,x_test_predict,error_list)
error_list.sort()
count=12
i=len(error_list)-1
val=0
while(count>0):
    val=error_list[i]
    i=i-1
    count-=1
output_path = os.path.join(base_dir, 'threshold_value')
with open(output_path,'w') as fl:
    fl.write(str(val))
print(f"Saved threshold value {val} to {output_path}")
