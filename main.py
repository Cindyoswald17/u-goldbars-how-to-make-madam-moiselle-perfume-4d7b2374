import os

LINE = "Madam Moiselle: top orange, mandarin, bergamot, orange blossom; heart Turkish rose, jasmine, ylang-ylang, mimosa; base patchouli, white musk, vanilla, vetiver, tonka, opoponax. Mix 18/14/16 drops in 30ml alcohol; macerate 4wk dark. Patch-test; never neat; avoid eyes/flame."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
