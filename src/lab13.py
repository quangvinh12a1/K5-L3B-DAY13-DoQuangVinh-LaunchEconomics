"""Lab 13 · Định giá agent và lập kế hoạch pilot (Gate 2a) — bài làm của nhóm (file nộp).
Chạy trong thư mục src/: python3 lab13.py   (cần pandas; Nhiệm vụ D cần thêm statsmodels)
Không cần khoá API. Điền các chỗ ghi VIẾT Ở ĐÂY (đánh dấu TODO CP1…CP4). Dữ liệu trong hai file CSV là giả lập.
Bản gốc chưa sửa nằm ở lab13_starter.py.
"""
import math
import pandas as pd

# Bảng giá GIẢ ĐỊNH của lab (không phải giá thật của nhà cung cấp nào)
GIA_VAO = 26        # đồng cho 1.000 token đầu vào
GIA_RA = 130        # đồng cho 1.000 token đầu ra
GIA_TOOL = 15       # đồng cho 1 lần gọi tool
LUONG_PHUT = 2000   # đồng cho 1 phút của nhân viên (đã gồm bảo hiểm, văn phòng)
BASELINE = 12000    # đồng cho 1 yêu cầu khi nhân viên tự làm (6 phút)


# ---------- Nhiệm vụ A1 · Kinh tế của việc chạy lại ----------
# TODO CP1: viết ba hàm dưới đây cho tới khi kiem_tra_dap_an_biet_truoc() in ĐẠT.
def so_lan_chay_ky_vong(p, k=None):
    """Số lần chạy trung bình cho 1 yêu cầu khi mỗi lần đúng với xác suất p.
    k = số lần chạy tối đa; k=None nghĩa là chạy lại đến khi đúng."""
    # Số lần chạy = sum_{i=1..k} P(chưa đúng ở i-1 lần trước) = (1 - (1-p)^k) / p ; k vô hạn → 1/p
    return 1 / p if k is None else (1 - (1 - p) ** k) / p


def ti_le_thanh_cong(p, k=None):
    """Xác suất yêu cầu thành công sau tối đa k lần chạy."""
    return 1.0 if k is None else 1 - (1 - p) ** k


def he_so_chi_phi_moi_viec_thanh_cong(p, k=None):
    """Chi phí mỗi việc thành công, tính bằng bội số của giá một lần chạy."""
    return so_lan_chay_ky_vong(p, k) / ti_le_thanh_cong(p, k)   # = 1/p với mọi k


def kiem_tra_dap_an_biet_truoc():
    """Ba phép thử bắt buộc đạt 100% trước khi tính trên dữ liệu."""
    assert abs(so_lan_chay_ky_vong(0.8, 2) - 1.20) < 1e-9, 'p=0,8, tối đa 2 lần → 1,20 lần chạy'
    assert abs(so_lan_chay_ky_vong(0.8) - 1.25) < 1e-9, 'p=0,8, chạy đến khi đúng → 1,25 lần chạy'
    assert abs(he_so_chi_phi_moi_viec_thanh_cong(0.8, 3) - 1.25) < 1e-9, 'p=0,8, tối đa 3 lần → 1,25 lần giá một lần chạy'
    print('Ba phép thử đáp án biết trước: ĐẠT')


