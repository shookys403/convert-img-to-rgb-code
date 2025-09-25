import streamlit as st
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

st.title("Converter Image to RGB Code")

Gambar = st.file_uploader("Gambarnya kak?", type=["jpg", "png", "jpeg"])

if Gambar is not None:
    img = Image.open(Gambar)
    st.image(img, caption="Gambar wes masuk!", use_container_width=True)

    
    img_array = np.array(img)
    pixels = img_array.reshape(-1, 3)

    k = st.number_input("Banyak warna : ", min_value=1, max_value=20, value=5, step=1)
    kmeans = KMeans(n_clusters=k)
    kmeans.fit(pixels)
    colors = kmeans.cluster_centers_.astype(int)

    st.subheader("Kode RGB : ")
    st.write(colors)

    fig, ax = plt.subplots(1, figsize=(8, 2))
    for i, color in enumerate(colors):
        ax.add_patch(plt.Rectangle((i, 0), 1, 1, color=np.array(color)/255))
    ax.set_xlim(0, len(colors))
    ax.set_ylim(0, 1)
    ax.axis("off")
    st.pyplot(fig)
    