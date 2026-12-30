"""Xuất ảnh từng vùng của DXF (Model) để nhìn bản vẽ, không cần mở AutoCAD.
Dùng: py -X utf8 ve_to.py "KC.dxf" "D:\\tam\\anh" "mong,x0,y0,x1,y1" "dam,x0,y0,x1,y1" [--dpi 100]
Lưu ý: chữ font VNI/TCVN3 hiện sai trên ảnh; đọc chữ ở chu.txt, ảnh dùng để xem hình và vị trí.
"""
import os, sys
sys.dont_write_bytecode = True
import ezdxf, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, ColorPolicy, BackgroundPolicy
ds = sys.argv[1:]; dpi = 100
if "--dpi" in ds: i = ds.index("--dpi"); dpi = int(ds[i + 1]); del ds[i:i + 2]
if len(ds) < 3: sys.exit(__doc__)
d = ezdxf.readfile(ds[0]); os.makedirs(ds[1], exist_ok=True)
fig = plt.figure(); ax = fig.add_axes([0, 0, 1, 1])
Frontend(RenderContext(d), MatplotlibBackend(ax), config=Configuration(color_policy=ColorPolicy.BLACK,
         background_policy=BackgroundPolicy.WHITE)).draw_layout(d.modelspace(), finalize=True)
for v in ds[2:]:
    n, *k = v.split(","); x0, y0, x1, y1 = map(float, k)
    fig.set_size_inches(16, 16 * (y1 - y0) / (x1 - x0)); ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal")
    f = os.path.join(ds[1], n + ".png"); fig.savefig(f, dpi=dpi); print("ĐẠT:", f)
