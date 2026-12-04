"""Gráficos da variante A2; reutiliza o estilo da rotina principal."""
from pathlib import Path
import runpy
ns=runpy.run_path(str(Path(__file__).with_name('gerar_graficos_fourier20262.py')))
np,plt,axes,guide,save=[ns[k] for k in ['np','plt','axes','guide','save']]
fig,aa=plt.subplots(1,2,figsize=(9,3.2))
x=[-4,-2,0,2,4]
axes(aa[0],(-5,5),(-.4,3.7),'$w_n$','$|C_n|$',x,[0,1.5,2,3])
axes(aa[1],(-5,5),(-2.2,2.2),'$w_n$',r'$\phi_n$',x,[-np.pi/2,0,np.pi/2])
aa[1].set_yticklabels([r'$-\pi/2$','',r'$\pi/2$']);aa[1].get_xticklabels()[0].set_horizontalalignment('right')
for ax,y in zip(aa,[[2,1.5,3,1.5,2],[-np.pi/2,0,0,0,np.pi/2]]):
 for xx,yy in zip(x,y):
  if xx and yy:guide(ax,xx,yy)
 ax.vlines(x,0,y,color='k',lw=1.7,zorder=3);ax.plot(x,y,'ko',ms=4,zorder=4)
save(fig,'fourier20262_A2_q1_gab')
fig,ax=plt.subplots(figsize=(7,2.7));axes(ax,(-7,7),(-.25,1.35),'$t$','$f(t)$',[-2*np.pi,-np.pi,0,np.pi,2*np.pi],[0,1]);ax.set_xticklabels([r'$-2\pi$',r'$-\pi$','',r'$\pi$',r'$2\pi$'])
for xx in [-1.5*np.pi,.5*np.pi]:guide(ax,xx,1)
t=np.linspace(-2*np.pi,2*np.pi,1601);ax.plot(t,np.maximum(0,np.sin(t)),'k',lw=1.8,zorder=3);save(fig,'fourier20262_A2_q2_gab')
for gab in [False,True]:
 fig,aa=plt.subplots(1,2,figsize=(9,2.9))
 if not gab:
  axes(aa[0],(-1.5,1.5),(-.3,2.6),'$w$','$|F(w)|$',[-1,0,1],[0,2]);axes(aa[1],(-1.5,1.5),(-.18,1.3),'$w$','$|G(w)|$',[-1,0,1],[0,1])
  for xx in [-1,1]:guide(aa[0],xx,2)
  for x,y in [([-1.5,-1],[0,0]),([-1,1],[2,2]),([1,1.5],[0,0])]:aa[0].plot(x,y,'k',lw=1.8,zorder=3)
  aa[1].plot([-1.5,-1,0,1,1.5],[0,0,1,0,0],'k',lw=1.8,zorder=3)
 else:
  axes(aa[0],(-2.5,2.5),(-.1,.68),'$w$','$|P(w)|$',[-2,0,2],[0,.5]);axes(aa[1],(-1.5,1.5),(-.18,1.3),'$w$','$|H(w)|$',[-1,0,1],[0,.5,1])
  aa[0].set_yticklabels(['',r'$1/2$']);aa[1].set_yticklabels(['',r'$1/2$','1'])
  aa[0].plot([-2.5,-2,0,2,2.5],[0,0,.5,0,0],'k',lw=1.8,zorder=3)
  for xx in [-1,1]:guide(aa[1],xx,.5)
  for x,y in [([-1.5,-1],[0,0]),([-1,0,1],[.5,1,.5]),([1,1.5],[0,0])]:aa[1].plot(x,y,'k',lw=1.8,zorder=3)
 for ax in aa:ax.set_aspect('equal',adjustable='box')
 save(fig,'fourier20262_A2_q4'+('_gab' if gab else ''))
