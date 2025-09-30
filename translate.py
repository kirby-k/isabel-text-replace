ISABEL_FILE = "pattern"
OUTPUT_FILE = f"{ISABEL_FILE}_translated"

replace_str = {
	r'remove ': r'',
	r'^': r'',
    r'M, ': r'',
    r'M,': r'',
    r', M]': r']',
    r' M]': r']',
    r', m]': r']',
    r' m]': r']',
    r'k2tog,': r'SSK,',
    r'ssk,': r'K2TOG,',
    r'YO tw L,': 'Knit\\',
    r'YO tw Lp,': 'Purl\\',
    r'Yo tw Lp,': 'Purl\\',
    r'YO tw LP,': 'Purl\\',
    r'YO tw R,': r'Knit/',
    r'YO tw Rp,': r'Purl/',
    r'YO tw RP,': r'Purl/',
    r'YO tw Pp,': r'Purl/',
    r'YO tw L': 'Knit\\',
    r'YO tw Lp': 'Purl\\',
    r'Yo tw Lp': 'Purl\\',
    r'YO tw LP': 'Purl\\',
    r'YO tw R': r'Knit/',
    r'YO tw Rp': r'Purl/',
    r'YO tw RP': r'Purl/',
    r'YO tw Pp': r'Purl/',
    r'p2tog tbl,': r'P2TOG,',
    r'ssp2tog tbl,': r'P2TOG,',
    r'p2tog,': r'<SS P2TOG>,',
    r'ICDD,': r'<K2TOG, S, Over>,',
    r'ICDD(WS),': r'<S, P2TOG, Over>,',
    r'ICDD (WS),': r'<S, P2TOG, Over>,',
	r'ICDD(WS)]': r'<S, P2TOG, Over>]'
}

with open(ISABEL_FILE) as file:
    lines = file.read()
    for replace, pattern in replace_str.items():
        lines = lines.replace(replace, pattern)
    
with open(OUTPUT_FILE, 'w') as out_file:
    out_file.write(lines)