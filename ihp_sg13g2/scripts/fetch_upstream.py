from pathlib import Path
import json, hashlib, sys, urllib.request, tarfile, shutil, tempfile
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
            with tarfile.open(archive,'r:gz') as tf: tf.extractall(td)
            extracted=next(Path(td).iterdir())
            shutil.copytree(extracted,root)
    return {"commit":COMMIT,"url":URL,"archive":str(archive),"sha256":sha(archive),"root":str(root)}
def main():
    out=Path(sys.argv[1]) if len(sys.argv)>1 else Path(".plain-analog/ihp_sg13g2")
    print(json.dumps(fetch(out),indent=2))
if __name__=='__main__': main()
