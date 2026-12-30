# lumifield-lab

Kiểm toán định lượng abstract arXiv:2612.46125 — *LumiField: Light
Videos Like CG - Video Relighting with Surface-Aligned Irradiance
Fields* (Zhuocheng Li, Chunyue Ma, Fei Zhu, Meng Gai, Guoping Wang,
Sheng Li, nộp 29/12/2026). Chỉ đọc abstract chính thức, không chạy
hệ thống gốc; số hữu tỉ chính xác bằng `Fraction`, thư viện chuẩn
thuần.

## Khẳng định gốc trong abstract

LumiField chiếu sáng lại video bằng điều kiện đáp ứng bề mặt: lớp
Light biểu diễn chiếu sáng đích là outgoing diffuse radiance **E/π**
của bề mặt Lambertian albedo đơn vị, làm tường minh suy giảm không
gian, màu và tầm nhìn độc lập với phản xạ bề mặt. Construction tower
được giám sát độc lập dự đoán đáp ứng này từ hình học cảnh và tham số
đèn đích, truy vấn bộ nhớ cảnh xuyên khung; adapter mã hóa trường
thành residual đặc trưng căn không gian cho video diffusion
transformer **đóng băng**, đường video nguồn cấp ngoại hình và chuyển
động. Cùng giao diện chỉnh được vị trí, màu, cường độ đèn, nhiều đèn
và nhiều kiểu emitter. Nhóm tác giả giới thiệu **RPDE** (Relative
Photometric Displacement Error) đo độ bám sáng, chống shortcut quang
trắc làm phồng metric tái tạo thường. Kết quả: **PSNR cải thiện
5,41 dB** và **RPDE giảm hơn 50%** so với baseline tốt nhất cho từng
metric. Abstract không in dataset, số video/khung, độ phân giải, tên
hay số baseline, PSNR/RPDE tuyệt đối, kết quả từng trục chỉnh sáng,
độ phân tán, thời gian chạy, hay ablation từng thành phần.

## Phát hiện

- **+5,41 dB là cắt 71,23% MSE:** tỉ lệ MSE còn 10^(−0,541) ≈
  **28,77%**, RMSE còn ≈ 53,64%. Làm tròn 2 chữ số thập phân chỉ dao
  động MSE còn lại trong [28,74%; 28,81%) — headline chính xác,
  nhưng là tỉ lệ, không phải mức.
- **Không mức nền thì độ lớn tuyệt đối không đọc được:** cùng
  +5,41 dB trên nền 20 dB cắt ≈ 0,00712 MSE tuyệt đối (MAX=1), trên
  nền 35 dB chỉ cắt ≈ 0,000225 — nhỏ hơn **31,6 lần**. Abstract
  không in PSNR của baseline hay của LumiField.
- **RPDE "hơn 50%" chỉ là cận dưới:** phần còn lại dưới 50% của
  baseline tốt nhất; còn 49% hay còn 1% đều khớp. Không mức tuyệt
  đối nên 0,02 → dưới 0,01 và 2,0 → dưới 1,0 không phân biệt được,
  và RPDE là metric do chính bài giới thiệu, công thức/kiểm chứng
  không có trong abstract.
- **"Baseline tốt nhất cho từng metric" là điểm mạnh thật:** thắng
  baseline tốt nhất ở từng metric thì thắng mọi baseline ở từng
  metric, biên so với baseline còn lại còn lớn hơn — cặp headline là
  cận dưới đồng thời so với bất kỳ baseline đơn lẻ nào. Điểm mù là
  **số baseline không in**: tốt nhất trong 2 và tốt nhất trong 20 là
  hai khẳng định rất khác nhau.
- **Đồ chơi shortcut: PSNR đơn độc không chứng minh bám sáng.** Hai
  pixel đích (0,2; 0,8): đầu ra phẳng đúng trung bình (0,5; 0,5) có
  MSE 0,09, đầu ra đảo ngược không gian (0,8; 0,2) có MSE 0,36 —
  phẳng thắng đảo ngược **6,02 dB**, hơn cả headline 5,41 dB, dù
  bám sáng không gian bằng 0. Đây là lý do RPDE tồn tại; đồng thời
  cho thấy nửa PSNR của headline không tự nó nói về bám sáng.
- **Gộp che trục hỏng:** 5 trục chỉnh × 2 metric = 10 ô, abstract in
  2 số gộp. Trọng số bằng nhau, trung bình +5,41 dB tương thích với
  4 trục +7 dB và 1 trục **−0,95 dB**; RPDE 4 trục −66% và 1 trục
  **+14%** cho trung bình −50%. Một trục chỉnh hỏng hoàn toàn tương
  thích về số học với headline.
- **Gộp che video:** trung bình +5,41 dB trên 10 video tương thích
  với 9 video +1 dB và 1 video +45,1 dB. Không số video, trung vị,
  tỉ lệ thắng hay độ phân tán.
- **Thang E/π và clipping không bàn:** hệ số 1/π ≈ 0,3183; nếu biểu
  diễn chuẩn hóa [0,1] thì E > π ≈ 3,1416 đã vượt thang trước khi
  nhân albedo. Dải cường độ đèn, xử lý HDR và cách nhiều đèn cộng
  dồn qua ngưỡng không có trong abstract.

## Chạy

```bash
python3 benchmark.py          # 6 bảng kiểm toán
python3 -m unittest -v        # 11 test
```

## English summary

Quantitative audit of the arXiv:2612.46125 abstract using exact
`Fraction` arithmetic, standard library only. The +5.41 dB PSNR gain
means MSE falls to about 28.77% (a 71.23% cut), but with no absolute
PSNR reported the same gain cuts 31.6x less absolute MSE from a
35 dB base than from a 20 dB base. The RPDE claim is only a lower
bound (remaining under 50%, compatible with 49% or 1%). Beating the
best baseline per metric does make the headline pair a simultaneous
lower bound against every single baseline, but the number of
baselines is unreported. A two-pixel toy shows a flat mean-matched
output beating a spatially inverted one by 6.02 dB with zero spatial
lighting adherence, and equal-weight aggregation over the 5 edit
axes is compatible with one axis at −0.95 dB PSNR / +14% RPDE.
