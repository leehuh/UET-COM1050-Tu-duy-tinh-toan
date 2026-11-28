from math import gcd
def chuan_hoa(tu, mau):
    ucln = gcd(tu, mau)
    tu = tu // ucln
    mau = mau // ucln
    if tu >= mau:
        nguyen = tu // mau
        tu_du = tu % mau
        return nguyen, tu_du, mau
    return 0, tu, mau

def cong(t1, m1, t2, m2):
    return chuan_hoa(t1 * m2 + t2 * m1, m1 * m2)

def tru(t1, m1, t2, m2):
    return chuan_hoa(t1 * m2 - t2 * m1, m1 * m2)

def nhan(t1, m1, t2, m2):
    return chuan_hoa(t1 * t2, m1 * m2)

def chia(t1, m1, t2, m2):
    return chuan_hoa(t1 * m2, m1 * t2)

def hien_thi(bo_so):
    nguyen, tu, mau = bo_so
    if tu == 0:
        return nguyen
    if nguyen != 0:
        return f"{nguyen},{tu}/{mau}"
    return f"{tu}/{mau}"
t1, m1 = map(int, input().split())
t2, m2 = map(int, input().split())
ds_ket_qua = [
    cong(t1, m1, t2, m2),
    tru(t1, m1, t2, m2),
    nhan(t1, m1, t2, m2),
    chia(t1, m1, t2, m2)
]
for bo_so in ds_ket_qua:
    print(hien_thi(bo_so))