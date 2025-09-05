import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from io import BytesIO

st.set_page_config(page_title="Heatmap Generator", layout="wide")

st.title("🔥 Interactive Heatmap Generator")

# File upload
uploaded_file = st.file_uploader("📂 Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("### Data Preview", df.head())

    st.sidebar.header("⚙️ Settings")

    # Column selectors
    x_col = st.sidebar.selectbox("X-axis column", df.columns)
    y_col = st.sidebar.selectbox("Y-axis column", df.columns)
    val_col = st.sidebar.selectbox("Value column", df.columns)

    # Color map options
    all_cmaps = plt.colormaps()
    cmap = st.sidebar.selectbox("Choose color map", sorted(all_cmaps))

    # Figure size
    fig_w = st.sidebar.slider("Figure Width", 5, 20, 10)
    fig_h = st.sidebar.slider("Figure Height", 5, 20, 8)

    # Pivot data
    heatmap_data = df.pivot_table(
        index=y_col, columns=x_col, values=val_col, aggfunc="mean"
    )

    # Draw heatmap
    st.write("### Heatmap")
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    sns.heatmap(heatmap_data, cmap=cmap, ax=ax, cbar_kws={'label': val_col})
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    st.pyplot(fig)

    # Download button
    buf = BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight")
    st.download_button(
        label="📥 Download Heatmap as PNG",
        data=buf.getvalue(),
        file_name="heatmap.png",
        mime="image/png"
    )

else:
    st.info("👆 Upload a CSV file to start.")