# YBX1–HIV-1: Analysis Code and Associated Data

This repository contains the analysis scripts and associated data used to generate Figures S9, 6A, and 4C of our manuscript investigating the role of YBX1 in the regulation of HIV-1 genomic RNA.

## 1. Repository contents

| Figure | Directory | Analysis scripts | Associated data |
| --- | --- | --- | --- |
| Fig. S9 | `embo_report/` | `plot_supernatants.py`, `requirements.txt` | `44319_2025_607_MOESM1_ESM.xlsx`, `supernatants_gene_rank.pdf` |
| Fig. 6A | `LC-MS/` | `plot_fig6A.R` | `HeLa_h12.txt` |
| Fig. 4C | `MACS2/` | `prepare_bam.sh`, `run_peaks.sh`, `Macs.sh`, `PREPROCESSING.md` | `reference/HIV-1-IIIB.fa` |

## 2. Software and dependencies

The following software and packages are used for data processing, statistical analysis, and figure generation.

| Software | Version | Application |
| --- | --- | --- |
| R | 4.3.1 | Proteomics volcano plot |
| Python | 3.12.14 | Supernatant protein ranking |
| openpyxl | 3.1.5 | Excel data processing |
| ReportLab | 4.4.9 | PDF figure generation |
| FastQC | 0.11.9 | Sequencing quality assessment |
| Cutadapt | 5.1 | Adapter trimming |
| Trimmomatic | 0.39 | Read quality trimming |
| Java (OpenJDK) | 1.8.0_181 | Trimmomatic runtime environment |
| HISAT2 | 2.2.0 | Read alignment |
| SAMtools | 1.6 | BAM file processing, filtering, and sorting |
| HTSlib | 1.6 | SAM/BAM file processing |
| MACS2 | 2.2.9.1 | Peak calling |
| GNU Bash | 4.2.46 | Shell-based analysis workflow |

The Python and associated package versions correspond to the environment used for Fig. S9 figure generation. Sequencing software versions are based on the recorded analysis environment and server software information.

Fig. 6A was generated using base R graphics without additional R packages. An Arial TrueType font is required for Fig. S9 and should be available in the local environment.

## 3. Fig. S9: Supernatant protein ranking

### Data source

The proteomics data used to generate Fig. S9 were obtained from the supplementary dataset accompanying the following publication:

Palaric et al. (2025). GABARAP proteins regulate the packaging of HIV-1 genomic RNA into virions. *EMBO Reports*.

DOI: https://doi.org/10.1038/s44319-025-00607-1

The corresponding supplementary data file is:

`44319_2025_607_MOESM1_ESM.xlsx`

### Installation and execution

Navigate to the `embo_report/` directory and install the required Python packages:

```bash
cd embo_report
python -m pip install -r requirements.txt
```

Generate the protein ranking plot using:

```bash
python plot_supernatants.py \
    44319_2025_607_MOESM1_ESM.xlsx \
    reproduced.pdf \
    --arial /path/to/arial.ttf
```

On Windows, the default Arial font path is `C:/Windows/Fonts/arial.ttf`.

### Analysis and visualization

The script extracts protein abundance fold changes from the `mass spectrometry_supernatants` worksheet using the `Genes` and `FC_HIV-1 vs mock` columns.

Entries with missing gene names or invalid fold-change values, including nonpositive, nonfinite, and nonnumeric values, are excluded. Fold-change values are log2-transformed and ranked in descending order.

The dashed horizontal line indicates a fold-change threshold of 1.3. YBX1, ZC3HAV1 (ZAP), NSUN2, and DDX17 are highlighted in the ranking plot.

**Output:** `reproduced.pdf`

The reference figure is provided as `supernatants_gene_rank.pdf`.

## 4. Fig. 6A: Proteomics volcano plot

### Input data

The proteomics dataset used to generate Fig. 6A is provided in:

`LC-MS/HeLa_h12.txt`

### Execution

