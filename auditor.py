from pathlib import Path
import json
import numpy as np
import pandas as pd

def profile(df):
    report={
        "rows":int(len(df)),
        "columns":int(len(df.columns)),
        "duplicate_rows":int(df.duplicated().sum()),
        "columns_detail":{}
    }
    for col in df.columns:
        s=df[col]
        detail={
            "dtype":str(s.dtype),
            "missing_count":int(s.isna().sum()),
            "missing_pct":round(float(s.isna().mean()*100),2),
            "unique_count":int(s.nunique(dropna=True))
        }
        if pd.api.types.is_numeric_dtype(s):
            detail.update({
                "min":None if s.dropna().empty else float(s.min()),
                "max":None if s.dropna().empty else float(s.max()),
                "mean":None if s.dropna().empty else round(float(s.mean()),3)
            })
            if s.notna().sum() >= 4:
                q1,q3=s.quantile([.25,.75])
                iqr=q3-q1
                detail["iqr_outlier_count"]=int(((s < q1-1.5*iqr)|(s > q3+1.5*iqr)).sum())
        report["columns_detail"][str(col)]=detail
    return report

def main():
    Path("data").mkdir(exist_ok=True)
    # Deliberately imperfect sample data to demonstrate audit findings.
    df=pd.DataFrame({
        "customer_id":[101,102,103,104,104,106,107,108],
        "age":[25,31,None,44,44,150,29,35],
        "city":["Vadodara","Surat","Ahmedabad",None,None,"Rajkot","Surat","Vadodara"],
        "annual_income":[350000,520000,410000,620000,620000,9000000,480000,None],
        "signup_date":["2024-01-03","2024-02-12","2024-03-01","not-a-date","not-a-date","2024-05-09","2024-06-15","2024-07-21"]
    })
    df.to_csv("data/sample_customers.csv",index=False)
    report=profile(df)
    Path("reports").mkdir(exist_ok=True)
    Path("reports/profile.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
    print("\\nPotential business-rule checks:")
    print("Age outside 0-110:",int((~df.age.between(0,110)).sum()))
    parsed=pd.to_datetime(df.signup_date,errors="coerce")
    print("Unparseable signup dates:",int(parsed.isna().sum()))

if __name__=="__main__":
    main()
