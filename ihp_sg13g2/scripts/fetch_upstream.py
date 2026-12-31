from pathlib import Path
import json, hashlib, sys, urllib.request, tarfile, shutil, tempfile, os
COMMIT="84374023ee8b4b126bebbba67fcbada0a9c0ff0b"
URL=f"https://github.com/IHP-GmbH/IHP-Open-PDK/archive/{COMMIT}.tar.gz"
def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def fetch(out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    archive=out/f"IHP-Open-PDK-{COMMIT}.tar.gz"
    if not archive.exists(): urllib.request.urlretrieve(URL,archive)
    root=out/f"IHP-Open-PDK-{COMMIT}"
    if not root.exists():
        with tempfile.TemporaryDirectory() as td:
            with tarfile.open(archive,'r:gz') as tf:
                base = Path(td).resolve()
                for member in tf.getmembers():
                    target = (base / member.name).resolve()
                    if base not in target.parents:
                        raise RuntimeError(f"unsafe archive member: {member.name}")
                tf.extractall(td)
            extracted=next(Path(td).iterdir())
            shutil.copytree(extracted,root)
    return {"commit":COMMIT,"url":URL,"archive":str(archive),"sha256":sha(archive),"root":str(root)}
def main():
    out=Path(sys.argv[1]) if len(sys.argv)>1 else Path(".plain-analog/ihp_sg13g2")
    result = fetch(out)
    verifier = Path(__file__).with_name("verify_upstream.py")
    if verifier.is_file():
        import subprocess
        check = subprocess.run([sys.executable, str(verifier), result["root"], "--json"], capture_output=True, text=True)
        result["verification"] = json.loads(check.stdout)
        if check.returncode:
            print(json.dumps(result, indent=2))
            raise SystemExit(check.returncode)
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
