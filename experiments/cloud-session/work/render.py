import second as a,sys
names=['highway','motel','port','alley','handoff']
for arg in sys.argv[1:] or range(1,6):
 n=int(arg)
 a.rr.seed(n*2369);a.rng=a.np.random.default_rng(139*n)
 a.surf=a.sk.Surface(960*a.S,540*a.S);a.c=a.surf.getCanvas();a.c.scale(a.S,a.S)
 getattr(a,names[n-1])()
 a.finish(n)
