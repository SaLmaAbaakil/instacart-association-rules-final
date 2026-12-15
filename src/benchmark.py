import gc, time, tracemalloc
import pandas as pd

def benchmark(algo, df, min_support):
    gc.collect()
    t0 = time.perf_counter()
    res = algo(df, min_support=min_support, use_colnames=True)
    elapsed = time.perf_counter() - t0
    n_itemsets = len(res)
    del res; gc.collect()

    tracemalloc.start()          # run séparé : tracemalloc ralentit le code
    res = algo(df, min_support=min_support, use_colnames=True)
    peak_mb = tracemalloc.get_traced_memory()[1] / 1024**2
    tracemalloc.stop()
    del res; gc.collect()
    return {"min_support": min_support, "itemsets": n_itemsets,
            "time_s": round(elapsed, 2), "peak_MB": round(peak_mb, 1)}

def run_grid(algos, df, grid):
    rows = []
    for s in grid:
        for name, algo in algos.items():
            rows.append({"algo": name, **benchmark(algo, df, s)})
    return pd.DataFrame(rows)