#!/usr/bin/env bash
# Run from MACS2/ after preparing samples named IP and input.
set -euo pipefail
for bam in results/IP/virus/sort.bam results/input/virus/sort.bam; do
  [[ -s "$bam" ]] || { echo "Missing or empty BAM: $bam" >&2; exit 1; }
done
cp results/IP/virus/sort.bam IP_sr.bam
cp results/input/virus/sort.bam input_sr.bam
bash Macs.sh
