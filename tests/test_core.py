
import pathlib, sys, tempfile, unittest
sys.path.insert(0,"src")
from image_optimizer.core import detect_format, optimize_batch, pillow_available
class T(unittest.TestCase):
    def test_detect(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"x.png"; p.write_bytes(b"\x89PNG\r\n\x1a\nrest"); self.assertEqual(detect_format(p),"PNG")
    def test_batch(self):
        with tempfile.TemporaryDirectory() as d:
            src=pathlib.Path(d)/"in"; src.mkdir()
            if pillow_available():
                from PIL import Image; Image.new("RGB",(200,100),"red").save(src/"a.png")
            else:
                (src/"a.png").write_bytes(b"\x89PNG\r\n\x1a\nrest")
            res=optimize_batch(src,pathlib.Path(d)/"out",max_width=50,fmt="jpg")
            self.assertEqual(len(res),1); self.assertTrue(pathlib.Path(res[0]["dest"]).exists())
if __name__=="__main__": unittest.main()
