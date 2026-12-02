import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/trafico.csv", skiprows=6)
df.columns = [c.strip() for c in df.columns]
df = df.rename(columns={
    "[run number]": "run",
    "[step]": "step",
    "velocidad-promedio": "vel_prom",
    "flujo-vehicular": "flujo"
})

final = df.sort_values(["run", "step"]).groupby("run").tail(1).copy()
final["densidad"] = final["num_coches"] / 100.0

resumen = final.groupby(["p_frenado", "num_coches", "densidad"]).agg(
    vel_media=("vel_prom", "mean"),
    vel_std=("vel_prom", "std"),
    flujo_media=("flujo", "mean"),
    flujo_std=("flujo", "std")
).reset_index()

print(resumen.to_string(index=False))

plt.figure(figsize=(7, 4.5))
for p, grp in resumen.groupby("p_frenado"):
    plt.errorbar(grp["densidad"], grp["vel_media"], yerr=grp["vel_std"], fmt="o-", capsize=4, label=f"p_frenado = {p}")
plt.xlabel("Densidad vehicular")
plt.ylabel("Velocidad promedio")
plt.title("Velocidad promedio vs. Densidad")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica1_trafico.png", dpi=150)
plt.close()

plt.figure(figsize=(7, 4.5))
for p, grp in resumen.groupby("p_frenado"):
    plt.errorbar(grp["densidad"], grp["flujo_media"], yerr=grp["flujo_std"], fmt="s-", capsize=4, label=f"p_frenado = {p}")
plt.xlabel("Densidad vehicular")
plt.ylabel("Flujo vehicular promedio")
plt.title("Diagrama Fundamental: Flujo vs. Densidad")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica2_trafico.png", dpi=150)
plt.close()
