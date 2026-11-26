"""Within-field spatial autocorrelation of segmented-cell CD45 fluorescence."""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import cKDTree
from inputs import source, OUT

BASE = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE336nnn/GSE336618/suppl/"
SECTIONS = ["LymphnodeV112", "W19", "W38", "X19", "X38"]


def neighbours(xy, k):
    idx = cKDTree(xy).query(xy, k=k + 1)[1]
    return np.array([row[row != i][:k] for i, row in enumerate(idx)])


def main():
    rng = np.random.default_rng(42)
    rows, audit = [], []
    fig, axes = plt.subplots(1, 5, figsize=(14, 3.4))
    for ax, section in zip(axes, SECTIONS):
        cells = pd.read_csv(source(BASE + f"GSE336618_{section}_metadata_file.csv.gz"))
        cells = cells.dropna(
            subset=["CenterX_local_px", "CenterY_local_px", "Mean.CD45"]
        )
        audit.append([section, len(cells), cells.fov.nunique()])
        for field, group in cells.groupby("fov", sort=True):
            if len(group) < 12:
                continue
            xy = group[["CenterX_local_px", "CenterY_local_px"]].to_numpy()
            z = np.log1p(group["Mean.CD45"].to_numpy())
            z -= z.mean()
            if np.mean(z * z) == 0:
                continue
            for k in (4, 8):
                nn = neighbours(xy, k)

                def score(values):
                    return np.mean(values * values[nn].mean(axis=1)) / np.mean(
                        values**2
                    )

                null = [score(rng.permutation(z)) for _ in range(39)]
                rows.append(
                    [section, field, len(z), k, score(z), np.mean(null), np.std(null)]
                )
        field = cells.fov.value_counts().idxmax()
        g = cells[cells.fov == field]
        ax.scatter(
            g.CenterX_local_px,
            g.CenterY_local_px,
            c=np.log1p(g["Mean.CD45"]),
            s=8,
            linewidths=0,
            cmap="viridis",
        )
        ax.set_title(f"{section}\nfield {field}")
        ax.set_aspect("equal")
        ax.set_axis_off()
    fig.suptitle(
        "CD45 intensity within the most populated field of each section (local colour scale)"
    )
    fig.tight_layout()
    fig.savefig(OUT / "lymphnode_maps.png", dpi=170)
    pd.DataFrame(audit, columns=["section", "cells", "fields"]).to_csv(
        OUT / "sample_audit.csv", index=False
    )
    pd.DataFrame(
        rows,
        columns=["section", "field", "cells", "k", "morans_I", "null_mean", "null_sd"],
    ).to_csv(OUT / "spatial_controls.csv", index=False)


if __name__ == "__main__":
    main()
