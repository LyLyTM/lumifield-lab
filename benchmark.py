"""In 6 bảng kiểm toán từ số trong abstract arXiv:2612.46125."""
from fractions import Fraction

import lumifield_lab as lab

print("== Bảng 1: census con số trong abstract ==")
rep, total = lab.census_cells()
print(f"{lab.EDIT_AXES} trục chỉnh sáng x {lab.METRICS} metric = {total} ô; "
      f"abstract in {rep} số gộp, 0 số tuyệt đối, 0 tên baseline/dataset")

print("\n== Bảng 2: +5,41 dB PSNR đổi ra MSE/RMSE ==")
print(f"MSE còn {lab.mse_ratio_from_db(lab.PSNR_GAIN_DB)*100:.2f}% "
      f"(cắt {(1-lab.mse_ratio_from_db(lab.PSNR_GAIN_DB))*100:.2f}%); "
      f"RMSE còn {lab.rmse_ratio_from_db(lab.PSNR_GAIN_DB)*100:.2f}%")
lo, hi, mse_lo, mse_hi = lab.rounding_interval_db()
print(f"làm tròn 2dp: dB thật [{float(lo):.3f}; {float(hi):.3f}), "
      f"MSE còn [{mse_lo*100:.3f}%; {mse_hi*100:.3f}%)")

print("\n== Bảng 3: cùng +5,41 dB, mức nền không in (đồ chơi MAX=1) ==")
for base in (20, 25, 30, 35):
    print(f"nền {base} dB -> {base+5.41:.2f} dB, MSE tuyệt đối bị cắt "
          f"{lab.absolute_mse_cut(base):.6f}")

print("\n== Bảng 4: RPDE giảm hơn 50% và baseline tốt nhất từng metric ==")
print(f"RPDE còn dưới {float(lab.rpde_remaining_upper())*100:.0f}% của "
      f"baseline tốt nhất; còn 49% hay 1% đều khớp abstract")
print("thắng baseline tốt nhất từng metric => cặp headline là cận dưới "
      "đồng thời so với mọi baseline đơn lẻ; số baseline không in")

print("\n== Bảng 5: đồ chơi shortcut quang trắc 2 pixel ==")
flat, inv, gain = lab.flat_vs_inverted_toy()
print(f"đích (0,2; 0,8): phẳng đúng trung bình MSE {float(flat):.2f}, "
      f"đảo ngược không gian MSE {float(inv):.2f}")
print(f"phẳng thắng đảo ngược {gain:.2f} dB dù bám sáng không gian bằng 0 "
      f"(headline là 5,41 dB)")

print("\n== Bảng 6: gộp che trục/video hỏng (đồ chơi) ==")
psnr5, rpde5 = lab.hidden_axis_toy()
print(f"5 trục trọng số bằng: 4 trục +7 dB + 1 trục {float(psnr5):.2f} dB "
      f"= trung bình +5,41 dB")
print(f"RPDE: 4 trục -66% + 1 trục {rpde5:+d}% = trung bình -50%")
print(f"10 video: 9 video +1 dB + 1 video +{float(lab.hidden_video_toy()):.1f} dB "
      f"= trung bình +5,41 dB")
scale, thresh = lab.lambertian_scale()
print(f"Light layer E/pi: hệ số {scale:.4f}; E > pi = {thresh:.4f} vượt "
      f"thang [0,1] nếu chuẩn hóa (dải cường độ không in)")
