
import pathlib, shutil
EXTS={".jpg",".jpeg",".png",".webp",".gif",".bmp"}
def detect_format(path):
    data=pathlib.Path(path).read_bytes()[:16]
    if data.startswith(b"\xff\xd8"): return "JPEG"
    if data.startswith(b"\x89PNG"): return "PNG"
    if data[:4]==b"RIFF" and data[8:12]==b"WEBP": return "WEBP"
    if data[:6] in (b"GIF87a",b"GIF89a"): return "GIF"
    return "UNKNOWN"
def pillow_available():
    try:
        import PIL; return True
    except Exception: return False
def optimize_one(src,dest,max_width=None,quality=82,fmt=None):
    src,dest=pathlib.Path(src),pathlib.Path(dest); dest.parent.mkdir(parents=True,exist_ok=True)
    before=src.stat().st_size
    if pillow_available():
        from PIL import Image
        with Image.open(src) as im:
            im=im.convert("RGB") if (fmt or dest.suffix).lower() in (".jpg",".jpeg","jpg","jpeg") and im.mode in ("RGBA","P") else im
            if max_width and im.width>max_width:
                im=im.resize((max_width,int(im.height*max_width/im.width)))
            save_fmt={"jpg":"JPEG","jpeg":"JPEG","png":"PNG","webp":"WEBP"}.get((fmt or dest.suffix.lstrip(".")).lower())
            kwargs={"quality":quality,"optimize":True} if save_fmt in ("JPEG","WEBP") else {"optimize":True}
            im.save(dest,format=save_fmt,**kwargs)
    else:
        shutil.copy2(src,dest)  # fallback: copy unchanged, reported honestly
    return {"src":str(src),"dest":str(dest),"before":before,"after":dest.stat().st_size,"pillow":pillow_available()}
def optimize_batch(src_dir,out_dir,max_width=None,quality=82,fmt=None,recursive=False):
    src_dir,out_dir=pathlib.Path(src_dir),pathlib.Path(out_dir)
    files=sorted((src_dir.rglob("*") if recursive else src_dir.glob("*")))
    results=[]
    for p in files:
        if p.is_file() and p.suffix.lower() in EXTS:
            rel=p.relative_to(src_dir)
            dest=out_dir/rel
            if fmt: dest=dest.with_suffix("."+fmt.lstrip("."))
            results.append(optimize_one(p,dest,max_width,quality,fmt))
    return results
