from pymatgen.core import Structure

# 读取结构（文件名按你 structures 文件夹里的实际名字改）
structure = Structure.from_file("structures/LiFePO4.cif")

print("化学式:", structure.composition)
print("原子总数:", structure.num_sites)
print("晶胞体积 (Å³):", round(structure.lattice.volume, 3))
print("晶格参数 a, b, c (Å):", tuple(round(x, 3) for x in structure.lattice.abc))

# 找出 Li 和 Fe 的位点索引
li_idx = [i for i, site in enumerate(structure) if site.specie.symbol == "Li"]
fe_idx = [i for i, site in enumerate(structure) if site.specie.symbol == "Fe"]

print("Li 位点索引:", li_idx)
print("Fe 位点索引:", fe_idx)