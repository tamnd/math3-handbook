---
title: "Tóm tắt"
source: content/N8-fourier-analysis/11-uncertainty/summary.md
source_hash: "55ab3e23"
translator: agent
reviewed_by: ""
---

- Một hàm trong $L^1(\mathbb{R})$ có giá compact có biến đổi là một hàm nguyên, nên $f$ và $\hat f$ không thể cùng có giá compact trừ khi $f = 0$ (@prop:uncp-compact-support).
- Bất đẳng thức Heisenberg $\lVert f \rVert^2 \le 4\pi \lVert xf \rVert \lVert \xi \hat f \rVert$ đúng trên $L^2(\mathbb{R})$, và $\Delta(f) \Delta(\hat f) \ge \frac{1}{4\pi}$ (@thm:uncp-heisenberg). Chỉ các hàm Gauss cho dấu bằng (@prop:uncp-equality).
- Các hàm Hermite là các hàm riêng của dao động tử điều hòa, với các trị riêng $2\pi(2n + 1)$. Trị riêng nhỏ nhất cho bất đẳng thức Heisenberg (@prop:uncp-oscillator).
- Hai cận Gauss với $ab = 1$ chỉ để lại $c \, e^{-\pi a x^2}$, và với $ab > 1$ chỉ để lại $0$ (@thm:uncp-hardy). Chứng minh dùng một nguyên lý cực đại trong một hình quạt (@prop:uncp-phragmen-lindelof).
- Một hàm trong $L^2(\mathbb{R})$ có băng tần giới hạn trong $[-M, M]$ khi và chỉ khi nó mở rộng được thành một hàm nguyên kiểu mũ $2\pi M$ (@thm:uncp-paley-wiener).
- Trên $\mathbb{Z}/N\mathbb{Z}$ giá của $f$ và $\hat f$ có các cỡ với tích ít nhất là $N$ (@thm:uncp-donoho-stark), và các nhóm con cho dấu bằng (@prop:uncp-subgroups).
- Biến đổi Fourier thời gian ngắn giữ nguyên năng lượng và xác định $f$ (@prop:uncp-stft-inversion). Mỗi nguyên tử chiếm một hộp có diện tích ít nhất là $\frac1\pi$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu(f)$ | trung bình của mật độ của một hàm trong $L^2$ | @sec:uncp-heisenberg |
| $\Delta(f)$ | độ phân tán của một hàm trong $L^2$ | @sec:uncp-heisenberg |
| $C$ | toán tử sinh hạt $x - \frac{1}{2\pi} \frac{d}{dx}$ | @sec:uncp-oscillator |
| $D$ | toán tử hủy hạt $x + \frac{1}{2\pi} \frac{d}{dx}$ | @sec:uncp-oscillator |
| $\operatorname{supp} f$ | các điểm mà tại đó $f$ khác 0 | @sec:uncp-finite |
| $V_g f$ | biến đổi Fourier thời gian ngắn với cửa sổ $g$ | @sec:uncp-gabor |
