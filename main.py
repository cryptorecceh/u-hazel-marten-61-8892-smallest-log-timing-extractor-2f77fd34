import glob,re;g,=glob.glob('/input/*')
open('/output/'+g[7:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(g).read())))))