# ---------- Nhiệm vụ A2 · Mô hình chi phí từ trace ----------
# TODO CP1: viết mo_hinh; CP2 gọi lại hàm này với tham số giá và hệ số đã đổi.
def mo_hinh(runs, reqs, gia_vao=26, gia_ra=130, gia_tool=15, luong_phut=2000,
            he_so_xem_lai=1.0, he_so_lam_lai=1.0, max_lan_chay=None):
    """Trả về dict gồm: token, tool, xem_lai, lam_lai, tong, thanh_cong, cps (chi phí mỗi việc thành công).
    - token, tool: cộng trên MỌI lần chạy trong runs, kể cả lần lỗi.
    - xem_lai, lam_lai: số phút (cột *_simulated) × LUONG_PHUT. Đây là số GIẢ LẬP, phải ghi nhãn simulated khi báo cáo.
    - thanh_cong: số yêu cầu có ket_qua == 'thanh_cong'.
    - Các tham số giá/hệ số/max_lan_chay dùng cho Nhiệm vụ B (độ nhạy, giới hạn số lần chạy); giữ mặc định ở A2.
    """
    reqs = reqs.copy()
    runs = runs[runs['request_id'].isin(reqs['request_id'])]
    if max_lan_chay is not None:
        # Bỏ lần chạy vượt giới hạn; yêu cầu cần nhiều lần hơn coi như chuyển nhân viên (không xem lại / làm lại)
        runs = runs[runs['attempt'] <= max_lan_chay]
        vuot = reqs['so_lan_chay'] > max_lan_chay
        reqs.loc[vuot, 'ket_qua'] = 'chuyen_nhan_vien'
        reqs.loc[vuot, ['phut_xem_lai_simulated', 'phut_lam_lai_simulated']] = 0
    tien_token = runs['tokens_in'] / 1000 * gia_vao + runs['tokens_out'] / 1000 * gia_ra
    tien_tool = runs['tool_calls'] * gia_tool
    xem_lai = reqs['phut_xem_lai_simulated'].astype(float).sum() * luong_phut * he_so_xem_lai     # simulated
    lam_lai = reqs['phut_lam_lai_simulated'].astype(float).sum() * luong_phut * he_so_lam_lai     # simulated
    tong = tien_token.sum() + tien_tool.sum() + xem_lai + lam_lai
    thanh_cong = int((reqs['ket_qua'] == 'thanh_cong').sum())
    return dict(token=tien_token.sum(), tool=tien_tool.sum(),
                chay_lai=(tien_token + tien_tool)[runs['attempt'] > 1].sum(),
                xem_lai=xem_lai, lam_lai=lam_lai, tong=tong,
                thanh_cong=thanh_cong, cps=tong / thanh_cong if thanh_cong else float('nan'),
                hoa_don_moi_yc=(tien_token.sum() + tien_tool.sum()) / len(reqs))


# ---------- Nhiệm vụ D1 · Cỡ mẫu ----------
def co_mau(p1, p2, alpha=0.05, power=0.8):
    """Cỡ mẫu mỗi nhóm khi so hai tỉ lệ (z chính xác)."""
    from statistics import NormalDist
    za, zb = NormalDist().inv_cdf(1 - alpha / 2), NormalDist().inv_cdf(power)
    pb = (p1 + p2) / 2
    return math.ceil((za * math.sqrt(2 * pb * (1 - pb))
                      + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p2 - p1) ** 2)


def he_so_thiet_ke(m, icc=0.02):
    return 1 + (m - 1) * icc


def in_bang(tieu_de):
    print('\n' + '=' * 72 + f'\n{tieu_de}\n' + '=' * 72)


