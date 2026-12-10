#!/usr/bin/env python3

import Consensus
from sys import argv


#GLOBALS
#Fa = argv[1]
#Ch = argv[2]

def uniqueSeqs(Fasta):
    log=open("duplicate_seqs.log", 'w')
    duplicates ={}
    unique={}
    for k in Fasta.keys():
        duplicates[k] = []
        seq = Fasta[k]
        for j in Fasta.keys():
            if Fasta[j] == seq:
                duplicates[k].append(j)
    for k in duplicates.keys():
        if len (duplicates[k]) == 1:
            nk = k.split(' ')[0]
            unique[nk] = Fasta[k]
        else:
            dups=','.join(duplicates[k])
            log.write("%s: %s\n" %(k,dups))
    return unique

def uniqueChrom(ulist, chromfile):
    base = chromfile.split('.')[0]
    newchrom= open("%s_nodups.chrom" %base, 'w')
    with open(chromfile, 'r') as C:
        for line in C:
            if line.split('\t')[0] in ulist:
                #print(line)
                newchrom.write(line)
    newchrom.close()


#### MAIN ###
def main(fasta, chrom):
    print(fasta)
    print(chrom)

    F0 = Consensus.Fasta_to_Dict(fasta)
    F1 = uniqueSeqs(F0)
    print("Done filtering")
    s = list(F1.keys())

    uniqueChrom(s, chrom)
    print("Done chroming")

    fbase=fasta.split('.')[0]
    Out=open("%s_nodups.fasta" %fbase, 'w')
    for i in F1.keys():
        Out.write(">%s\n%s\n" %(i,F1[i]))
    Out.close()



main(argv[1],argv[2])