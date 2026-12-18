# SURFPOT: Deep Learning Dataset

**Dataset accompanying:** Wilczek, J., Thér, R., Monna, F., Gentil, C., Roudet, C., and Chateau-Smith, C. (2022). *Discrimination of wheel-thrown pottery surface treatment by Deep Learning*. *Archaeological and Anthropological Sciences*, 14, article 85. DOI: [10.1007/s12520-022-01501-w](https://doi.org/10.1007/s12520-022-01501-w).

## Overview

This directory contains the labeled image dataset used for six-class classification of pottery surface treatments with convolutional neural networks. The images represent surface geometry extracted from 3D models of experimental wheel-thrown vessels. The public dataset includes the **training**, **validation**, and **test** partitions.

## Dataset composition

| Partition | Images | Distinct vessel IDs | Share of labeled images |
|---|---:|---:|---:|
| Training | 36,540 | 33 | 70% |
| Validation | 10,440 | 9 | 20% |
| Test | 5,220 | 6 | 10% |
| **Total** | **52,200** | **48** | **100%** |

Six class codes are present: `01`, `03`, `04`, `DD`, `MM`, `UU`. Each class contains 8,700 images: 6,090 training, 1,740 validation and 870 test images.

### Surface treatment techniques by zone (see Table 1 in article)

| Zone | Dataset label | Technique | State of drying | Approx. water content in paste (%) | Colour code | Area (min, mean, max; cm²) | Surface treatment classification (Venclová 1998, Fig. 54) |
|---|---|---|---|---|---|---|---|
| 1 | `01` | Dragging with coarse sandstone | Wet paste | 30 | Brown | 41.9, 53.8, 68.5 | Scratched |
| 2 | `04` | Dragging with coarse sandstone | Leather-hard | 20 | Red | 43.4, 52.1, 62.8 | Scratched |
| 3 | `03` | Scraping with blade | Leather-hard | 20 | Yellow | 35.6, 51.9, 65.3 | Grated |
| 4 | `UU` | Wave engraved with wooden stick | Wet paste | 30 | Green | 71.1, 126.4, 152.8 | Grooved |
| 5 | `MM` | Smoothing with agate pebble | Leather-hard | Not specified | Cyan | 89.8, 108.3, 132.5 | Smoothed |
| 6 | `DD` | Smoothing with agate pebble, then burnishing with agate pebble | Leather-hard, then nearly dry | 20, then 15 | Blue | 83.8, 100.5, 127.5 | Burnished |

**Mapping note:** The treatment descriptions, colour codes and areas are transcribed from the article Table 1 supplied for this documentation.

### Partition and leakage verification

To verify the dataset partitions, download the three CSV files and their corresponding image directories, then run:

```bash
python check_partitions.py
```

The included read-only script checks the expected image and class counts, CSV references, duplicate filenames within partitions, and actual leakage of **vessel IDs**, **vessel–segment pairs**, and **image filenames** across all three partition pairs. Every detected overlap is printed, and any overlap makes the audit fail. It prints **PASS** or **FAIL** and requires only Python's standard library. A successful check confirms separation by the vessel IDs encoded in filenames; it does not establish the historical splitting algorithm or exclude every possible form of data leakage.

## Directory layout

```text
dataset/
├── README.md
├── check_partitions.py
├── train.csv
├── validation.csv
├── test.csv
├── train/
│   └── *.png
├── validation/
│   └── *.png
└── test/
    └── *.png
```

Each CSV references images in the corresponding folder through the `image` column. Preserve the original filenames and folder names.

## CSV fields

The CSV files contain these columns:

| Column | Description |
|---|---|
| `Unnamed: 0` | Exported index from the original table; not a model input. |
| `image` | Image filename relative to the corresponding partition directory. |
| `clay` | Clay type. |
| `surf` | Surface treatment class label (`01`, `03`, `04`, `DD`, `MM`, `UU`). |
| `type` | Surface treatment class label (`01`, `03`, `04`, `DD`, `MM`, `UU`). |
| `full_path` | Historical source path; may no longer resolve on another computer. |

## Image filenames

Example: `A002_01_102598.png`

- `A002`: individual/vessel identifier.
- `01`: segment identifier, corresponding to the classification type.
- `102598`: image/photograph identifier.
- `.png`: image format.


## Citation and reuse

If you use these data, please cite the associated article:

Wilczek, J., Thér, R., Monna, F., Gentil, C., Roudet, C., and Chateau-Smith, C. (2022). *Discrimination of wheel-thrown pottery surface treatment by Deep Learning*. *Archaeological and Anthropological Sciences*, 14, 85. DOI: [10.1007/s12520-022-01501-w](https://doi.org/10.1007/s12520-022-01501-w).
