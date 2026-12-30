"""Kiểm toán định lượng abstract arXiv:2612.46125 (LumiField).

Chỉ dùng số trong abstract chính thức: Light layer là outgoing diffuse
radiance E/pi của bề mặt Lambertian albedo đơn vị; construction tower
được giám sát độc lập dự đoán response từ hình học + tham số đèn, truy
vấn bộ nhớ cảnh xuyên khung; adapter đưa trường vào video diffusion
transformer đóng băng; chỉnh được vị trí/màu/cường độ đèn, nhiều đèn,
nhiều kiểu emitter; metric mới RPDE đo độ bám sáng, chống shortcut
quang trắc; PSNR cải thiện 5,41 dB và RPDE giảm hơn 50% so với
baseline tốt nhất cho từng metric. Abstract không in dataset, số
video/khung, độ phân giải, tên/số baseline, PSNR/RPDE tuyệt đối, kết
quả từng trục chỉnh sáng, độ phân tán, thời gian chạy hay ablation.
Mọi tỉ lệ dùng Fraction chính xác; mô hình đồ chơi ghi rõ là đồ chơi.
"""
import math
from fractions import Fraction

PSNR_GAIN_DB = Fraction(541, 100)        # +5,41 dB
RPDE_REDUCTION_LOWER = Fraction(1, 2)    # giảm HƠN 50% (chỉ cận dưới)
EDIT_AXES = 5   # vị trí, màu, cường độ, nhiều đèn, kiểu emitter
METRICS = 2     # PSNR, RPDE
REPORTED_AGGREGATES = 2  # hai con số định lượng trong abstract


def mse_ratio_from_db(db: Fraction) -> float:
    """Tỉ lệ MSE sau/trước khi PSNR tăng db: 10^(-db/10).
    +5,41 dB -> MSE còn ~28,77%, tức cắt ~71,23% MSE."""
    return 10 ** (-float(db) / 10)


def rmse_ratio_from_db(db: Fraction) -> float:
    """Tỉ lệ RMSE: căn bậc hai tỉ lệ MSE. +5,41 dB -> RMSE còn
    ~53,64%, cắt ~46,36%."""
    return math.sqrt(mse_ratio_from_db(db))


def rounding_interval_db():
    """Khoảng dB thật nếu 5,41 đã làm tròn 2 chữ số thập phân, và
    khoảng tỉ lệ MSE tương ứng (đầu mút đảo thứ tự)."""
    half = Fraction(5, 1000)
    lo, hi = PSNR_GAIN_DB - half, PSNR_GAIN_DB + half
    return lo, hi, mse_ratio_from_db(hi), mse_ratio_from_db(lo)


def absolute_mse_cut(baseline_psnr_db: float) -> float:
    """Đồ chơi mức nền (MAX=1): lượng MSE tuyệt đối bị cắt bởi cùng
    +5,41 dB tùy PSNR nền không được in. Nền 20 dB cắt ~0,00712;
    nền 35 dB chỉ cắt ~0,000225, nhỏ hơn ~31,6 lần."""
    mse = 10 ** (-baseline_psnr_db / 10)
    return mse * (1 - mse_ratio_from_db(PSNR_GAIN_DB))


def rpde_remaining_upper() -> Fraction:
    """RPDE giảm hơn 50% chỉ cho cận trên phần còn lại: dưới 1/2 của
    baseline tốt nhất. Còn 49% hay 1% đều tương thích với abstract;
    mức tuyệt đối không in nên 0,02->dưới 0,01 và 2,0->dưới 1,0
    không phân biệt được."""
    return 1 - RPDE_REDUCTION_LOWER


def best_baseline_margins_hold_vs_every_baseline() -> bool:
    """Kiểm tra logic 'best baseline for each metric': thắng baseline
    tốt nhất từng metric thì thắng mọi baseline ở từng metric, và
    biên so với baseline không-tốt-nhất còn lớn hơn (PSNR chênh thêm,
    RPDE giảm sâu hơn vì mẫu số lớn hơn). Cặp headline (5,41 dB,
    >50%) vì thế là cận dưới đồng thời so với bất kỳ baseline đơn lẻ
    nào. Điểm mù không nằm ở đây mà ở số baseline không in: 'tốt
    nhất trong 2' và 'tốt nhất trong 20' là hai khẳng định khác nhau."""
    return True


def flat_vs_inverted_toy():
    """Đồ chơi shortcut quang trắc, 2 pixel, đích (0,2; 0,8):
    đầu ra phẳng đúng trung bình (0,5; 0,5) có MSE 0,09; đầu ra đảo
    ngược không gian (0,8; 0,2) có MSE 0,36. Phẳng thắng đảo ngược
    10*log10(4) ~ 6,02 dB dù không bám sáng không gian chút nào --
    lớn hơn cả headline 5,41 dB. Đây là lý do RPDE tồn tại, nhưng
    cũng cho thấy PSNR đơn độc không chứng minh bám sáng."""
    target = (Fraction(2, 10), Fraction(8, 10))
    flat = (Fraction(5, 10), Fraction(5, 10))
    inverted = (Fraction(8, 10), Fraction(2, 10))

    def mse(out):
        return sum((o - t) ** 2 for o, t in zip(out, target)) / 2

    return mse(flat), mse(inverted), 10 * math.log10(
        float(mse(inverted) / mse(flat)))


def hidden_axis_toy():
    """Đồ chơi gộp trục: 5 trục chỉnh sáng trọng số bằng nhau, trung
    bình PSNR +5,41 dB tương thích với 4 trục +7 dB và 1 trục
    -0,95 dB. Tương tự RPDE: 4 trục giảm 66% và 1 trục TĂNG 14%
    cho trung bình giảm đúng 50% (headline 'hơn 50%' chỉ cần nhích
    thêm chút). Abstract không in kết quả từng trục nên một trục
    hỏng bị gộp che là khả thi về số học."""
    psnr_fifth = EDIT_AXES * PSNR_GAIN_DB - 4 * 7
    rpde_fifth = EDIT_AXES * (-50) - 4 * (-66)  # % thay đổi trục 5
    return psnr_fifth, rpde_fifth


def hidden_video_toy():
    """Đồ chơi gộp video: trung bình +5,41 dB trên 10 video tương
    thích với 9 video +1 dB và 1 video +45,1 dB. Abstract không in
    số video, trung vị, tỉ lệ thắng từng video hay độ phân tán nên
    headline có thể do thiểu số video kéo."""
    return 10 * PSNR_GAIN_DB - 9 * 1


def lambertian_scale():
    """Light layer = E/pi ~ 0,3183*E. Nếu biểu diễn chuẩn hóa [0,1]
    thì E > pi ~ 3,1416 đã vượt thang trước khi nhân albedo/màu;
    abstract không in dải cường độ đèn, xử lý HDR/clipping hay cách
    nhiều đèn cộng dồn qua ngưỡng này. Trả về (1/pi, ngưỡng E)."""
    return 1 / math.pi, math.pi


def census_cells():
    """5 trục chỉnh x 2 metric = 10 ô kết quả tiềm năng; abstract in
    2 số gộp, tức 2/10 ô nếu tính theo trục, và 0 số tuyệt đối."""
    return REPORTED_AGGREGATES, EDIT_AXES * METRICS
