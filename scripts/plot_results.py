import csv
import ast

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 1. 读取脱锂结果 CSV
rows = []
with open("results/delithiation_results.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        fe_mag = ast.literal_eval(r["Fe_magmom"])  # 把字符串列表转回数字
        rows.append({
            "x": float(r["Li_x"]),
            "volume": float(r["volume_A3"]),
            "a": float(r["a"]),
            "b": float(r["b"]),
            "c": float(r["c"]),
            "fe_mag_mean": sum(fe_mag) / len(fe_mag),
        })

# 按 Li 含量从高到低排序
rows.sort(key=lambda d: d["x"])
xs = [r["x"] for r in rows]

# 图 1：体积 vs 脱锂比例
plt.figure()
plt.plot(xs, [r["volume"] for r in rows], "o-")
plt.xlabel("Li content x in Li_xFePO4")
plt.ylabel("Volume (Å^3)")
plt.title("Volume vs delithiation")
plt.grid(alpha=0.3)
plt.savefig("results/volume_vs_x.png", dpi=150, bbox_inches="tight")
plt.close()

# 图 2：Fe 平均磁矩 vs 脱锂比例
plt.figure()
plt.plot(xs, [r["fe_mag_mean"] for r in rows], "s-", color="C1")
plt.xlabel("Li content x")
plt.ylabel("Mean Fe magmom (μ_B)")
plt.title("Fe magnetic moment vs delithiation")
plt.grid(alpha=0.3)
plt.savefig("results/fe_magmom_vs_x.png", dpi=150, bbox_inches="tight")
plt.close()

# 图 3：晶格参数 a / b / c vs 脱锂比例
plt.figure()
plt.plot(xs, [r["a"] for r in rows], "o-", label="a")
plt.plot(xs, [r["b"] for r in rows], "s-", label="b")
plt.plot(xs, [r["c"] for r in rows], "^-", label="c")
plt.xlabel("Li content x")
plt.ylabel("Lattice parameter (Å)")
plt.title("Lattice parameters vs delithiation")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("results/lattice_vs_x.png", dpi=150, bbox_inches="tight")
plt.close()

print("三张图已保存到 results/ 文件夹")