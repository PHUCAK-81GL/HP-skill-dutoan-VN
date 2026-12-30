# chay_nap.py - Chay tron chuoi nap du toan bang cac script cua bo TDT (chi goi, khong chep, khong sua bo).
# Cong dung: file boc + cau-hinh-nap.json -> du toan da ap gia, da bo dong du, da kiem.
# Cach dung: py -X utf8 chay_nap.py "<thu muc nap-du-toan TDT>" --ten "Ten cong trinh" [--mac 250 --ma betongcot,betongdam,betongsan] [--chi-nap | --gia-da-duyet | --chay-thu]
# Khong co --gia-da-duyet hay --chay-thu thi dung sau khi lap bang gia (ma thoat 3), khong ap gia.
# Can co san trong thu muc: cau-hinh-nap.json (tao bang tao_cau_hinh.py roi sua). Ngay viet: 29/12/2026
import argparse, glob, os, re, shutil, subprocess, sys
def tim_goc():
    """Duong dan bo TDT: chi khai mot noi, o dong <GỐC> cua hp-du-toan/SKILL.md."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "hp-du-toan", "SKILL.md")
    m = re.search(r"`<GỐC>` = `([^`]+)`", open(f, encoding="utf-8").read()) if os.path.exists(f) else None
    if not m: sys.exit("KHÔNG THẤY dòng <GỐC> trong hp-du-toan/SKILL.md")
    return m.group(1)
GOC = tim_goc()
S = GOC + r"\.claude\skills\tdt-nap-du-toan\scripts"
KT = GOC + r"\.claude\skills\tdt-kiem-tra-du-toan\scripts"
LO = r"C:\Program Files\LibreOffice\program\python.exe"
TV = os.path.expanduser(r"~\.claude\thu-vien\libreoffice-py")   # openpyxl cho Python cua LibreOffice
GIA = "Tính đơn giá công việc TDT.xlsx"

p = argparse.ArgumentParser()
p.add_argument("thu_muc"); p.add_argument("--ten", required=True)
p.add_argument("--mac", help="mac be tong cac ma o --ma, vd 250"); p.add_argument("--ma", default="betongcot,betongdam,betongsan")
p.add_argument("--chi-nap", action="store_true", help="dung sau buoc kiem lien ket, chua dung toi gia")
p.add_argument("--gia-da-duyet", action="store_true", help="anh da duyet bang gia trong thu muc nay")
p.add_argument("--chay-thu", action="store_true", help="ap gia mau de thu, khong dung bao gia")
a = p.parse_args()
if a.gia_da_duyet and not os.path.exists(os.path.join(a.thu_muc, GIA)): sys.exit("DỪNG: chưa có file đơn giá trong thư mục nên không thể là giá đã duyệt")
for q in (S, KT, LO, TV):
    if not os.path.exists(q): sys.exit("KHÔNG THẤY: " + q)
os.chdir(a.thu_muc)
if not os.path.exists("cau-hinh-nap.json"): sys.exit("Thiếu cau-hinh-nap.json: chạy tao_cau_hinh.py trước")
T = "_tam TDT"; os.makedirs(T, exist_ok=True)

def chay(ten, *ts, lo=True, ra=None, cho=(0,), kt=False):
    """Chay mot script; ma thoat la thi dung ca chuoi."""
    e = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    if lo: e["PYTHONPATH"] = TV
    r = subprocess.run([LO if lo else sys.executable, "-X", "utf8", os.path.join(KT if kt else S, ten + ".py"), *ts],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=e)
    if ra: open(ra, "w", encoding="utf-8").write(r.stdout)
    if r.returncode not in cho: sys.exit(f"DỪNG ở {ten} (mã {r.returncode})\n{r.stdout[-600:]}\n{r.stderr[-1500:]}")
    print("xong", ten); return r.stdout

# So phien ban ke tiep, khong ghi de ban cu
def so(ds): return max([int(m.group(1)) for f in ds for m in [re.search(r"_v(\d+)\.xlsx$", f)] if m] + [0])
def moi(k): return f"{a.ten}_v{k:03d}.xlsx"
if not a.chi_nap and not os.path.exists(GIA):
    shutil.copy2(GOC + r"\2-DuLieu\don-gia\Tính đơn giá công việc.xlsx", GIA)
    print("ĐÃ CHÉP BẢNG GIÁ MẪU. Đây là giá của bộ TDT, phải trình anh duyệt.")
co = so(glob.glob(glob.escape(a.ten) + "_v*.xlsx") + glob.glob(os.path.join(T, glob.escape(a.ten) + "_v*.xlsx")))

print(chay("lap_ke_hoach", "cau-hinh-nap.json", lo=False).strip().splitlines()[-1])
# nap_dutoan_uno luon ghi ra _v001: cat ban v001 cu vao thu muc tam truoc
import json
ra1 = moi(1)
if os.path.exists(ra1): co += 1; shutil.move(ra1, os.path.join(T, moi(co)))
chay("nap_dutoan_uno", "ke-hoach.json", ra="nap-ket-qua.json")
nap = json.load(open("nap-ket-qua.json", encoding="utf-8"))["ra"]
t = lambda c: os.path.join(T, c + ".xlsx")
chay("xoa_so_mau", nap, t("a"), "ke-hoach.json", ra="so-mau-da-xoa.md")
chay("ghi_m2xd", t("a"), t("b"), "cau-hinh-nap.json")
chay("dinh_dang_xuong_dong", t("b"), t("c"))
chay("sua_tonghop", t("c"))
lk = chay("kiem_lien_ket", t("c"), "--ke-hoach", "ke-hoach.json", ra="kiem-lien-ket.md", cho=(0, 1))
print(*[d for d in lk.splitlines() if "⚠" in d or "Kết luận" in d], sep="\n")
if a.chi_nap: sys.exit(0)
nguon = t("c")
if a.mac:
    chay("doi_mac_bt", nguon, t("d"), a.mac, GIA, "--ma", a.ma); nguon = t("d")
chay("bang_gia_xac_nhan", GIA, nguon, lo=False, ra="bang-gia-xac-nhan.md")
if not (a.gia_da_duyet or a.chay_thu):
    print("DỪNG CHỜ DUYỆT GIÁ: trình bang-gia-xac-nhan.md. Anh duyệt rồi chạy lại với --gia-da-duyet"); sys.exit(3)
if a.chay_thu: print("CHẠY THỬ BẰNG GIÁ CHƯA DUYỆT: không dùng để báo giá")
co = max(co, 1); f1, f2, f3 = moi(co + 1), moi(co + 2), moi(co + 3)
chay("ap_gia", nguon, GIA, f1, lo=False, ra="ap-gia.md")   # file ra phai cung thu muc voi file don gia
chay("bo_dong_du", f1, f2, "--bao", "bo-dong-du.md", "--ke-hoach", "ke-hoach.json", cho=(0,))
chay("danh_lai_stt", f2, f3)
chay("kiem_tra_du_toan", f3, lo=False, kt=True, ra="kiem-tu-dong.md")
chay("viec_thuong_co", f3, lo=False, kt=True, ra="viec-thuong-co.md", cho=(0, 1))
for f in (f1, f2): shutil.move(f, os.path.join(T, f))
print("BẢN CUỐI:", f3)
