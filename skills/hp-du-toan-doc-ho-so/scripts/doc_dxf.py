"""Lấy chữ và kích thước từ DXF ra file văn bản để đọc hồ sơ dự toán.
Dùng: py -X utf8 doc_dxf.py "KC.dxf" --ra "thu_muc" [--tdt "<GỐC bộ TDT>"]
Ra:   chu.txt (x|y|chữ|layer|không gian), dim.txt (x|y|số hiện|số đo|chữ ghi đè|hệ số|góc|không gian), tom-tat.txt
Chữ font cũ (VNI, TCVN3) được giải mã bằng giai_ma_vni.py của bộ TDT, gọi tại chỗ, không chép.
"""
import argparse, collections, os, re, sys
sys.dont_write_bytecode = True
import ezdxf
from ezdxf import recover

def tim_goc():
    """Duong dan bo TDT: chi khai mot noi, o dong <GỐC> cua hp-du-toan/SKILL.md."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "hp-du-toan", "SKILL.md")
    m = re.search(r"`<GỐC>` = `([^`]+)`", open(f, encoding="utf-8").read()) if os.path.exists(f) else None
    if not m: sys.exit("KHÔNG THẤY dòng <GỐC> trong hp-du-toan/SKILL.md")
    return m.group(1)
GOC = tim_goc()
p = argparse.ArgumentParser(); p.add_argument("dxf"); p.add_argument("--ra", required=True); p.add_argument("--tdt", default=GOC)
a = p.parse_args()
sys.path.insert(0, os.path.join(a.tdt, r".claude\skills\tdt-doc-ban-ve\scripts"))
try:
    from giai_ma_vni import giai_ma as _gm, vn
    # Chữ VNI gõ bằng font .shx thường bị nhận nhầm là Unicode: nguyên âm trơn đi liền Ù Ø Û Õ Ï là dấu hiệu chắc chắn VNI
    def giai_ma(s, f=None):
        r = _gm(s, f)
        return vn(s) if r == s and re.search("[AEOUYaeouy][ÙØÛÕÏùøûõï]", s) else r
except ImportError:
    print("CHÚ Ý: không thấy bộ TDT, chữ font cũ sẽ không được giải mã")
    giai_ma = lambda s, f=None: s
try: d = ezdxf.readfile(a.dxf)
except ezdxf.DXFStructureError: d, _ = recover.readfile(a.dxf)

hong = collections.Counter()
def bung(es, cap=0):
    """Bung block lồng nhau; block nào không bung được thì đếm để báo, không bỏ im lặng."""
    for e in es:
        if e.dxftype() == "INSERT":
            yield from e.attribs
            if cap < 12:
                try: con = list(e.virtual_entities())
                except Exception: hong[e.dxf.name] += 1; continue
                yield from bung(con, cap + 1)
        else: yield e

chu, dim, loai, font = [], [], collections.Counter(), collections.Counter()
for lay in d.layouts:
    for e in bung(lay):
        t = e.dxftype(); loai[t] += 1
        if t in ("TEXT", "ATTRIB", "MTEXT"):
            s = e.plain_text().replace("\n", " / ") if t == "MTEXT" else e.dxf.text
            f = d.styles.get(e.dxf.style).dxf.font if e.dxf.style in d.styles else ""
            if s.strip():
                font[f] += 1; q = e.dxf.insert
                chu.append((round(q.x), round(q.y), giai_ma(s, f), e.dxf.layer, lay.name))
        elif t == "DIMENSION":
            try:
                k = abs(e.override().get("dimlfac", 1) or 1); v = round(e.get_measurement() * k, 1)
            except Exception: k, v = "?", "?"
            g = e.dxf.text or ""; q = e.dxf.get("text_midpoint", e.dxf.defpoint)
            hien = v if g in ("", "<>") else re.sub(r"\\[A-Za-z][^;]*;|[{}]", "", g).replace("<>", str(v))
            dim.append((round(q.x), round(q.y), hien, v, "" if g == "<>" else g, k, round(e.dxf.get("angle", 0)), lay.name))

os.makedirs(a.ra, exist_ok=True)
def ghi(ten, dau, ds):
    with open(os.path.join(a.ra, ten), "w", encoding="utf-8") as f:
        f.write(dau + "\n")
        for r in sorted(ds, key=lambda r: (r[-1], -r[1] // 500, r[0])): f.write("|".join(map(str, r)) + "\n")
ghi("chu.txt", "x|y|chữ|layer|không gian", chu)
ghi("dim.txt", "x|y|số hiện|số đo|ghi đè|hệ số|góc|không gian", dim)
def lech(r):
    try: return abs(float(r[2]) - float(r[3])) > 1
    except ValueError: return True
de = [r for r in dim if r[4]]
tt = [f"File: {a.dxf}", f"Đơn vị ($INSUNITS): {d.header.get('$INSUNITS', '?')} (4 = mm, 6 = m, 0 = không khai)",
      f"Đối tượng: {dict(loai.most_common(12))}", f"Chữ: {len(chu)} · Kích thước: {len(dim)}",
      f"Font: {dict(font.most_common(10))}", f"Hệ số kích thước: {dict(collections.Counter(str(r[5]) for r in dim))}",
      f"Kích thước có chữ ghi đè: {len(de)}, trong đó khác số đo: {sum(map(lech, de))}"]
tt += [f"   ({r[0]}, {r[1]}) ghi «{r[2]}» · đo {r[3]}" for r in de if lech(r)][:60]
if hong: tt.append(f"BLOCK KHÔNG BUNG ĐƯỢC (phải xem bằng ảnh): {dict(hong)}")
open(os.path.join(a.ra, "tom-tat.txt"), "w", encoding="utf-8").write("\n".join(tt)); print("\n".join(tt))
