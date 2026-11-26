# Does CD45 fluorescence cluster among neighbouring cells in lymph node sections?

Five sections contributed 978,455 segmented-cell records. For eight neighbours, section medians of within-field Moran’s I ranged from 0.172 to 0.617. The corresponding shuffled-field medians were close to zero.

![Does CD45 fluorescence cluster among neighbouring cells in lymph node sections?](results/lymphnode_maps.png)

## Study design

Build a separate k-nearest-neighbour graph per field from local pixel coordinates. Analyze log1p CD45 fluorescence because this channel occurs in all five metadata exports. Exclude fields under 12 cells or with zero intensity variance. Compare k=4 and k=8 with 39 within-field permutations per setting.

Section and field are the reporting units. Shared CD45 intensity is a descriptive spatial endpoint. No independent follicular-compartment labels or validated animal-level holdout enter this analysis. The figure uses a separate colour scale per field.

## Reproduce

Use Python 3.12 from this directory in a fresh virtual environment. The analysis downloads the cited public inputs on its first run. Set `BSC_CACHE` to reuse an existing private cache. The offline tests run with the core dependencies.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
python verify.py
python analysis.py
python expression.py
```

The checksum command verifies the committed release. Reruns can change benchmark timings, compressed file timestamps and rendered graphics.

## Data and results

- [Primary results](results/spatial_controls.csv)
- [All output tables and figures](results/)
- [Input provenance and checksums](data/sources.json)
- [Protocol](docs/protocol.md)
- [Original data or method](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE336618)

The MIT license covers repository code. Original datasets, model weights and structural coordinates retain the terms of their providers. Only aggregate results are redistributed here.


An independent RNA analysis joins coordinates and counts on section, field and cell ID. Compare B-marker and T-marker dominance over eight-neighbour graphs after excluding ties and cells with fewer than two counts in the dominant panel. The median excess of same-state edges above permutation expectation ranges from −0.010 to 0.113 across sections. [Section-level enrichment](results/section_enrichment.csv).
