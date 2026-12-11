"""Restore only the three pinned CLIP assets required by existing video inference."""
import hashlib
import json
from pathlib import Path

from huggingface_hub import get_hf_file_metadata, hf_hub_download, hf_hub_url

ROOT=Path(__file__).resolve().parents[1]
MODEL='openai/clip-vit-large-patch14'
REV='32bd64288804d66eefd0ccbe215aa642df71cc41'


def main():
    records=[]
    for name in ('config.json','preprocessor_config.json','model.safetensors'):
        metadata=get_hf_file_metadata(hf_hub_url(MODEL,name,revision=REV))
        print(name,'expected bytes',metadata.size,flush=True)
        path=Path(hf_hub_download(MODEL,name,revision=REV,cache_dir=ROOT/'.hf_cache/hub'))
        h=hashlib.sha256()
        with path.open('rb') as f:
            for b in iter(lambda:f.read(1<<20),b''):h.update(b)
        if path.stat().st_size!=metadata.size:raise ValueError('Downloaded size mismatch')
        if name=='model.safetensors' and h.hexdigest()!=metadata.etag:raise ValueError('Weight SHA256 differs from pinned repository LFS hash')
        records.append(dict(filename=name,path=str(path),bytes=path.stat().st_size,sha256=h.hexdigest(),remote_etag=metadata.etag,commit=metadata.commit_hash))
        print(name,'verified',flush=True)
    (ROOT/'research_audit/media_restore_v1/clip_assets.json').write_text(json.dumps(dict(model=MODEL,revision=REV,files=records),indent=2))


if __name__=='__main__':main()
