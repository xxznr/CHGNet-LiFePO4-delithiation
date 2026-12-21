import os
import csv
import numpy as np
from copy import deepcopy

from chgnet.model.model import CHGNet
from chgnet.model import StructOptimizer
from pymatgen.core import Structure

# 1. 加载模型和弛豫器
chgnet = CHGNet.load()
relaxer = StructOptimizer()

# 2. 读取原始 LFP 结构
base = Structure.from_file("structures/LiFePO4.cif")
li_idx = [i for i, site in enumerate(base) if site.specie.symbol == "Li"]
print("Li 位点索引:", li_idx)

# 3. 各档位要删除的 Li 索引（每次都从原始结构重新拷贝再删）
remove_plan = {
    0: [],
    1: [0],
    2: [0, 2],
    3: [0, 1, 2],
    4: [0, 1, 2, 3],
}

os.makedirs("results", exist_ok=True)
rows = []

for n_remove, remove_idx in remove_plan.items():
    print("=" * 55)
    structure = deepcopy(base)
    if remove_idx:
        structure.remove_sites(remove_idx)

    x = (len(li_idx) - n_remove) / len(li_idx)
    print(f"删除 {n_remove} 个 Li,  Li_x = {x:.2f},  原子数 {structure.num_sites}")

    # 4. 弛豫到平衡
    result = relaxer.relax(structure, verbose=False)
    final = result["final_structure"]

    # 5. 对弛豫后结构做预测
    pred = chgnet.predict_structure(final)
    energy = float(pred["e"])
    fmax = float(np.abs(pred["f"]).max())
    smax = float(np.abs(pred["s"]).max())

    # 按元素重新找 Fe 位点（删 Li 后索引会变）
    fe_idx = [i for i, site in enumerate(final) if site.specie.symbol == "Fe"]
    fe_magmom = [round(float(pred["m"][i]), 3) for i in fe_idx]

    row = {
        "n_remove_Li": n_remove,
        "Li_x": round(x, 2),
        "num_sites": final.num_sites,
        "volume_A3": round(final.lattice.volume, 3),
        "a": round(final.lattice.abc[0], 3),
        "b": round(final.lattice.abc[1], 3),
        "c": round(final.lattice.abc[2], 3),
        "energy_eV_per_atom": round(energy, 4),
        "max_force_eV_A": round(fmax, 4),
        "max_stress_GPa": round(smax, 4),
        "Fe_magmom": fe_magmom,
    }
    rows.append(row)
    print(row)

# 6. 结果写入 CSV
with open("results/delithiation_results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

print("\n结果已保存到 results/delithiation_results.csv")