import subprocess,sys
for name in sys.argv[1:]:
    t=subprocess.run(['pdftotext','-layout',f'pdf/{name}.pdf','-'],capture_output=True,text=True).stdout
    pages=t.split('\f')[:-1]
    print(name,'pages',len(pages),'sin handle:',[i for i,p in enumerate(pages,1) if '@espacioamma' not in p])
    for i,pg in enumerate(pages,1):
        L=[l for l in pg.splitlines() if l.strip()]
        if len(L)<10: print('  corta',i,len(L),(L[0].strip()[:60] if L else ''))
    f=subprocess.run(['pdffonts',f'pdf/{name}.pdf'],capture_output=True,text=True).stdout
    if 'DejaVu' in f or 'Liberation' in f: print('  FUENTE AJENA')
