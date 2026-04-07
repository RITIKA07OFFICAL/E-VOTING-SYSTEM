import pandas as  pd
import numpy as np

def generate_data(n=1000):
    data={
        "user_id":np.random.randint(1,300,n),
        "device_id":np.random.randint(1,50,n),
        "ip_address":np.random.randint(1,100,n),
        "time":np.random.randint(0,24,n),
        "is_fraud":np.random.randint(0,2,n)
    }
    return pd.DataFrame(data)

df=generate_data()
df.to_csv("voting_data.csv",index=False)
print("Dataset Created Successfully!!!")
