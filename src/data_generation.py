
import numpy as np
import pandas as pd

def generate_fault_data(samples=5000, seed=42):
    np.random.seed(seed)
    data = []

    for _ in range(samples):
        fault = np.random.choice([0, 1, 2, 3, 4])

        Va, Vb, Vc = np.random.normal(1.0, 0.05, 3)
        Ia, Ib, Ic = np.random.normal(1.0, 0.05, 3)

        if fault == 1:
            Ia *= 3.0; Va *= 0.6
        elif fault == 2:
            Ia *= 2.5; Ib *= 2.5; Va *= 0.7; Vb *= 0.7
        elif fault == 3:
            Ia *= 3.0; Ib *= 3.0; Va *= 0.6; Vb *= 0.6
        elif fault == 4:
            Ia *= 4.0; Ib *= 4.0; Ic *= 4.0
            Va *= 0.5; Vb *= 0.5; Vc *= 0.5

        data.append([Va, Vb, Vc, Ia, Ib, Ic, fault])

    return pd.DataFrame(data, columns=["Va","Vb","Vc","Ia","Ib","Ic","Fault_Type"])

if __name__ == "__main__":
    df = generate_fault_data()
    df.to_csv("synthetic_fault_data.csv", index=False)
