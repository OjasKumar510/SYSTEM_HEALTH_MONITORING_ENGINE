import pandas as pd
path1="C://Users//OJAS//OneDrive//Desktop//PROJECT_ANOMALY_DETECTOR//training_testing dataset.csv"
path2="C://Users//OJAS//OneDrive//Desktop//PROJECT_ANOMALY_DETECTOR//training_testing dataset_2.csv"
df1=pd.read_csv(path1)
df2=pd.read_csv(path2)
#dics1=df1.to_dict()
#dics2=df2.to_dict()
#key=dics2.keys()
#print(dics1)
"""
list_key=list(key)
dics_final={}
for i in range(1,len(list_key)):
    dics_final.update({list_key[i]:[]})
    for j in dics1[list_key[i]]:
        dics_final[list_key[i]].append(j)
    for j in dics2[list_key[i]]:
        dics_final[list_key[i]].append(j)
"""
col1=df1.columns
col2=df2.columns
dics_final={}
for i in range(1,len(col1)):
    dics_final.update({col1[i]:[]})
    lst1=list(df1[col1[i]])
    lst2=list(df2[col2[i]])
    for j in range(len(lst1)):
        dics_final[col1[i]].append(lst1[j])
    for j in range(len(lst2)):
        dics_final[col2[i]].append(lst2[j])
#print(len(dics_final[list(dics_final.keys())[0]]))
#print(col1[1])
#print(lst)
#print(type(col1))

df_final=pd.DataFrame(dics_final)
path_final="C://Users//OJAS//OneDrive//Desktop//PROJECT_ANOMALY_DETECTOR//final_training_testing_dataset.csv"
val=df_final.to_csv(path_final)