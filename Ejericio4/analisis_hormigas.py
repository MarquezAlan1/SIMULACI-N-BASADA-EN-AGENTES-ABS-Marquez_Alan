import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/hormigas.csv", skiprows=6)
df.columns = [c.strip() for c in df.columns]
df = df.rename(columns={
    "[run number]": "run",
    "[step]": "step",
    "pct-fuente-a": "pct_a"
})

valores_objetivo = [0.01, 0.05, 0.10, 0.20, 0.35, 0.50]
df = df[df["tasa_evaporacion"].round(2).isin(valores_objetivo)].copy()
df["tasa_evaporacion"] = df["tasa_evaporacion"].round(2)

final = df.sort_values(["run", "step"]).groupby("run").tail(1).copy()
final["pct_b"] = 100.0 - final["pct_a"]

resumen = final.groupby("tasa_evaporacion").agg(
    comida_media=("comida_recolectada", "mean"),
    comida_std=("comida_recolectada", "std"),
    pct_a_media=("pct_a", "mean"),
    pct_a_std=("pct_a", "std"),
    pct_b_media=("pct_b", "mean")
).reset_index()

print(resumen.to_string(index=False))

plt.figure(figsize=(7, 4.5))
plt.errorbar(
    resumen["tasa_evaporacion"], resumen["comida_media"],
    yerr=resumen["comida_std"], fmt="o-", capsize=4
)
plt.xlabel("tasa_evaporacion")
plt.ylabel("Comida recolectada promedio")
plt.title("Recoleccion vs. Tasa de evaporacion")
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica1_hormigas.png", dpi=150)
plt.close()

x = range(len(resumen))
ancho = 0.38
plt.figure(figsize=(8, 4.5))
plt.bar([i - ancho / 2 for i in x], resumen["pct_a_media"], width=ancho, label="Fuente A (cercana)")
plt.bar([i + ancho / 2 for i in x], resumen["pct_b_media"], width=ancho, label="Fuente B (lejana)")
plt.xticks(x, resumen["tasa_evaporacion"])
plt.xlabel("tasa_evaporacion")
plt.ylabel("% de viajes")
plt.title("Explotacion Fuente A vs. Fuente B")
plt.legend()
plt.grid(True, axis="y")
plt.tight_layout()
plt.savefig("grafica2_hormigas.png", dpi=150)
plt.close()
