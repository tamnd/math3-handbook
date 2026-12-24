---
title: "Tóm tắt"
source: content/C6-signal-processing/02-sampling/summary.md
source_hash: "355bbae9"
translator: agent
reviewed_by: ""
---

- Ở tốc độ $F$, các âm $\nu$ và $|\nu - jF|$ có cùng các mẫu côsin. Có đúng một tần số như vậy nằm trong $[0, \frac F2]$ (@prop:smpl-folding, @alg:smpl-fold).
- Phổ của các mẫu bằng $F$ lần tổng các bản sao của $\hat f$ dời đi những bội của $F$ (@thm:smpl-spectrum).
- Các hàm $\sqrt F \operatorname{sinc}(Ft - n)$ là một hệ trực chuẩn đầy đủ của $\mathcal{B}_F$ (@thm:smpl-orthonormal). Vì vậy bộ lọc lý tưởng đặt trước phép lấy mẫu cho xấp xỉ tốt nhất (@prop:smpl-prefilter).
- Ở $\lambda > 1$ lần tốc độ Nyquist có các nhân giảm nhanh, và những sai số nhỏ của các mẫu vẫn nhỏ (@prop:smpl-fast-kernel). Hữu hạn mẫu bị mất là nghiệm của một hệ tuyến tính (@thm:smpl-missing).
- Một khâu giữ có thừa số $\operatorname{sinc}(\frac \xi F)$, bằng $-3.92$ dB tại $\frac F2$. Phép nối bằng đoạn thẳng có bình phương của thừa số đó (@prop:smpl-hold).
- Với $B$ bit, một sin dùng hết dải có tỉ số tín hiệu trên nhiễu là $6.02\, B + 1.76$ dB, nếu sai số có phân phối đều (@prop:smpl-quantization-snr). Nhiễu rung được trừ đi làm cho sai số có phân phối đều và độc lập với đầu vào (@thm:smpl-dither).
- Một bộ chuyển đổi sigma-delta gửi đi các bit và giữ một trạng thái trong $[-1, 1]$ (@lem:smpl-sigma-delta-state). Các bit sau khi lọc có sai số không quá $\frac C\lambda$ (@thm:smpl-sigma-delta).
- Một tín hiệu trong các dải $\pm[a, b]$ cần tốc độ $2(b - a)$ nếu $\frac{a}{b - a}$ là một số nguyên (@prop:smpl-bandpass). Các mẫu không đều cách nhau không quá $\delta < \frac1W$ xác định $f$ bằng một phép lặp với thừa số $\delta W$ (@thm:smpl-irregular).
- Giảm mẫu cộng $M$ bản sao đã giãn ra của phổ, còn tăng mẫu co phổ lại (@prop:smpl-resampling).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{B}_F$ | không gian các hàm trong $L^2(\mathbb{R})$ có băng tần giới hạn trong $[-F/2, F/2]$ | @sec:smpl-space |
| $P_F$ | bộ lọc lý tưởng, giữ các tần số trong $[-F/2, F/2]$ và loại bỏ các tần số khác | @sec:smpl-space |
| $Hx$ | khâu giữ bậc không của một tín hiệu $x$, giữ mỗi mẫu cho đến mẫu tiếp theo | @sec:smpl-hold |
| $Lx$ | hàm nối các mẫu của một tín hiệu $x$ bằng các đoạn thẳng | @sec:smpl-hold |
| $Q(x)$ | bộ lượng tử hóa đều, bội của bước $\Delta$ gần $x$ nhất | @sec:smpl-quantization |
| $\downarrow_M x$ | giảm mẫu, giữ các giá trị của một tín hiệu $x$ tại các bội của $M$ | @sec:smpl-rate |
| $\uparrow_M x$ | tăng mẫu, đặt $M - 1$ số không sau mỗi giá trị của một tín hiệu $x$ | @sec:smpl-rate |
