import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/boids.csv", skiprows=6)
df.columns = [c.strip() for c in df.columns]
df = df.rename(columns={
    "[run number]": "run",
    "[step]": "step",
    "vecinos-promedio": "vec_prom"
})

valores_objetivo = [0.0, 0.3, 0.6, 1.0, 1.5, 2.5]
df = df[df["peso_alineacion"].round(1).isin(valores_objetivo)].copy()
df["peso_alineacion"] = df["peso_alineacion"].round(1)

final = df.sort_values(["run", "step"]).groupby("run").tail(1).copy()

resumen = final.groupby("peso_alineacion").agg(
    pol_media=("polarizacion", "mean"),
    pol_std=("polarizacion", "std"),
    vec_media=("vec_prom", "mean"),
    vec_std=("vec_prom", "std")
).reset_index()

print(resumen.to_string(index=False))

plt.figure(figsize=(7, 4.5))
plt.errorbar(
    resumen["peso_alineacion"], resumen["pol_media"],
    yerr=resumen["pol_std"], fmt="o-", capsize=4
)
plt.axhline(0.85, color="red", linestyle="--", label="polarizacion = 0.85")
plt.xlabel("peso_alineacion")
plt.ylabel("Polarizacion promedio")
plt.title("Transicion Orden-Desorden en Boids")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica1_boids.png", dpi=150)
plt.close()

plt.figure(figsize=(7, 4.5))
plt.errorbar(
    resumen["peso_alineacion"], resumen["vec_media"],
    yerr=resumen["vec_std"], fmt="s-", color="purple", capsize=4
)
plt.xlabel("peso_alineacion")
plt.ylabel("Vecinos promedio")
plt.title("Agrupamiento (vecinos_promedio) vs. peso_alineacion")
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica2_boids.png", dpi=150)
plt.close()
