"""Gera os gráficos da prova e do gabarito de Fourier 2026/2."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
plt.rcParams.update({'font.size': 11, 'axes.linewidth': .8, 'savefig.bbox': 'tight'})

def axes(ax, xlim, ylim, xlabel, ylabel, xticks, yticks):
    ax.set(xlim=xlim, ylim=ylim, xticks=xticks, yticks=yticks)
    ax.spines[['top', 'right']].set_visible(False)
    ax.spines[['bottom', 'left']].set_position('zero')
    ax.tick_params(direction='out', length=3, pad=5)
    ax.plot(xlim[1], 0, '>k', ms=4, clip_on=False)
    ax.plot(0, ylim[1], '^k', ms=4, clip_on=False)
    ax.annotate(xlabel, (xlim[1], 0), xytext=(7, -3), textcoords='offset points', va='top')
    ax.annotate(ylabel, (0, ylim[1]), xytext=(6, 3), textcoords='offset points', va='bottom')
    # Apenas uma marca de origem, afastada dos dois eixos.
    ax.set_xticklabels(['' if v == 0 else str(v) for v in xticks])
    ax.set_yticklabels(['' if v == 0 else f'{v:g}' for v in yticks])
    ax.annotate('0', (0, 0), xytext=(-9, -12), textcoords='offset points', fontsize=9)

def guide(ax, x, y):
    ax.plot([x, x, 0], [0, y, y], ':', color='.55', lw=.9, zorder=1)

def save(fig, name):
    fig.subplots_adjust(left=.07, right=.94, bottom=.15, top=.84, wspace=.32)
    fig.savefig(OUT / (name+'.pdf'))
    plt.close(fig)

fig, aa = plt.subplots(1, 2, figsize=(9, 3.2))
x = [-4, -2, 0, 2, 4]
ys = [[1, 1, 2, 1, 1], [np.pi/2, np.pi, 0, np.pi, -np.pi/2]]
axes(aa[0], (-5, 5), (-.35, 2.55), '$w_n$', '$|C_n|$', x, [0, 1, 2])
axes(aa[1], (-5, 5), (-2.2, 3.9), '$w_n$', r'$\phi_n$', x, [-np.pi/2, 0, np.pi/2, np.pi])
aa[1].set_yticklabels([r'$-\pi/2$', '', r'$\pi/2$', r'$\pi$'])
aa[1].get_xticklabels()[-1].set_horizontalalignment('left')
for ax, y in zip(aa, ys):
    for xx, yy in zip(x, y):
        if xx and yy: guide(ax, xx, yy)
    ax.vlines(x, 0, y, color='black', lw=1.7, zorder=3)
    ax.plot(x, y, 'ko', ms=4, zorder=4)
save(fig, 'fourier20262_q1_gab')

fig, ax = plt.subplots(figsize=(7, 2.7))
axes(ax, (-7, 7), (-.25, 1.35), '$t$', '$f(t)$', [-2*np.pi,-np.pi,0,np.pi,2*np.pi], [0,1])
ax.set_xticklabels([r'$-2\pi$',r'$-\pi$','',r'$\pi$',r'$2\pi$'])
for xx in [-2*np.pi, 2*np.pi]: guide(ax, xx, 1)
for xx in [-1.5*np.pi,-.5*np.pi,.5*np.pi,1.5*np.pi]:
    ax.plot([xx,xx], [0,.10], ':', color='.55', lw=.8)
t=np.linspace(-2*np.pi,2*np.pi,1601)
ax.plot(t,np.maximum(0,np.cos(t)), 'k', lw=1.8, zorder=3)
save(fig, 'fourier20262_q2_gab')

for gab in [False, True]:
    fig, aa=plt.subplots(1,2,figsize=(9,2.9))
    if not gab:
        axes(aa[0],(-3,3),(-.3,2.6),'$w$','$|F(w)|$',[-2,0,2],[0,2])
        axes(aa[1],(-3,3),(-.18,1.3),'$w$','$|G(w)|$',[-2,0,2],[0,1])
        for xx in [-2,2]: guide(aa[0],xx,2)
        for x,y in [([-3,-2],[0,0]),([-2,2],[2,2]),([2,3],[0,0])]: aa[0].plot(x,y,'k',lw=1.8,zorder=3)
        aa[1].plot([-3,-2,0,2,3],[0,0,1,0,0],'k',lw=1.8,zorder=3)
    else:
        axes(aa[0],(-5,5),(-.1,.68),'$w$','$|P(w)|$',[-4,0,4],[0,.5])
        axes(aa[1],(-3,3),(-.18,1.3),'$w$','$|H(w)|$',[-2,0,2],[0,.5,1])
        aa[0].set_yticklabels(['',r'$1/2$']);aa[1].set_yticklabels(['',r'$1/2$','1'])
        aa[0].plot([-5,-4,0,4,5],[0,0,.5,0,0],'k',lw=1.8,zorder=3)
        for xx in [-2,2]: guide(aa[1],xx,.5)
        for x,y in [([-3,-2],[0,0]),([-2,0,2],[.5,1,.5]),([2,3],[0,0])]: aa[1].plot(x,y,'k',lw=1.8,zorder=3)
    for ax in aa:
        ax.set_aspect('equal', adjustable='box')
    save(fig,'fourier20262_q4'+('_gab' if gab else ''))
