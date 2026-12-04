import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

from config import (
    DEFAULT_ALPHA,
    DEFAULT_BETA,
    DEFAULT_EVAPORATION_RATE,
    DEFAULT_NUM_ANTS,
    DEFAULT_NUM_ITERATIONS,
    DEFAULT_Q,
    START_INDEX,
    get_api_key,
)
from core.ant_algorithm import AntColonyOptimization
from core.matrix_utils import build_distance_matrix
from data.coordinates import fetch_coordinates
from visual.plotting import create_route_map, plot_convergence, save_route_figure

st.set_page_config(page_title="ACO Rota Optimizasyonu", layout="wide")

st.title("Isparta Kırsalı Aşı Dağıtım Rota Optimizasyonu (ACO)")
st.write(
    "Isparta il merkezinden çıkıp 15 köyü ziyaret ederek tekrar merkeze dönen en kısa rota, "
    "Google Maps sürüş mesafeleri ve Karınca Kolonisi Algoritması ile hesaplanır."
)

api_key = get_api_key()
if not api_key:
    st.error(
        "Google Maps API anahtarı bulunamadı. Lütfen `.env` veya `.streamlit/secrets.toml` "
        "dosyasına `GOOGLE_MAPS_API_KEY` değerini ekleyin."
    )
    st.stop()


@st.cache_data(show_spinner="Google Maps API üzerinden koordinatlar alınıyor...")
def load_locations(key):
    return fetch_coordinates(key)


@st.cache_data(show_spinner="Google Maps API üzerinden sürüş mesafesi matrisi hesaplanıyor...")
def load_distance_matrix(key, locations):
    return build_distance_matrix(key, locations)


st.sidebar.header("ACO Parametreleri")
num_ants = st.sidebar.slider("Karınca Sayısı", min_value=5, max_value=100, value=DEFAULT_NUM_ANTS, step=5)
num_iterations = st.sidebar.slider("İterasyon Sayısı", min_value=10, max_value=300, value=DEFAULT_NUM_ITERATIONS, step=10)
alpha = st.sidebar.slider("Alpha (Feromon Önemi)", min_value=0.1, max_value=5.0, value=DEFAULT_ALPHA, step=0.1)
beta = st.sidebar.slider("Beta (Mesafe Önemi)", min_value=0.1, max_value=5.0, value=DEFAULT_BETA, step=0.1)
evaporation_rate = st.sidebar.slider(
    "Buharlaşma Oranı", min_value=0.05, max_value=0.95, value=DEFAULT_EVAPORATION_RATE, step=0.05
)
run_button = st.sidebar.button("Algoritmayı Başlat", type="primary")

try:
    locations = load_locations(api_key)
    distance_matrix = load_distance_matrix(api_key, locations)
except Exception as exc:
    st.error(f"Google Maps API hatası: {exc}")
    st.stop()

st.subheader("Lokasyonlar")
locations_df = pd.DataFrame(locations).rename(
    columns={"name": "Lokasyon", "address": "Adres", "lat": "Enlem", "lng": "Boylam"}
)
st.dataframe(locations_df, use_container_width=True, hide_index=True)

if run_button:
    aco = AntColonyOptimization(
        distance_matrix=distance_matrix,
        num_ants=num_ants,
        num_iterations=num_iterations,
        alpha=alpha,
        beta=beta,
        evaporation_rate=evaporation_rate,
        q=DEFAULT_Q,
        start_index=START_INDEX,
    )
    best_path, best_distance, history = aco.run()
    save_route_figure(locations, best_path, save_path="figure/rota.png")
    st.session_state["aco_result"] = {
        "best_path": best_path,
        "best_distance": best_distance,
        "history": history,
    }

if "aco_result" in st.session_state:
    result = st.session_state["aco_result"]
    best_path = result["best_path"]
    best_distance = result["best_distance"]
    history = result["history"]

    st.subheader("Optimizasyon Sonucu")
    st.metric("En Kısa Toplam Mesafe", f"{best_distance:.2f} km")

    route_names = " -> ".join(locations[idx]["name"] for idx in best_path)
    st.write(f"**En Kısa Rota:** {route_names}")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**En Kısa Rota Haritası**")
        route_map = create_route_map(locations, best_path)
        st_folium(route_map, width=None, height=450, returned_objects=[])

    with col2:
        st.markdown("**İterasyonlara Göre Mesafe Değişimi**")
        conv_fig = plot_convergence(history, save_path="figure/convergence.png")
        st.pyplot(conv_fig)