if __name__ == '__main__':
    runs = pd.read_csv('logix_runs.csv')
    reqs = pd.read_csv('logix_requests.csv', keep_default_na=False)
    kiem_tra_dap_an_biet_truoc()
    print(f'  p=0,8 k=2: {so_lan_chay_ky_vong(0.8, 2):.2f} · p=0,8 k=∞: {so_lan_chay_ky_vong(0.8):.2f} · '
          f'hệ số k=3: {he_so_chi_phi_moi_viec_thanh_cong(0.8, 3):.2f}')

    in_bang('A2 · Mô hình chi phí từ trace (xem_lai, lam_lai, tong, cps: simulated)')
    ket_qua = mo_hinh(runs, reqs)
    for ten, gia_tri in ket_qua.items():
        print(f'{ten:16s} {gia_tri:>14,.1f}')
    print(f'phút xem lại [sim] {reqs.phut_xem_lai_simulated.astype(float).sum():,.0f} · '
          f'phút làm lại [sim] {reqs.phut_lam_lai_simulated.astype(float).sum():,.0f} · '
          f'số lần gọi tool {runs.tool_calls.sum():,}')
    goc = ket_qua['cps']
    print(f'cps / hoá đơn mỗi yêu cầu = {goc / ket_qua["hoa_don_moi_yc"]:.1f} lần')
    for k in ('token', 'tool', 'xem_lai', 'lam_lai'):
        print(f'  tỉ trọng {k:8s} {ket_qua[k] / ket_qua["tong"] * 100:5.1f}%')
    khong_tc = int((reqs.ket_qua != 'thanh_cong').sum())
    chuyen = int((reqs.ket_qua == 'chuyen_nhan_vien').sum())
    he_thong = (ket_qua['tong'] + khong_tc * BASELINE) / len(reqs)
    print(f'không thành công {khong_tc} (chuyển nhân viên {chuyen}) · chi phí cả hệ thống mỗi yêu cầu '
          f'{he_thong:,.0f} đ = {he_thong / BASELINE:.2f}× [sim]')

    in_bang('A3 · Tách theo loại (cps: simulated)')
    for loai in ['noi_dia', 'hang_nang', 'quoc_te', 'doi_tac']:
        sub = reqs[reqs.loai == loai]
        r = mo_hinh(runs, sub)
        so_chay = runs[runs.request_id.isin(sub.request_id)].shape[0] / len(sub)
        print(f'{loai:10s} n={len(sub):4d}  thành công {r["thanh_cong"] / len(sub) * 100:5.1f}%  '
              f'lần chạy/yc {so_chay:4.2f}  cps {r["cps"]:8,.0f} đ  {r["cps"] / BASELINE:4.2f}×')
    ok_theo_lan = (runs.assign(ok=(runs.status == 'ok').astype(int))
                   .merge(reqs[['request_id', 'loai']]).pivot_table(index='loai', columns='attempt', values='ok'))
    print('Tỉ lệ ok theo lần thử:\n' + (ok_theo_lan * 100).round(1).to_string())

    in_bang('A4 · Chi phí cố định 40 triệu/tháng, phạm vi noi_dia + hang_nang [sim]')
    pv = reqs[reqs.loai.isin(['noi_dia', 'hang_nang'])]
    r_pv = mo_hinh(runs, pv)
    for ten, kl in [('45.000 yc/tháng', 45000), ('một nửa', 22500)]:
        viec = kl * r_pv['thanh_cong'] / len(reqs)
        co_dinh = 40_000_000 / viec
        print(f'{ten:16s} việc thành công/tháng {viec:9,.0f}  cố định/việc {co_dinh:6,.0f} đ  '
              f'cps {r_pv["cps"]:,.0f} + cố định = {r_pv["cps"] + co_dinh:,.0f} đ = {(r_pv["cps"] + co_dinh) / BASELINE:.2f}×')

    in_bang('B1 · Độ nhạy (cps: simulated)')
    kich_ban = {
        'Giá token gấp đôi': dict(gia_vao=52, gia_ra=260),
        'Giá token giảm một nửa': dict(gia_vao=13, gia_ra=65),
        'Xem lại gấp đôi': dict(he_so_xem_lai=2),
        'Xem lại giảm một nửa': dict(he_so_xem_lai=0.5),
        'Làm lại gấp đôi': dict(he_so_lam_lai=2),
        'Làm lại giảm một nửa': dict(he_so_lam_lai=0.5),
        'Lương tăng 25%': dict(luong_phut=2500),
        'Tối đa 2 lần chạy': dict(max_lan_chay=2),
        'Chỉ 1 lần chạy': dict(max_lan_chay=1),
    }
    print(f'{"Gốc":25s} {goc:8,.0f}')
    for ten, kw in kich_ban.items():
        cps = mo_hinh(runs, reqs, **kw)['cps']
        print(f'{ten:25s} {cps:8,.0f} {(cps / goc - 1) * 100:+6.1f}%')
    cap = mo_hinh(runs, reqs, gia_vao=52, gia_ra=260, he_so_xem_lai=2)['cps']
    print(f'B2 · token ×2 + xem lại ×2: {cap:,.0f} đ ({(cap / goc - 1) * 100:+.1f}%)')

    in_bang('B3 · Giới hạn số lần chạy: chi phí cả hệ thống [sim]')
    for k in (1, 2, 3):
        r = mo_hinh(runs, reqs, max_lan_chay=k)
        ktc = len(reqs) - r['thanh_cong']
        print(f'{k} lần: trợ lý {r["tong"]:12,.0f}  không thành công {ktc:4d}  '
              f'cả hệ thống {r["tong"] + ktc * BASELINE:12,.0f}  cps {r["cps"]:7,.0f}')

    in_bang('B4 · Xem lại 100% cho noi_dia + hang_nang (5 phút/lần, làm lại 9 phút/ca) [sim]')
    run_pv = runs[runs.request_id.isin(pv.request_id)]
    co_ok = run_pv[run_pv.status == 'ok'].request_id.nunique()
    so_lam_lai = int((pv.ket_qua == 'lam_lai').sum())
    may = (run_pv.tokens_in / 1000 * GIA_VAO + run_pv.tokens_out / 1000 * GIA_RA + run_pv.tool_calls * GIA_TOOL).sum()
    tc_pv = int((pv.ket_qua == 'thanh_cong').sum())
    tb_lam_lai = reqs[reqs.ket_qua == 'lam_lai'].phut_lam_lai_simulated.astype(float)
    for phut_ll in (9, tb_lam_lai.mean()):
        tong = co_ok * 5 * LUONG_PHUT + so_lam_lai * phut_ll * LUONG_PHUT + may
        hoa_von = (BASELINE * tc_pv - so_lam_lai * phut_ll * LUONG_PHUT - may) / (co_ok * LUONG_PHUT)
        print(f'làm lại {phut_ll:4.1f} phút: yc có ok {co_ok}, ca làm lại {so_lam_lai}, máy {may:,.0f} → '
              f'tổng {tong:,.0f} / {tc_pv} = {tong / tc_pv:,.0f} đ = {tong / tc_pv / BASELINE:.2f}×; '
              f'hoà vốn khi xem lại ≤ {hoa_von:.1f} phút')
    print(f'phút làm lại trung bình [sim] {tb_lam_lai.mean():.1f}, trung vị {tb_lam_lai.median():.1f}')

    in_bang('D1 · Cỡ mẫu (baseline 0,70; +5 điểm; alpha 0,05; power 0,8; ICC 0,02)')
    n5 = co_mau(0.70, 0.75)
    de75 = he_so_thiet_ke(75)
    n_b = math.ceil(n5 * de75)
    print(f'a) theo yêu cầu: {n5} mỗi nhóm')
    print(f'b) theo nhân viên m=75: DE {de75:.2f} → {n_b} mỗi nhóm → {math.ceil(n_b / 75)} người/nhóm, '
          f'tổng {2 * math.ceil(n_b / 75)} > 40')
    print(f'c) 20 nhân viên/nhóm: tối đa {20 / 0.02:,.0f} < {n5}')
    print(f'd) 6 depot/nhóm: tối đa {6 / 0.02:,.0f}')
    n6 = co_mau(0.70, 0.76)
    m = 1
    while 20 * m / he_so_thiet_ke(m) < n6:
        m += 1
    print(f'e) chênh 6 điểm: {n6}/nhóm; 20 người/nhóm cần m ≥ {m} yc/người (DE {he_so_thiet_ke(m):.2f})')
    from statsmodels.stats.proportion import proportion_effectsize
    from statsmodels.stats.power import NormalIndPower
    pw = NormalIndPower().power(proportion_effectsize(0.75, 0.70), nobs1=n6, alpha=0.05)
    print(f'power ở mức 5 điểm nếu chỉ có n={n6}/nhóm: {pw:.2f}')
    print(f'mo_lai_trong_7_ngay hiện tại: {reqs.mo_lai_trong_7_ngay.astype(int).mean() * 100:.2f}% '
          f'({reqs.mo_lai_trong_7_ngay.astype(int).sum()}/{len(reqs)}); trong phạm vi '
          f'{pv.mo_lai_trong_7_ngay.astype(int).mean() * 100:.2f}%')

    in_bang('E1 · Ba chỉ số tính thử')
    chinh = ((reqs.dong_trong_24h.astype(int) == 1) & (reqs.mo_lai_trong_7_ngay.astype(int) == 0))
    xem = reqs[reqs.duoc_xem_lai.astype(int) == 1]
    bo_qua = xem.quyet_dinh_xem_lai.isin(['sua', 'bo'])
    an_toan = reqs.mo_lai_trong_7_ngay.astype(int) == 1
    print(f'chính   {chinh.mean() * 100:.2f}% ({chinh.sum()}/{len(reqs)})')
    print(f'dùng    {bo_qua.mean() * 100:.2f}% ({bo_qua.sum()}/{len(xem)})')
    print(f'an toàn {an_toan.mean() * 100:.2f}% ({an_toan.sum()}/{len(reqs)})')
    print(f'tỉ lệ làm lại trong phạm vi: {(pv.ket_qua == "lam_lai").mean() * 100:.1f}%')
