import subprocess
subprocess.run(['git','config','user.name','saiddigital'],check=True)
subprocess.run(['git','config','user.email','saiddigital@users.noreply.github.com'],check=True)
subprocess.run(['git','rm','seo-batch57.py','.github/workflows/seo-batch57.yml'],check=True)
subprocess.run(['git','commit','-m','Delete seo-batch57 script and workflow'],check=True)
subprocess.run(['git','push'],check=True)
print('CLEANED')
