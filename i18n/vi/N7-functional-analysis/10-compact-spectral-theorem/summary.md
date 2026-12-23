---
title: "Tóm tắt"
source: content/N7-functional-analysis/10-compact-spectral-theorem/summary.md
source_hash: "4c5a8d18"
translator: agent
reviewed_by: ""
---

- Một toán tử tự liên hợp compact có trị riêng $\lVert T \rVert$ hoặc $-\lVert T \rVert$ (@prop:cst-norm-eigenvalue). Do đó nó có một dãy trực chuẩn các vectơ riêng với $T x = \sum_n \mu_n \langle e_n, x \rangle e_n$ và $\mu_n \to 0$ (@thm:cst-spectral). Trên một không gian khả li, có một hệ đầy đủ các vectơ riêng (@cor:cst-eigenbasis).
- Các trị riêng dương là giá trị lớn nhất của các giá trị nhỏ nhất của thương Rayleigh (@prop:cst-rayleigh-bound, @thm:cst-min-max). Các cận Rayleigh-Ritz đến từ một bài toán ma trận trên một không gian con (@alg:cst-rayleigh-ritz).
- Các hàm tác động lên các trị riêng (@eq:cst-function), và một toán tử dương có một căn bậc hai dương duy nhất (@prop:cst-square-root). Các giá trị kỳ dị $s_n(T)$ là căn bậc hai của các trị riêng của $T^* T$ (@def:cst-singular-values), và chúng cho khai triển Schmidt (@thm:cst-schmidt).
- Một toán tử Hilbert-Schmidt có $\sum_n \lVert T u_n \rVert^2 < \infty$ (@def:cst-hilbert-schmidt). Nó compact, với $\lVert T \rVert_{\mathrm{HS}}^2 = \sum_n s_n^2$ (@prop:cst-hs-compact). Trên $L^2[0, 1]$, đó là các toán tử tích phân có nhân bình phương khả tích (@thm:cst-hilbert-schmidt-kernel).
- Chuỗi hàm riêng của một hạch Mercer (@def:cst-positive-kernel) hội tụ đều, và tổng các trị riêng bằng tích phân của đường chéo (@thm:cst-mercer). Một toán tử với $\sum_n s_n < \infty$ thuộc lớp vết (@def:cst-trace-class).
- Phương trình $f - \lambda T f = g$ được giải theo các hàm riêng, với một điều kiện khi $1/\lambda$ là một trị riêng (@thm:cst-hilbert-schmidt-solution). Sợi dây có $N(t) = \lfloor \sqrt t/\pi \rfloor$ trị riêng nhỏ hơn $t$ (@prop:cst-weyl-string).
- Toán tử Green của một bài toán Sturm-Liouville chính quy là compact và tự liên hợp trên $L^2_w$, nên các hàm riêng là đầy đủ (@prop:cst-sturm-liouville), và công thức min-max của N4 đúng (@prop:cst-strm-minmax).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu_n$, $e_n$ | các trị riêng khác không của một toán tử tự liên hợp compact và các vectơ riêng trực chuẩn | @sec:cst-theorem |
| $R_T(x)$ | thương Rayleigh $\langle x, T x \rangle / \langle x, x \rangle$ | @sec:cst-min-max |
| $\mu_n^{+}$, $e_n^+$ | các trị riêng dương theo thứ tự giảm dần và các vectơ riêng của chúng | @sec:cst-min-max |
| $f(T)$ | một hàm của một toán tử tự liên hợp compact | @sec:cst-functions |
| $s_n(T)$ | các giá trị kỳ dị của một toán tử compact | @sec:cst-functions |
| $\tilde e_n$ | các vectơ $T e_n / s_n$ của khai triển Schmidt | @sec:cst-functions |
| $\lVert T \rVert_{\mathrm{HS}}$ | chuẩn Hilbert-Schmidt | @sec:cst-hilbert-schmidt |
| $\operatorname{tr} T$ | vết của một toán tử lớp vết dương | @sec:cst-mercer |
| $N(t)$ | số các trị riêng $\lambda \le t$ | @sec:cst-integral-equations |
| $T_G$ | toán tử Green của một bài toán Sturm-Liouville | @sec:cst-link-n4 |
| $L^2_w$ | $L^2[a, b]$ với trọng $w$ | @sec:cst-link-n4 |
| $D(y, z)$ | dạng năng lượng của một bài toán Sturm-Liouville | @sec:cst-link-n4 |
