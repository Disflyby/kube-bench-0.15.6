import os  
base = r'E:\AiInfra-Manager-realseV2.4.0\kube-bench-0.15.6\cfg'  
for ver in ['cis-1.12', 'cis-1.11']:  
  
    f = os.path.join(base, ver, 'policies.yaml') 
