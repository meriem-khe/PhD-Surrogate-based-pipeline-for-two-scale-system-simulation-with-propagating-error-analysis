import matplotlib.pyplot as plt
import pandas as pd

# -------------------------
# Load CSV data
# -------------------------
macro = pd.read_csv("../macro_data.csv")
micro = pd.read_csv("../micro_sliding.csv")

t_macro = macro["t[s]"]
A_macro = macro["A_sample"]

t_micro = micro["t[s]"]
phi_micro = micro["phi_rms"]

A_macro_n = A_macro / A_macro.max()
phi_micro_n = phi_micro / phi_micro.max()

plt.figure(figsize=(8, 5))
plt.plot(t_macro, A_macro_n, label="Normalized Macro A")
plt.plot(t_micro, phi_micro_n, label="Normalized Micro φ (RMS)")
plt.xlabel("Time [s]")
plt.ylabel("Normalized amplitude")
plt.legend()
plt.grid(True)
plt.tight_layout()


plt.savefig("macro_micro_phi_rms_normalized_shape.png", dpi=300, bbox_inches="tight")

plt.show()
