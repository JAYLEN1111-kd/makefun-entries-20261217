# csv17 node dedup code
import os
TEXT = (
    "const fs=require('fs');const p=process.argv[2]||'input.csv';"
    "const lines=fs.readFileSync(p,'utf8').trim().split(/\\r?\\n/);const seen=new Set();"
    "const out=lines.filter((l,i)=>i===0?(seen.add(l),true):(!seen.has(l)&&seen.add(l)));fs.writeFileSync('output.csv',out.join('\\n')+'\\n');"
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
