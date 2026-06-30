import sys

def process(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    out = []
    in_todo = False
    for line in lines:
        if "# TODO: Implement" in line:
            in_todo = True
            out.append(line)
            continue
        
        if in_todo:
            if line.strip().startswith("return") and not line.strip().startswith("#"):
                in_todo = False
                continue
            
            stripped = line.lstrip()
            if stripped.startswith("# "):
                idx = line.find("# ")
                line = line[:idx] + line[idx+2:]
            elif stripped.startswith("#\n"):
                idx = line.find("#\n")
                line = line[:idx] + "\n"
            elif stripped.startswith("#"):
                idx = line.find("#")
                line = line[:idx] + line[idx+1:]
                
        out.append(line)

    with open(filename, 'w', encoding='utf-8') as f:
        f.writelines(out)

process('src/phase_a_ragas.py')
process('src/phase_b_judge.py')
process('src/phase_c_guard.py')
