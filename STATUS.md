# Execution record

Execution date: 2026-11-26. Analysis completed with public research inputs. The exact input bytes are recorded in [the data manifest](data/sources.json). The reproduction commands are in [README.md](README.md).

Five sections contributed 978,455 segmented-cell records. For eight neighbours, section medians of within-field Moran’s I ranged from 0.172 to 0.617. The corresponding shuffled-field medians were close to zero.

Section and field are the reporting units. Shared CD45 intensity is a descriptive spatial endpoint. No independent follicular-compartment labels or validated animal-level holdout enter this analysis. The figure uses a separate colour scale per field.

[Repository and current commit history](https://github.com/rodrigo790/vaccine-lymphnode-spatial-graphs/commits/main) · [Continuous integration](https://github.com/rodrigo790/vaccine-lymphnode-spatial-graphs/actions)


An independent RNA analysis joins coordinates and counts on section, field and cell ID. Compare B-marker and T-marker dominance over eight-neighbour graphs after excluding ties and cells with fewer than two counts in the dominant panel. The median excess of same-state edges above permutation expectation ranges from −0.010 to 0.113 across sections. [Section-level enrichment](results/section_enrichment.csv).
