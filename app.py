from pathlib import Path
import json
import pandas as pd
import streamlit as st
from auditor import profile

st.set_page_config(page_title="Data Quality Auditor",layout="wide")
st.title("Automated Data Quality Auditor")
st.write("Upload a CSV to inspect completeness, uniqueness, types and numeric outliers.")
uploaded=st.file_uploader("Choose a CSV file",type=["csv"])
if uploaded:
    try:
        df=pd.read_csv(uploaded)
    except Exception as exc:
        st.error(f"Could not read CSV: {exc}")
        st.stop()
    report=profile(df)
    a,b,c=st.columns(3)
    a.metric("Rows",f"{report['rows']:,}")
    b.metric("Columns",f"{report['columns']:,}")
    c.metric("Duplicate rows",f"{report['duplicate_rows']:,}")
    detail=[]
    for name,stats in report["columns_detail"].items():
        detail.append({"column":name,**stats})
    st.subheader("Column profile")
    st.dataframe(pd.DataFrame(detail),use_container_width=True,hide_index=True)
    st.subheader("Preview")
    st.dataframe(df.head(20),use_container_width=True)
    st.download_button("Download JSON report",json.dumps(report,indent=2),"data_quality_report.json","application/json")
else:
    st.info("Upload a CSV to generate a profile. To inspect the included example, run `python auditor.py`.")
