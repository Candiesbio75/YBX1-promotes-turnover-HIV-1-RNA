# YBX1-HIV manuscript: analysis code and associated data

This repository draft contains author-generated code and associated files for Fig S9, Fig 6A and Fig 4C. Figure assignments were provided by the authors. 

## Contents

| Figure | Directory | Code | Included data |
| --- | --- | --- | --- |
| Fig S9 | Protein_data | plot_supernatants.py | 44319_2025_607_MOESM1_ESM.xlsx; reference PDF supernatants_gene_rank.pdf |
| Fig 6A | LC-MS | plot_fig6A.R | HeLa_h12.txt |
| Fig 4C | MACS2 | prepare_bam.sh; Macs.sh| reference/HIV-1-IIIB.fa (header accession KJ925006.1) |

## Software and versions

| Software | Version | Use and provenance |
| --- | --- | --- |
| R | 4.3.1 | Fig 6A; confirmed by author. Base R graphics only |
| Python | 3.12.14 | Fig S9; reproduction environment verified 2026-12-08 |
| openpyxl | 3.1.5 | Fig S9; reproduction environment verified 2026-12-08 |
| ReportLab | 4.4.9 | Fig S9; reproduction environment verified 2026-12-08 |
| FastQC | 0.11.9 | Sequencing QC; supplied by author |
| Cutadapt | 5.1 | Adapter trimming; supplied by author |
| Trimmomatic | 0.39 | Quality trimming; confirmed by author |
| Java | OpenJDK 1.8.0_181 (8u181), build 1.8.0_181-b13 | Required by Trimmomatic; supplied by author |
| HISAT2 | 2.2.0 | Human and viral alignment; supplied by author |
| SAMtools | 1.6 | BAM conversion and sorting; supplied by author |
| HTSlib | 1.6 | Reported with SAMtools by author |
| MACS2 | 2.2.9.1 | Fig 4C peak calling; confirmed by author |
| Bash | GNU Bash 4.2.46(2)-release (x86_64-redhat-linux-gnu) | Shell workflow; supplied by author |

Version values supplied from current server queries have not been checked against historical analysis logs. Anaconda, bedtools and featureCounts are not required by the current included preprocessing commands. Anaconda release numbers do not establish HISAT2 versions. Arial TTF is required by the Fig S9 plotting script but is not distributed here.

## Fig S9: supernatant protein ranking

Install Python dependencies from embo_report/: `python -m pip install -r requirements.txt`.
From embo_report run:

```bash
python plot_supernatants.py 44319_2025_607_MOESM1_ESM.xlsx reproduced.pdf --arial /path/to/arial.ttf
```

On Windows, --arial defaults to C:/Windows/Fonts/arial.ttf. The script reads sheet `mass spectrometry_supernatants`, columns `Genes` and `FC_HIV-1 vs mock`. Rows with missing gene names or nonpositive/nonfinite/nonnumeric fold changes are excluded. Values are log2-transformed and ranked in descending order. The dashed line marks FC=1.3. Highlighted genes are YBX1, ZC3HAV1 (labeled ZAP), NSUN2 and DDX17.

The included PDF is an existing reference output, not a newly validated reproduction. The workbook source citation, DOI and redistribution license must be confirmed before public release.


## Fig 6A: proteomics volcano plot

From LC-MS run using R 4.3.1:

```bash
Rscript plot_fig6A.R
```

Input: HeLa_h12.txt. Output: LC-MS.pdf. The original code uses column 1 as gene names, column 7 as fold change and column 8 as P-value. It plots log2 fold change against -log10 P-value. Red points meet FC>5 and P<0.05; selected named proteins are overplotted in black.

plot_fig6A.R preserves the first plotting block of the original script with relative input/output paths. The original local LC-MS.R contains server-specific paths and exploratory notes; it is excluded from this public package. Use plot_fig6A.R for Fig 6A.


## Fig 4C: sequencing preprocessing and peak calling

See MACS2/PREPROCESSING.md for commands. IP and Input samples receive the same processing separately. prepare_bam.sh replaces server-specific paths with arguments while preserving the supplied analysis parameters. The supplied HIV reference is included. The HIV-1 reference sequence is included in this repository. The human reference genome (GRCh37.p11, Ensembl release 72) is available from the Ensembl database.

The preprocessing workflow performs adapter/quality trimming, human alignment and viral alignment of pairs not aligned concordantly to human, followed by MAPQ>=20 filtering and sorting. The author confirmed that the final virus/sort.bam files are directly renamed IP_sr.bam and input_sr.bam, respectively, with no additional processing. run_peaks.sh copies them under these names while retaining the original output files.

The original peak-calling command is in Macs.sh. After preprocessing IP and input using the sample names in PREPROCESSING.md, run from MACS2/:

```bash
bash run_peaks.sh
```

Parameters: BAM input, --nomodel, --keep-dup all, effective genome size 9000 and q-value 0.05. The duplicate --keep-dup option is preserved from the source. These parameters are documented as supplied, not independently validated.


## Data access and reference information

Raw sequencing data are deposited in GSA-Human at the National Genomics Data Center under project accession PRJCA056327: [project search and data access](https://ngdc.cncb.ac.cn/gsa-human/advanced-search/search?keyword=PRJCA056327). Sample groups, run accessions and paired-end R1/R2 file relationships are documented in the GSA-Human database records.

