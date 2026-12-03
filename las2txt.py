#Script for import a well log file .las and export to .txt (example)
#By: Esteban Alfaro
#November 2026

import lasio
import numpy as np
import pandas as pd

#Read well-log file .las
path = "fileName.las" #select file
data = lasio.read(path)
data = data.df().reset_index()

#Remove rows with at least one null
data = data.dropna()

#Select curves (it is an example)
depthT = data['DEPTH'].tolist()
grT = datos['GR'].tolist()
dtT = datos['DT'].tolist()
rhobT = data['RHOB'].tolist()

#Filtering just positive values within an interval defined by lower and upper depths
depth = []
gr =  []
dt =  []
rhob =  []

lower = 3130
upper = 2770

for i in range (len(depthT)):
    if (depthT[i] >= upper) and (depthT[i] <= lower) and (grT[i] > 0) and (dtT[i] > 0) and (rhobT[i] > 0):
        depth.append(depthT[i])       
        gr.append(grT[i])
        dt.append(dtT[i])
        rhob.append(rhobT[i])
     
#Export to .txt
np.savetxt("logs.txt",
           np.column_stack((depth, gr, dt, rhob)),
           fmt="%.10f", delimiter="\t")
