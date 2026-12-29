import os

TEXT = 'Whisk flour, egg, milk and a pinch of salt into a silky batter, rest it ten minutes, then ladle into a buttered pan and flip once the edges bubble — golden outside, cloud-soft inside.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
