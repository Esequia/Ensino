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

# Espectros da série complexa (questão 3).
n = np.arange(-2, 3)
c = np.array([-1j/4, -1/np.pi+1j/2, np.pi/4, -1/np.pi-1j/2, 1j/4])
fig, axes = plt.subplots(1, 2, figsize=(9, 2.0))
for ax, values, title in zip(axes, [np.abs(c), np.angle(c)], [r'$|C_n|$', r'$\arg C_n$']):
    ax.stem(n, values, basefmt=' ', linefmt='C0-', markerfmt='C0o')
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    ax.spines['bottom'].set_position('zero')
    ax.spines['left'].set_position('zero')
    ax.set_xticks(n)
    ax.set_xlim(-2.6, 2.8)
    ax.set_title(title, pad=8)
    ax.text(2.6, 0, r'$w$', va='bottom')
axes[0].set_ylim(-.12, .95)
axes[0].set_yticks([.25, abs(c[1]), np.pi/4], [r'$1/4$', r'$\sqrt{1/\pi^2+1/4}$', r'$\pi/4$'])
axes[1].set_ylim(-2.7, 2.7)
theta=np.pi-np.arctan(np.pi/2)
axes[1].set_yticks([-theta, -np.pi/2, np.pi/2, theta], [r'$-\theta$', r'$-\pi/2$', r'$\pi/2$', r'$\theta$'])
for ax in axes:
    ax.grid(axis='y', linestyle=':', alpha=.5)
fig.tight_layout(w_pad=3)
fig.savefig(Path(__file__).with_name('espectros_serie_rec2.pdf'))
plt.close(fig)

# Questão 4: unidades iguais nos eixos horizontal e vertical.
def spectrum_plot(filename, x, y, ylabel, ticks, yticks, guides=()):
    fig, ax = plt.subplots(figsize=(max(5, (x[-1]-x[0])*.65), 2.35))
    ax.plot(x, y, color='C0', lw=1.6, zorder=3)
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    ax.spines['bottom'].set_position('zero')
    ax.spines['left'].set_position('zero')
    ax.set_xticks(ticks)
    ax.set_yticks(yticks)
    ax.set_xlim(x[0], x[-1])
    ax.set_ylim(-.3, max(y)+.55)
    ax.set_aspect('equal', adjustable='box')
    for xx, yy in guides:
        ax.plot([xx,xx],[0,yy],':',color='gray',lw=.8)
        ax.plot([0,xx],[yy,yy],':',color='gray',lw=.8)
    ax.text(x[-1]-.15, -.23, r'$w$')
    ax.text(.13,max(y)+.3,ylabel)
    fig.tight_layout()
    fig.savefig(Path(__file__).with_name(filename), bbox_inches='tight')
    plt.close(fig)

w=np.linspace(-2.6,2.6,1301)
mag=np.maximum(2-np.abs(w),0)
spectrum_plot('espectro_g_rec2.pdf',w,mag,r'$|G(w)|$',[-2,-1,0,1,2],[1,2])
d=lambda w: np.abs(w)*np.maximum(2-np.abs(w),0)
spectrum_plot('espectro_derivada_rec2.pdf',w,d(w),r'$|D(w)|$',[-2,-1,0,1,2],[1],[(-1,1),(1,1)])
w=np.linspace(-5.6,5.6,2801)
h=(d(w-3)+d(w+3))/2
spectrum_plot('espectro_modulado_rec2.pdf',w,h,r'$|H(w)|$',range(-5,6),[.5],[(v,.5) for v in [-4,-2,2,4]])

# Questão 2: função, derivada por partes e impulsos da segunda derivada.
fig, axes = plt.subplots(1, 3, figsize=(10, 2.6))
for ax, title in zip(axes, [r'$f(t)$', r"$f'(t)$", r"$f''(t)$"]):
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    ax.spines['bottom'].set_position('zero')
    ax.spines['left'].set_position('zero')
    ax.set_xlim(-.2, 4.8)
    ax.set_ylim(-1.4, 1.6)
    ax.set_xticks([1, 3, 4])
    ax.set_yticks([-1, 1])
    ax.set_title(title)
    ax.text(4.6, .12, r'$t$')
axes[0].plot([0,1,3,4,4.6], [0,1,1,0,0], color='C0', lw=1.8)
for x in [1,3]:
    axes[0].plot([x,x],[0,1],':',color='gray',lw=.8)
axes[0].plot([0,3],[1,1],':',color='gray',lw=.8)
for lo,hi,value in [(0,1,1),(1,3,0),(3,4,-1),(4,4.6,0)]:
    axes[1].plot([lo,hi],[value,value],color='C0',lw=1.8)
    for x in [lo,hi]:
        if x in [1,3,4]:
            axes[1].plot(x,value,'o',mfc='white',mec='C0',ms=4,zorder=5)
for x in [1,3,4]:
    axes[1].plot([x,x],[-1,1],':',color='gray',lw=.6)
axes[2].plot([0,4.6],[0,0],color='C0',lw=1.5)
for x,weight in [(1,-1),(3,-1),(4,1)]:
    axes[2].annotate('',xy=(x,weight),xytext=(x,0),arrowprops=dict(arrowstyle='-|>',color='C0',lw=1.8))
    axes[2].text(x+.15,weight,str(weight),ha='left',va='center')
fig.tight_layout(w_pad=2)
fig.savefig(Path(__file__).with_name('derivadas_q2_rec2.pdf'))
plt.close(fig)
