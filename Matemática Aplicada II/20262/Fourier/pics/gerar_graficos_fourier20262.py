from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent.parent
fig,axs=plt.subplots(1,2,figsize=(9,2.5))
for ax,y,title in zip(axs,[[1,1,2,1,1],[np.pi/2,np.pi,0,np.pi,-np.pi/2]],['$|C_n|$','$\\phi_n$']):
 ax.stem([-4,-2,0,2,4],y,basefmt='k-',linefmt='k-',markerfmt='ko');ax.set_xticks([-4,-2,0,2,4]);ax.set_xlabel('$w_n$');ax.set_title(title)
axs[1].set_yticks([-np.pi/2,0,np.pi/2,np.pi],[r'$-\pi/2$','0',r'$\pi/2$',r'$\pi$']);fig.tight_layout();fig.savefig(p/'pics/fourier20262_q1_gab.pdf');plt.close(fig)
fig,ax=plt.subplots(figsize=(7,2));t=np.linspace(-2*np.pi,2*np.pi,1001);ax.plot(t,np.maximum(0,np.cos(t)),'k');ax.set_xticks(np.arange(-2,3)*np.pi,[r'$-2\pi$',r'$-\pi$','0',r'$\pi$',r'$2\pi$']);ax.set_ylim(-.1,1.3);ax.set_xlabel('$t$');ax.set_title('$f(t)$');fig.tight_layout();fig.savefig(p/'pics/fourier20262_q2_gab.pdf');plt.close(fig)
for gab in [False,True]:
 fig,axs=plt.subplots(1,2,figsize=(9,2.2))
 lines=([([-5,-4,0,4,5],[0,0,.5,0,0]),([-3,-2,-2,0,2,2,3],[0,0,.5,1,.5,0,0])] if gab else [([-3,-2,-2,2,2,3],[0,0,2,2,0,0]),([-3,-2,0,2,3],[0,0,1,0,0])])
 for ax,(x,y),title in zip(axs,lines,['$|P(w)|$','$|H(w)|$'] if gab else ['$|F(w)|$','$|G(w)|$']):ax.plot(x,y,'k');ax.set_title(title);ax.set_xlabel('$w$');ax.set_ylim(bottom=-.1);ax.set_xticks([-4,-2,0,2,4] if gab else [-2,0,2])
 fig.tight_layout();fig.savefig(p/('pics/fourier20262_q4'+('_gab' if gab else '')+'.pdf'));plt.close(fig)
