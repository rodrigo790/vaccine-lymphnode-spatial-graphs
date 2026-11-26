# Analysis protocol

## Question

Does CD45 fluorescence cluster among neighbouring cells in lymph node sections?

## Population, analysis and validation

Build a separate k-nearest-neighbour graph per field from local pixel coordinates. Analyze log1p CD45 fluorescence because this channel occurs in all five metadata exports. Exclude fields under 12 cells or with zero intensity variance. Compare k=4 and k=8 with 39 within-field permutations per setting.

## Interpretation and scope

Section and field are the reporting units. Shared CD45 intensity is a descriptive spatial endpoint. No independent follicular-compartment labels or validated animal-level holdout enter this analysis. The figure uses a separate colour scale per field.

## Primary output

[spatial_controls.csv](../results/spatial_controls.csv)

## Source

[Study or method](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE336618)


An independent RNA analysis joins coordinates and counts on section, field and cell ID. Compare B-marker and T-marker dominance over eight-neighbour graphs after excluding ties and cells with fewer than two counts in the dominant panel. The median excess of same-state edges above permutation expectation ranges from −0.010 to 0.113 across sections. [Section-level enrichment](../results/section_enrichment.csv).
