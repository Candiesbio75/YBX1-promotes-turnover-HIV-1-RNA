#!/usr/bin/env bash
# Run from MACS2/. All tool executables must be available on PATH.
set -euo pipefail
if [[ $# -ne 6 ]]; then
  echo "Usage: bash prepare_bam.sh SAMPLE R1 R2 HUMAN_INDEX HIV_INDEX TRIMMOMATIC_JAR" >&2
  exit 2
fi
sample=$1
r1=$2
r2=$3
human_index=$4
hiv_index=$5
trimmomatic_jar=$6
threads=${SLURM_CPUS_PER_TASK:-16}
export OMP_NUM_THREADS=$threads
out="results/$sample"
mkdir -p "$out/fastqc" "$out/genome" "$out/virus"
fastqc -t "$threads" -f fastq -o "$out/fastqc" "$r1" "$r2"
cutadapt -a AGATCGGAAGAG -A AGATCGGAAGAG -o "$out/fastqc/cutadapt_fastq1.fastq.gz" -p "$out/fastqc/cutadapt_fastq2.fastq.gz" "$r1" "$r2"
fastqc -t "$threads" -o "$out/fastqc" "$out/fastqc/cutadapt_fastq1.fastq.gz" "$out/fastqc/cutadapt_fastq2.fastq.gz"
java -Xmx4g -jar "$trimmomatic_jar" PE -phred33 "$out/fastqc/cutadapt_fastq1.fastq.gz" "$out/fastqc/cutadapt_fastq2.fastq.gz" "$out/fastqc/trim_qua_1.fastq.gz" "$out/fastqc/unpaired_1.fastq.gz" "$out/fastqc/trim_qua_2.fastq.gz" "$out/fastqc/unpaired_2.fastq.gz" LEADING:20 TRAILING:20 SLIDINGWINDOW:4:20 MINLEN:35
fastqc -t "$threads" -f fastq -o "$out/fastqc" "$out/fastqc/trim_qua_1.fastq.gz" "$out/fastqc/trim_qua_2.fastq.gz"
hisat2 -p "$threads" -N 1 --dta -x "$human_index" -1 "$out/fastqc/trim_qua_1.fastq.gz" -2 "$out/fastqc/trim_qua_2.fastq.gz" -S "$out/genome/hisat2.sam" --un-conc "$out/genome/un-conc-mate.%" 2> "$out/genome/mapping_stat"
samtools view -hSB -q 20 "$out/genome/hisat2.sam" -o "$out/genome/hisat2.bam"
samtools sort -@ "$threads" "$out/genome/hisat2.bam" -o "$out/genome/sort.bam"
hisat2 -p "$threads" -N 1 --dta -x "$hiv_index" -1 "$out/genome/un-conc-mate.1" -2 "$out/genome/un-conc-mate.2" -S "$out/virus/hisat2.sam" --un-conc "$out/virus/un-conc-mate.%" 2> "$out/virus/mapping_stat"
samtools view -hSB -q 20 "$out/virus/hisat2.sam" -o "$out/virus/hisat2.bam"
samtools sort -@ "$threads" "$out/virus/hisat2.bam" -o "$out/virus/sort.bam"
echo "Sorted viral BAM: $out/virus/sort.bam"
