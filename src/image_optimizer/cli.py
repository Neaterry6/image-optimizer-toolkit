
import argparse
from .core import optimize_batch, pillow_available
def main(argv=None):
    ap=argparse.ArgumentParser(prog="image-optimizer-toolkit",description="Batch resize/compress/convert images (Pillow if available, copy fallback)")
    ap.add_argument("src"); ap.add_argument("-o","--out",default="optimized")
    ap.add_argument("--max-width",type=int); ap.add_argument("--quality",type=int,default=82)
    ap.add_argument("--format",choices=["jpg","png","webp"]); ap.add_argument("--recursive",action="store_true")
    a=ap.parse_args(argv)
    if not pillow_available(): print("note: Pillow not installed — copying unchanged (pip install Pillow to optimize)")
    res=optimize_batch(a.src,a.out,a.max_width,a.quality,a.format,a.recursive)
    for r in res: print(f"{r['src']} -> {r['dest']}  {r['before']} -> {r['after']} bytes")
    if res: print(f"\n{len(res)} image(s), saved {sum(r['before']-r['after'] for r in res)} bytes")
    return 0
if __name__=="__main__": raise SystemExit(main())
