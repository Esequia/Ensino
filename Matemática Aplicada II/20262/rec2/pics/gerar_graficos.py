from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7,2.3))
for k in [-1,0,1]:
 left=2*k*np.pi
 lo=max(-2*np.pi,left-np.pi);hi=min(2*np.pi,left)
 if lo<hi:ax.plot([lo,hi],[0,0],color='C0',lw=2)
 lo=max(-2*np.pi,left);hi=min(2*np.pi,left+np.pi)
 if lo<hi:ax.plot([lo,hi],[lo-left,hi-left],color='C0',lw=2)
for x in [-np.pi,np.pi]:
 ax.plot(x,np.pi,'o',mfc='white',mec='C0',zorder=4)
 ax.plot(x,0,'o',color='C0',zorder=4)
 ax.vlines(x,0,np.pi,linestyle=':',color='gray',lw=.8)
ax.axhline(np.pi,color='gray',linestyle=':',lw=.8)
for side in ['top','right']:ax.spines[side].set_visible(False)
ax.spines['bottom'].set_position('zero');ax.spines['left'].set_position('zero')
ax.set_xticks([-2*np.pi,-np.pi,0,np.pi,2*np.pi],[r'$-2\pi$',r'$-\pi$','0',r'$\pi$',r'$2\pi$'])
ax.set_yticks([np.pi],[r'$\pi$']);ax.set_xlim(-2*np.pi-.3,2*np.pi+.4);ax.set_ylim(-.45,np.pi+.5)
ax.text(2*np.pi+.2,-.3,r'$t$');ax.text(.15,np.pi+.25,r'$f(t)$')
fig.tight_layout();fig.savefig(Path(__file__).with_name('serie_rec2.pdf'));plt.close(fig)
