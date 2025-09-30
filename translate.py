ISABEL_FILE = "pattern"
OUTPUT_FILE = f"{ISABEL_FILE}_translated"

replace_str = {
	'remove ': '',
	'^': '',
    'M, ': '',
    'M,': '',
    ', M]': ']',
    ' M]': ']',
    ', m]': ']',
    ' m]': ']',
    'k2tog,': 'SSK,',
    'ssk,': 'K2TOG,',
    'YO tw L': '|Knit \|',
    'YO tw Lp': '|Purl \|',
    'Yo tw Lp': '|Purl \|',
    'YO tw LP': '|Purl \|',
    'YO tw R': '|Knit /|',
    'YO tw Rp': '|Purl /|',
    'YO tw RP': '|Purl /|',
    'YO tw Pp': '|Purl /|',
    'p2tog tbl,': 'P2TOG,',
    'ssp2tog tbl,': 'P2TOG,',
    'p2tog,': '|SS P2TOG|,',
    'ICDD,': '|K2TOG, S, Over|,',
    'ICDD(WS),': '|S, P2TOG, Over|,',
    'ICDD (WS),': '|S, P2TOG, Over|,',
	'ICDD(WS)]': '|S, P2TOG, Over|]',
}

with open(ISABEL_FILE) as file:
    lines = file.read()
    for replace, pattern in replace_str.items():
        lines = lines.replace(replace, pattern)
    
with open(OUTPUT_FILE, 'w') as out_file:
    out_file.write(lines)