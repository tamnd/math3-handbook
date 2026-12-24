---
title: "Tóm tắt"
source: content/N8-fourier-analysis/06-plancherel/summary.md
source_hash: "52f7745c"
translator: agent
reviewed_by: ""
---

- Phép biến đổi giữ nguyên chuẩn $L^2$ trên $\mathcal{S}(\mathbb{R}^n)$ (@thm:plch-schwartz), và hàm hộp và $\frac{\sin \pi \xi}{\pi \xi}$ có cùng năng lượng.
- Phép biến đổi mở rộng từ $\mathcal{S}(\mathbb{R}^n)$ thành một toán tử unita của $L^2(\mathbb{R}^n)$, đó là biến đổi Fourier-Plancherel (@def:plch-transform-l2). Nó trùng với tích phân trên $L^1 \cap L^2$ và là giới hạn trong $L^2$ của các biến đổi của các hàm bị cắt (@thm:plch-plancherel, @prop:plch-limit).
- Các hàm Hermite $h_n$ thỏa mãn $\hat h_n = (-i)^n h_n$ (@prop:plch-hermite-transform), và các dạng chuẩn hóa của chúng là một hệ trực chuẩn đầy đủ của $L^2(\mathbb{R})$ (@thm:plch-hermite-basis). Phép biến đổi có các trị riêng $1, -i, -1, i$, và $\mathcal{F}^4 = I$ (@cor:plch-eigenvalues).
- Biến đổi của một tích của hai hàm thuộc $L^2$ là tích chập của các biến đổi của chúng (@prop:plch-product), và hàm tự tương quan là biến đổi ngược của phổ năng lượng $|\hat f|^2$ (@prop:plch-autocorrelation). Điều này cho $\int (\frac{\sin x}{x})^4 \, dx = \frac{2\pi}{3}$.
- Biến đổi Hilbert là nhân tử $-i \operatorname{sgn}(\xi)$. Nó unita với $H^2 = -I$ (@thm:plch-hilbert-unitary), và nó là giá trị chính của tích chập với $\frac{1}{\pi x}$ (@prop:plch-principal-value).
- Với $1 \le p \le 2$ phép biến đổi đưa $L^p$ vào $L^{p'}$ với chuẩn không quá $1$ (@thm:plch-hausdorff-young). Phép co giãn và các hàm chirp chứng tỏ rằng không có cặp số mũ nào khác dùng được.
- Các thuật toán tính các hàm Hermite bằng một hệ thức truy hồi ổn định (@alg:plch-hermite), so sánh các chuẩn của một hàm và của biến đổi của nó (@alg:plch-check), và tính biến đổi Hilbert bằng biến đổi Fourier nhanh (@alg:plch-hilbert).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{F}$ | biến đổi Fourier-Plancherel trên $L^2(\mathbb{R}^n)$ | @sec:plch-extension |
| $H_n$ | đa thức Hermite thứ $n$ | @sec:plch-hermite |
| $h_n$ | hàm Hermite thứ $n$ | @sec:plch-hermite |
| $e_n$ | hàm Hermite chuẩn hóa | @sec:plch-hermite |
| $A_f$ | hàm tự tương quan của $f$ | @sec:plch-convolution |
| $H$ | biến đổi Hilbert | @sec:plch-hilbert |
| $p'$ | số mũ liên hợp $p/(p - 1)$ | @sec:plch-lp |
