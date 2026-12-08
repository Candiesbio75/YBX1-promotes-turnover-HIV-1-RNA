ip=IP_sr.bam
input=input_sr.bam
macs2 callpeak -t $ip -c $input -f BAM --nomodel --keep-dup all  -g  9000  --keep-dup all -q 0.05
