import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/1schelling.csv", skiprows=6)
df.columns = [c.strip() for c in df.columns]
df = df.rename(columns={
    "[run number]": "run",
    "[step]": "step",
    "pct-similitud-real": "similitud_real"
})

final = df.sort_values(["run", "step"]).groupby("run").tail(1).copy()

resumen = final.groupby("umbral_similitud").agg(
    sim_media=("similitud_real", "mean"),
    sim_std=("similitud_real", "std"),
    ticks_media=("ticks", "mean"),
    ticks_std=("ticks", "std")
).reset_index()

print(resumen.to_string(index=False))

plt.figure(figsize=(7, 4.5))
plt.errorbar(
    resumen["umbral_similitud"], resumen["sim_media"],
    yerr=resumen["sim_std"], fmt="o-", capsize=4, label="%_similitud_real promedio"
)
plt.plot(resumen["umbral_similitud"], resumen["umbral_similitud"], "--", color="red", label="y = x")
plt.xlabel("umbral_similitud (%)")
plt.ylabel("%_similitud_real promedio")
plt.title("Segregacion: Umbral individual vs. Similitud real")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica1_schelling.png", dpi=150)
plt.close()

plt.figure(figsize=(7, 4.5))
plt.errorbar(
    resumen["umbral_similitud"], resumen["ticks_media"],
    yerr=resumen["ticks_std"], fmt="s-", color="darkgreen", capsize=4
)
plt.xlabel("umbral_similitud (%)")
plt.ylabel("Ticks de convergencia promedio")
plt.title("Convergencia segun umbral_similitud")
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica2_schelling.png", dpi=150)
plt.close()