#Script for plotting curves from well-logs in .las format (example)
#By: Esteban Alfaro
#December 2026

import lasio
import numpy as np
import matplotlib.pyplot as plt

#Read well-log file .las
path = "fileName.las"
las1 = lasio.read(path)
las1 = las1.df().reset_index()

#Select curves (it is an example)
depth1 = las1["DEPTH"].tolist()
gr1 = las1["GR"].tolist()
dtp1 = las1["DT"].tolist()
nphi1 = las1["NPHI"].tolist()

#Plotting
fig, (ax1, ax2, ax3) = plt.subplots(
    1, 3, sharey = True, figsize = (9,9),
    gridspec_kw = {"wspace": 0.2}
)

ax1.plot(gr1, prof1, linewidth=0.5, color = "green") 
ax2.plot(dtp1, prof1,  linewidth=0.5, color = "red")
ax3.plot(nphi1, prof1,  linewidth=0.5, color = "blue")

ax1.set_ylim(max(prof1), min(prof1))
ax1.set_xlim(0,150)
ax2.set_xlim(140,40)
ax3.set_xlim(50,-10)

ax1.set_ylabel("Depth (m)",fontsize=12)

for ax, title in zip((ax1, ax2, ax3), ["Gamma ray (gAPI)",
                                       "Compr. sonic (us/ft)",
                                       "Neutron porosity (%)"]):
    ax.set_title(title, fontweight="bold", pad=35)
    ax.xaxis.set_ticks_position('top')
    ax.xaxis.set_label_position('top')
    ax.grid(alpha=0.3)

fig.suptitle(f"Well name", fontsize=14, fontweight="bold")
fig.subplots_adjust(top=0.82)
    
plt.show()
plt.close()
