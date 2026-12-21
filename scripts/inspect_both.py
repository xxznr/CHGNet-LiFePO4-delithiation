from pymatgen.core import Structure

for fname in ["structures/LiFePO4.cif", "structures/FePO4.cif"]:
    s = Structure.from_file(fname)
    sg = s.get_space_group_info()
    print("=" * 55)
    print("文件:", fname)
    print("化学式:", s.composition)
    print("原子数:", s.num_sites)
    print("体积 (Å³):", round(s.lattice.volume, 3))
    print("晶格 a, b, c (Å):", tuple(round(x, 3) for x in s.lattice.abc))
    print("空间群:", sg)
    fe_idx = [i for i, site in enumerate(s) if site.specie.symbol == "Fe"]
    print("Fe 位点:", fe_idx)