ISABEL_FILE = "pattern"
OUTPUT_FILE = f"{ISABEL_FILE}_translated"

replace_str = {
    'M, ': '',
    'M,': '',
    ', M]': ']',
    ' M]': ']',
    'k2tog,': 'SSK,',
    'ssk,': 'K2TOG,',
    'YO tw L,': '|Knit \|,',
    'YO tw Lp,': '|Purl \|,',
    'YO tw R,': '|Knit /|,',
    'YO tw Rp,': '|Purl /|,',
    'ssp2tog tbl,': 'P2TOG TBL,',
    'p2tog,': 'SSP2TOG,',
    'ICDD,': '{K2TOG, S, Over},',
    'ICDD(WS),': '{S, P2TOG tbl, Over},',
}

with open(ISABEL_FILE) as file:
    lines = file.readlines()

    fixed_lines = []

    for line in lines:
        if ':' in line[0:10]:
            fixed_lines.append(line.strip())
        else:
            index = len(fixed_lines) - 1
            fixed_lines[index]+= f' {line.strip('\n')}'
    
    fixed_lines = '\n'.join(fixed_lines)
    for replace, pattern in replace_str.items():
        fixed_lines = fixed_lines.replace(replace, pattern)
    
with open(OUTPUT_FILE, 'w') as out_file:
    out_file.write(fixed_lines)