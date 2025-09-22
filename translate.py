ISABEL_FILE = "pattern"
OUTPUT_FILE = f"{ISABEL_FILE}_translated"

replace_str = {
    'M, ': '',
    'M,': '',
    ', M]': ']',
    ' M]': ']',
    'k2tog,': 'SSK,',
    'ssk,': 'K2TOG,',
    'YO tw L,': 'Back Slash,',
    'YO tw Lp,': 'Purl Back Slash,',
    'YO tw R,': 'Forward Slash,',
    'YO tw Rp,': 'Purl Forward Slash,',
    'ssp2tog tbl,': 'P2TOG TBL,',
    'p2tog,': 'SSP2TOG,',
    'ICDD,': '{K2TOG, S, Over},',
    'ICDD(WS),': '{SSS, P2TOG, Over},',
}

with open(ISABEL_FILE) as file:
    lines = file.read()
    
    for replace, pattern in replace_str.items():
        lines = lines.replace(replace, pattern)
    
with open(OUTPUT_FILE, 'w') as out_file:
    out_file.write(lines)