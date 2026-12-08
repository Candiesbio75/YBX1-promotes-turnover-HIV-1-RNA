h12 <- read.table('HeLa_h12.txt', fill=NA, header=TRUE)
h12.used <- h12[!is.na(h12[,1]),]

fc <- log2(h12.used[,7])
p <- -log10(h12.used[,8])

pdset <- cbind(fc,p)
rownames(pdset) <- h12.used[,1]

up <- pdset[,1] > log2(5) & pdset[,2] > -log10(0.05)

pdf('LC-MS.pdf', width=4, height=4)
par(cex=0.8)
plot(pdset, pch=19, col='grey', xlim=c(-12,24),ylim=c(0,4),axes=F, xlab='log2FC(YBX1/IgG)', ylab='-log10(P-value)')
points(pdset[up,], col='firebrick2', pch=19)
abline(h=-log10(0.05),v=log2(5),lty=2)
axis(1,lwd=2, at=c(-12,0,24,12))
axis(2,lwd=2, at=c(0,2,4),las=2)
box(lwd=2)

points(pdset[c("ZC3HAV1","DDX17" ,'YBX1', 'UPF1', "G3BP", 'MOV10'),], col='black', pch=19)
dev.off()
