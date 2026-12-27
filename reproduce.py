"""Rebuild tables and figures from the distributed observations, without altering the snapshot."""
import csv, gzip, math, os, shutil, subprocess, sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Do not disable assertions.")
root = Path(__file__).resolve().parent
os.chdir(root)
out = Path("reproduction")
out.mkdir(exist_ok=False)
for folder in ("data/processed","results","figures"):
    (out/folder).mkdir(parents=True)
shutil.copytree("scripts",out/"scripts",ignore=shutil.ignore_patterns("__pycache__"))
for stem in ("taipei_daily_tmin","taipei_6hourly_temperature","mongolian_high_events","mongolian_high_track_duration"):
    f=Path("data/processed")/(stem+".csv")
    shutil.copyfile(f,out/f)
f=Path("data/processed/taipei_hourly_temperature.csv")
with gzip.open(str(f)+".gz","rb") as source,(out/f).open("xb") as dest:
    shutil.copyfileobj(source,dest)
shutil.copyfile("results/stage6_alignment.csv",out/"results/stage6_alignment.csv")
steps="05 06 07 07b 07c 07d 08b 08d 09 09c 09b 09d 09e 10 10b 10c 10d 10e 11 11b 11c 11d 11e 11f 12 12b 12c 12d 12e 12f 12g 12i 12j 12k 12l"
for step in steps.split():
    script,=Path("scripts").glob(step+"_*.py")
    print("Running",script,flush=True)
    subprocess.run([sys.executable,str(script)],cwd=out,check=True)

def same(a,b):
    if a==b:return True
    try:return math.isclose(float(a),float(b),abs_tol=1e-9,rel_tol=1e-8)
    except ValueError:return False
for name in ("cold_surge_thresholds","stage9_anomaly_composite","stage10_welch_ttest","stage11_chi_square","stage12_welch_ttest","stage12_pearson_correlation","stage12s_main_table","stage12s_logistic_regression"):
    f=Path("results")/(name+".csv")
    with f.open(encoding="utf-8-sig") as a,(out/f).open(encoding="utf-8-sig") as b:
        x,y=list(csv.reader(a)),list(csv.reader(b))
        assert len(x)==len(y) and all(len(m)==len(n) and all(same(v,w) for v,w in zip(m,n)) for m,n in zip(x,y)),name
print("Eight reference tables matched.")

