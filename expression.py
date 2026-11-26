"""Field-restricted assortativity of B- and T-marker-dominant segmented cells."""

import numpy as np
import pandas as pd
from analysis import BASE, SECTIONS, neighbours
from inputs import source, OUT

B = ["Cd19", "Cd79a", "Ms4a1"]
T = ["Cd3d", "Cd3e", "Cd3g"]


def main():
    rng = np.random.default_rng(279)
    rows = []
    for section in SECTIONS:
        prefix = BASE + "GSE336618_" + section
        ids = ["fov", "cell_ID"]
        coords = pd.read_csv(
            source(prefix + "_metadata_file.csv.gz"),
            usecols=ids + ["CenterX_local_px", "CenterY_local_px"],
        )
        exp = pd.read_csv(source(prefix + "_exprMat_file.csv.gz"), usecols=ids + B + T)
        d = coords.merge(exp, on=ids, validate="one_to_one")
        b = d[B].sum(1)
        t = d[T].sum(1)
        d["state"] = np.sign(b - t)
        d = d[(d.state != 0) & (np.maximum(b, t) >= 2)]
        for field, g in d.groupby("fov"):
            if len(g) < 12:
                continue
            z = g.state.to_numpy()
            nn = neighbours(g[["CenterX_local_px", "CenterY_local_px"]].to_numpy(), 8)
            obs = (z[:, None] == z[nn]).mean()
            sims = []
            for _ in range(39):
                shuffled = rng.permutation(z)
                sims.append((shuffled[:, None] == shuffled[nn]).mean())
            rows.append(
                [
                    section,
                    field,
                    len(g),
                    (z > 0).sum(),
                    (z < 0).sum(),
                    obs,
                    np.mean(sims),
                    obs - np.mean(sims),
                ]
            )
    df = pd.DataFrame(
        rows,
        columns=[
            "section",
            "field",
            "labelled",
            "B_dominant",
            "T_dominant",
            "same_state_edge_fraction",
            "null_mean",
            "excess",
        ],
    )
    df.to_csv(OUT / "neighbour_enrichment.csv", index=False)
    df.groupby("section").agg(
        fields=("field", "size"),
        labelled=("labelled", "sum"),
        median_excess=("excess", "median"),
    ).to_csv(OUT / "section_enrichment.csv")


if __name__ == "__main__":
    main()
