import glob,re
s,=glob.glob('/input/*')
open(f'/output{s[6:-2]}out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(s).read())))))