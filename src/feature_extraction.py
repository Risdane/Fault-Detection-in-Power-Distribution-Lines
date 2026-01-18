
import pandas as pd

def extract_features(df):
    df = df.copy()
    df["V_mean"] = df[["Va","Vb","Vc"]].mean(axis=1)
    df["V_std"] = df[["Va","Vb","Vc"]].std(axis=1)
    df["V_min"] = df[["Va","Vb","Vc"]].min(axis=1)
    df["V_max"] = df[["Va","Vb","Vc"]].max(axis=1)
    df["I_mean"] = df[["Ia","Ib","Ic"]].mean(axis=1)
    df["I_std"] = df[["Ia","Ib","Ic"]].std(axis=1)
    df["I_min"] = df[["Ia","Ib","Ic"]].min(axis=1)
    df["I_max"] = df[["Ia","Ib","Ic"]].max(axis=1)
    df["V_imbalance"] = df[["Va","Vb","Vc"]].std(axis=1) / df["V_mean"]
    df["I_imbalance"] = df[["Ia","Ib","Ic"]].std(axis=1) / df["I_mean"]
    return df

if __name__ == "__main__":
    df = pd.read_csv("synthetic_fault_data.csv")
    df = extract_features(df)
    df.to_csv("processed_fault_data.csv", index=False)
