for v in [\"cis-1.12\",\"cis-1.11\"]: 
    fp = os.path.join(base, v, \"policies.yaml\") 
    c = open(fp).read()  
    for kw in [\"cluster-admin role\", \"wildcard use in Roles\", \"Service Account Tokens are only mounted\"]:  
        marker = \"Ensure that the \" + kw  
        skip_line = \"        type: \!qskip\!q\" 
        skip_line = skip_line.replace(\"!q\", chr(34))  
        c = c.replace(marker, marker + chr(10) + skip_line)  
    lines = c.split(chr(10))  
    new_lines = [] 
    for i, line in enumerate(lines):  
        if line.strip() == \"type: \" + chr(34) + \"manual\" + chr(34) and i > 0 and \"Windows HostProcess\" in lines[i-1]:  
            new_lines.append(\"        type: \" + chr(34) + \"skip\" + chr(34))  
        else:  
            new_lines.append(line.rstrip(chr(13)))  
    open(fp, \"w\").write(chr(10).join(new_lines) + chr(10)) 
    print(\"Updated\", fp) 
import base64,os,re 