Navigate to the `LC-MS/` directory and run the analysis script using R 4.3.1:

```bash
cd LC-MS
Rscript plot_fig6A.R
```

### Analysis and visualization

The script uses the following columns from the input dataset:

- Column 1: Gene names
- Column 7: Fold-change values
- Column 8: P-values

The volcano plot displays log2-transformed fold changes on the x-axis and −log10-transformed P-values on the y-axis.

Proteins with a fold change greater than 5 and a P-value below 0.05 are highlighted in red. Selected proteins of interest are additionally highlighted in black.

**Output:** `LC-MS.pdf`

## 5. Fig. 4C: Sequencing data preprocessing and peak calling

### Reference genomes

The following reference genomes are used for sequencing read alignment:

| Reference genome | Assembly or accession | Source |
| --- | --- | --- |
| Human | GRCh37.p11, Ensembl release 72 | Ensembl |
| HIV-1 IIIB | GenBank accession KJ925006.1 | NCBI GenBank |

The HIV-1 reference sequence is included in this repository:

`MACS2/reference/HIV-1-IIIB.fa`

The corresponding reference sequence is also available from NCBI GenBank:

https://www.ncbi.nlm.nih.gov/nuccore/KJ925006.1

The human reference genome is available from the Ensembl database:

https://www.ensembl.org/

### Sequencing data preprocessing

IP and Input samples are processed independently using the same preprocessing workflow.

The preprocessing workflow includes the following steps:

1. Assessment of raw sequencing read quality using FastQC.
2. Adapter removal using Cutadapt.
3. Read quality trimming using Trimmomatic.
4. Alignment of processed reads to the human reference genome using HISAT2.
5. Alignment of read pairs that do not align concordantly to the human reference genome to the HIV-1 reference genome using HISAT2.
6. Filtering of viral alignments using a minimum mapping quality (MAPQ) of 20.
7. BAM file conversion and sorting using SAMtools.

Detailed preprocessing commands, input requirements, and sample naming conventions are provided in:

`MACS2/PREPROCESSING.md`

The `prepare_bam.sh` script implements the preprocessing workflow using configurable input and reference paths.

The resulting sorted viral BAM files for the IP and Input samples are used directly for peak calling and are designated as:

- `IP_sr.bam`
- `input_sr.bam`

### Peak calling

Peak calling is performed using MACS2 (v2.2.9.1), with the IP sample as the treatment and the Input sample as the control.

After completing the preprocessing steps described in `PREPROCESSING.md`, navigate to the `MACS2/` directory and run:

```bash
cd MACS2
bash run_peaks.sh
```

The original peak-calling command is provided in `Macs.sh`.

The following parameters are used for peak calling:

| Parameter | Setting |
| --- | --- |
| Input format | BAM |
| Treatment | `IP_sr.bam` |
| Control | `input_sr.bam` |
| Effective genome size | 9,000 bp |
| Model building | `--nomodel` |
| Duplicate handling | `--keep-dup all` |
| q-value threshold | 0.05 |

The `run_peaks.sh` script prepares the IP and Input BAM files for peak calling while retaining the original preprocessing outputs.

## 6. Data availability

The raw sequencing data associated with this study have been deposited in the Genome Sequence Archive for Human (GSA-Human) at the National Genomics Data Center (NGDC) under project accession **PRJCA056327**.

The project records and associated sequencing data can be accessed at:

https://ngdc.cncb.ac.cn/gsa-human/advanced-search/search?keyword=PRJCA056327

Sample information, sequencing run accessions, and the corresponding paired-end sequencing files (R1 and R2) are documented in the GSA-Human database.

The proteomics dataset used for Fig. 6A is provided in the `LC-MS/` directory. The publicly published proteomics dataset used for Fig. S9 is described in Section 3.

## 7. Citation

If you use the analysis scripts or associated data provided in this repository, please cite the corresponding manuscript and the original publications associated with the datasets.
