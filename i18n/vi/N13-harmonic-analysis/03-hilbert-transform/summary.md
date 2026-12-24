---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/03-hilbert-transform/summary.md
source_hash: "277ebc11"
translator: agent
reviewed_by: ""
---

- Toán tử $H$ có ký hiệu $-i \operatorname{sgn} \xi$ trên $L^2(\mathbb{R})$. Biến đổi của một khối có các lôgarit ở hai đầu và giảm như $\frac1x$, nên không có cận nào trên $L^\infty$ hay $L^1$ (@eq:hht-block).
- Với $f \in L^2 \cap L^\infty$ ta có $(Hf)^2 = f^2 + 2 H(f \, Hf)$ (@lem:hht-square). Vậy $H$ bị chặn trên $L^p(\mathbb{R})$ với $1 < p < \infty$, với hằng số $\cot \frac{\pi}{2p}$ cho $p = 2, 4, 8, \dots$ (@thm:hht-riesz).
- Với $f \in L^1(\mathbb{R})$ ta có $\alpha \, |\{ |Hf| > \alpha \}| \le 9 \lVert f \rVert_1$ (@thm:hht-kolmogorov). Chứng minh chia $f$ thành một phần bị chặn và các mảnh có tích phân $0$.
- Với mỗi tập $E$ có độ đo hữu hạn và $\alpha > 0$ ta có $|\{ |H 1_E| > \alpha \}| = \frac{2|E|}{\sinh \pi \alpha}$ (@thm:hht-stein-weiss).
- Với $f \in L^p(\mathbb{R})$, $1 \le p < \infty$, các hàm cực đại của $Hf$ và $f$ kiểm soát $H^* f$ (@thm:hht-cotlar), và $H_\varepsilon f(x) \to Hf(x)$ với hầu khắp $x$ (@cor:hht-pointwise).
- Các toán tử $S_R$ và $S_N$ được làm từ các bản sao được điều biến của $H$. Vậy các tổng riêng hội tụ trong $L^p$ với $1 < p < \infty$, và điều này sai với $p = 1$ (@thm:hht-partial-sums).
- Một chuỗi trực giao với $\sum |a_k|^2 (1 + \log_2 k)^2 < \infty$ hội tụ hầu khắp nơi (@thm:hht-rademacher-menshov). Định lý Carleson bỏ được lôgarit cho chuỗi Fourier (@rem:hht-carleson).
- Một toán tử bị chặn trên $L^2(\mathbb{R})$ giao hoán với các phép tịnh tiến và các phép co giãn, và phản giao hoán với phép phản xạ, là một bội của $H$ (@prop:hht-characterization).
- Ma trận $\frac{1}{i - j}$, $i \ne j$, có chuẩn $\pi$ trên $\ell^2(\mathbb{Z})$ (@thm:hht-discrete), và nó bị chặn trên $\ell^p(\mathbb{Z})$ với $1 < p < \infty$ (@cor:hht-discrete-lp).
- Biến đổi Fourier rời rạc tính $H$ với một sai số do chu kỳ (@alg:hht-fft), và phương pháp chia đôi tìm các tập mức của $H 1_E$ (@alg:hht-level-set).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N_p$ | chuẩn của $H$ trên không gian với số mũ $p$ | @sec:hht-riesz |
| $H_\varepsilon f$ | biến đổi bị cắt | @sec:hht-truncations |
| $H^* f$ | biến đổi Hilbert cực đại | @sec:hht-truncations |
| $\tilde f$ | hàm liên hợp tuần hoàn | @sec:hht-fourier |
| $S_R, S_N$ | các tích phân riêng và các tổng riêng | @sec:hht-fourier |
| $\mathcal{C}$ | toán tử Carleson | @sec:hht-fourier |
| $H_d$ | biến đổi Hilbert rời rạc | @sec:hht-discrete |
