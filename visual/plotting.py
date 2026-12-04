import os
import folium
import matplotlib.pyplot as plt


def create_route_map(locations, path):
    avg_lat = sum(loc["lat"] for loc in locations) / len(locations)
    avg_lng = sum(loc["lng"] for loc in locations) / len(locations)
    route_map = folium.Map(location=[avg_lat, avg_lng], zoom_start=11)

    route_coords = [[locations[idx]["lat"], locations[idx]["lng"]] for idx in path]
    folium.PolyLine(
        locations=route_coords,
        color="blue",
        weight=4,
        opacity=0.8,
    ).add_to(route_map)

    for order, idx in enumerate(path[:-1]):
        loc = locations[idx]
        color = "red" if order == 0 else "blue"
        label = f"{order}. {loc['name']}"
        folium.Marker(
            location=[loc["lat"], loc["lng"]],
            popup=f"{label}<br>{loc['address']}",
            tooltip=label,
            icon=folium.Icon(color=color, icon="info-sign"),
        ).add_to(route_map)

    return route_map


def plot_convergence(history, save_path=None):
    fig, ax = plt.subplots(figsize=(8, 4))
    iterations = list(range(1, len(history) + 1))
    ax.plot(iterations, history, color="tab:blue", linewidth=2)
    ax.set_title("İterasyonlara Göre En Kısa Mesafe")
    ax.set_xlabel("İterasyon")
    ax.set_ylabel("Toplam Mesafe (km)")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.tight_layout()

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        fig.savefig(save_path, dpi=150)

    return fig


def save_route_figure(locations, path, save_path="figure/rota.png"):
    fig, ax = plt.subplots(figsize=(8, 6))
    lngs = [locations[idx]["lng"] for idx in path]
    lats = [locations[idx]["lat"] for idx in path]
    ax.plot(lngs, lats, "-o", color="tab:blue", linewidth=2, markersize=6)
    ax.plot(lngs[0], lats[0], "o", color="tab:red", markersize=10)

    for order, idx in enumerate(path[:-1]):
        loc = locations[idx]
        ax.annotate(
            f"{order}. {loc['name']}",
            (loc["lng"], loc["lat"]),
            textcoords="offset points",
            xytext=(5, 5),
            fontsize=8,
        )

    ax.set_title("En Kısa Aşı Dağıtım Rotası (Isparta)")
    ax.set_xlabel("Boylam")
    ax.set_ylabel("Enlem")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.tight_layout()

    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    fig.savefig(save_path, dpi=150)
    plt.close(fig)
