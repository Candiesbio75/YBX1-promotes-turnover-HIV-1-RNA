# Fig 4C preprocessing draft

Same processing is applied separately to IP and Input, as confirmed by the author.

Versions supplied by author: FastQC 0.11.9; Cutadapt 5.1; HISAT2 2.2.0; SAMtools 1.6 with HTSlib 1.6. Additional versions confirmed by the author: Trimmomatic 0.39; MACS2 2.2.9.1; OpenJDK 1.8.0_181 (runtime build 1.8.0_181-b13, 64-bit VM build 25.181-b13); GNU Bash 4.2.46(2)-release (x86_64-redhat-linux-gnu). Reported versions have not been independently checked on the analysis server or verified against historical run logs.

Run from this directory with tools on PATH. Example (replace filenames with actual FASTQs):

```bash
mkdir -p reference/index
hisat2-build reference/HIV-1-IIIB.fa reference/index/HIV-1-IIIB
# Download/decompress the Ensembl release 72 GRCh37.p11 genome as reference/human.fa
hisat2-build reference/human.fa reference/human_index
bash prepare_bam.sh IP data/IP_R1.fq.gz data/IP_R2.fq.gz reference/human_index reference/index/HIV-1-IIIB software/trimmomatic-0.39.jar
bash prepare_bam.sh input data/input_R1.fq.gz data/input_R2.fq.gz reference/human_index reference/index/HIV-1-IIIB software/trimmomatic-0.39.jar
```

Human index is an index PREFIX, not a FASTA. The human reference genome is GRCh37.p11 (Ensembl release 72), as specified by the author, and can be obtained from the Ensembl database. Download the genomic FASTA, decompress it and build the index using hisat2-build reference/human.fa reference/human_index. Here reference/human.fa denotes the downloaded, decompressed genome FASTA. Viral reference is the author-supplied HIV-1 IIIB FASTA, header accession KJ925006.1.

Processing: paired-end QC, adapter trimming, quality trimming, human alignment, MAPQ>=20 BAM conversion and sorting; pairs not aligned concordantly to human are aligned to HIV, then filtered at MAPQ>=20 and sorted. These pairs should not be described simply as entirely unmapped human reads.

Changes from supplied script: executable locations are configurable; paths are relative; scheduler and historical job metadata removed; explicit --un-conc filename templates ensure output names match the next step; intermediate SAM and adapter-trimmed files are retained. Core analysis parameters are preserved. No additional deduplication or strand selection is introduced.

Confirmed by the author: IP and input virus/sort.bam files are directly renamed IP_sr.bam and input_sr.bam, respectively. There is no additional processing. After the two preprocessing runs above, execute bash run_peaks.sh from MACS2/. This copies the outputs under the required names and runs the original MACS2 command.

Validation: not executed; sequencing reads, human reference index and required analysis tools are not available in this environment. This is a publication draft, not a verified reproduction.



Raw sequencing data and sample/file relationships: GSA-Human PRJCA056327, https://ngdc.cncb.ac.cn/gsa-human/advanced-search/search?keyword=PRJCA056327 .
Peak calling is implemented in Macs.sh and invoked by run_peaks.sh.
