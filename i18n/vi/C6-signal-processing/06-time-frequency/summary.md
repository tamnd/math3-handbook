---
title: "Tóm tắt"
source: content/C6-signal-processing/06-time-frequency/summary.md
source_hash: "a00dcb00"
translator: agent
reviewed_by: ""
---

- Biến đổi thời gian ngắn với một cửa sổ có chuẩn $1$ giữ nguyên năng lượng, và một cửa sổ thứ hai có thể đưa ta trở về (@thm:tfrq-orthogonality). Một giá trị thấy tín hiệu qua một hộp có diện tích ít nhất là $\frac1\pi$ (@prop:tfrq-box). Một cửa sổ dài tách được các âm thuần, và một cửa sổ ngắn tách được các tiếng tách.
- Một bản ghi trở lại được từ các đoạn của nó nếu các tích của hai cửa sổ có tổng là hằng số (@prop:tfrq-overlap-add). Cửa sổ Hann với bước dịch $\frac N4$ cho $2$, và bình phương của nó cho $\frac32$.
- Thuật toán Griffin-Lim tìm một bản ghi có các môđun cho trước. Sai số của nó không bao giờ tăng, nhưng nó có thể dừng ở một bản ghi sai (@prop:tfrq-griffin-lim).
- Một khung giữ năng lượng của mỗi vectơ giữa $A$ và $B$. Khung đối ngẫu dựng lại vectơ, với các hệ số có năng lượng nhỏ nhất (@thm:tfrq-dual-frame). Một phép lặp đơn giản tính các hệ số này với thừa số $\frac{B - A}{B + A}$ trong mỗi bước (@prop:tfrq-frame-algorithm).
- Với một cửa sổ có giá trong một khoảng có độ dài $\frac1b$, toán tử khung của hệ Gabor là phép nhân với $\frac1b G$ (@thm:tfrq-painless). Có các khung chặt trơn với mỗi $ab < 1$ (@prop:tfrq-smooth-tight).
- Tại $ab = 1$, cửa sổ của một cơ sở trực chuẩn có độ phân tán vô hạn theo thời gian hoặc theo tần số (@thm:tfrq-balian-low).
- Các côsin nhân với cửa sổ và chồng lên nhau tạo thành một cơ sở trực chuẩn, cả với một cửa sổ trơn (@thm:tfrq-mdct).
- Tín hiệu giải tích giữ lại các tần số dương và cho tần số tức thời. Đường gờ của một tín hiệu chirp hẹp nhất với $\sigma^2 = \frac{1}{4\pi|c|}$ (@prop:tfrq-chirp).
- Phân bố Wigner không cần cửa sổ và có các phân phối biên đúng, nhưng nó có các số hạng chéo (@prop:tfrq-wigner).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_g f$ | biến đổi Fourier thời gian ngắn với cửa sổ $g$ | @sec:tfrq-stft |
| $g_{x, \xi}$ | cửa sổ $g$ được dời đến thời điểm $x$ và tần số $\xi$ | @sec:tfrq-stft |
| $\Delta(g)$ | độ phân tán của một hàm trong $L^2$ | @sec:tfrq-stft |
| $g_\sigma$ | cửa sổ Gauss có độ phân tán $\sigma$ | @sec:tfrq-stft |
| $X_m[k]$ | biến đổi thời gian ngắn của một bản ghi | @sec:tfrq-discrete |
| $\Phi$ | ánh xạ phân tích, từ một vectơ đến các hệ số của nó | @sec:tfrq-frames |
| $\Phi^+$ | giả nghịch đảo của ánh xạ phân tích | @sec:tfrq-discrete |
| $\tilde\varphi_n$ | các vectơ của khung đối ngẫu | @sec:tfrq-frames |
| $f_+$ | tín hiệu giải tích của một hàm thực $f$ | @sec:tfrq-chirp |
| $\nu_f(t)$ | tần số tức thời của $f$ tại $t$ | @sec:tfrq-chirp |
| $W_f(x, \xi)$ | phân bố Wigner của $f$ | @sec:tfrq-chirp |
