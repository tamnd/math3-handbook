---
title: "Tóm tắt"
source: content/N8-fourier-analysis/01-fourier-series/summary.md
source_hash: "f3579d62"
translator: agent
reviewed_by: ""
---

- Một hàm có chu kỳ $2\pi$ là một hàm trên đường tròn $\mathbb{T}$, và độ đo $d\theta / 2\pi$ có khối lượng $1$. Phép tịnh tiến liên tục trong $L^p(\mathbb{T})$ với $1 \le p < \infty$ (@lem:fser-translation).
- Các hệ số $\hat f(n) = \frac{1}{2\pi} \int f(\theta) e^{-i n \theta} \, d\theta$ được định nghĩa cho $f \in L^1(\mathbb{T})$, và $|\hat f(n)| \le \lVert f \rVert_1$ (@def:fser-fourier-coefficient). Nhân Poisson có các hệ số $r^{|n|}$ (@prop:fser-poisson-coefficients). Tính từ các mẫu, các hệ số là một biến đổi Fourier rời rạc (@alg:fser-coefficients).
- Phép tịnh tiến nhân $\hat f(n)$ với $e^{-i n a}$, và phép điều biến bởi $e_k$ dời nó thành $\hat f(n - k)$ (@prop:fser-symmetries).
- Lấy đạo hàm nhân các hệ số với $i n$ (@prop:fser-derivative). Một hàm lớp $C^k$ có $|n|^k \hat f(n) \to 0$ (@prop:fser-decay). Một bước nhảy cho tốc độ giảm cấp $1/n$ và một góc cho cấp $1/n^2$ (@ex:fser-jumps), và biến phân bị chặn $V$ cho $|\hat f(n)| \le V/(\pi |n|)$ (@prop:fser-bounded-variation).
- Theo bổ đề Riemann-Lebesgue, $\hat f(n) \to 0$ với mọi $f \in L^1(\mathbb{T})$ (@thm:fser-riemann-lebesgue), nhưng tốc độ giảm có thể chậm tùy ý (@ex:fser-slow-decay).
- Tích chập trên đường tròn thỏa mãn $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$ và $\widehat{f * g}(n) = \hat f(n) \hat g(n)$, và $f * g$ liên tục khi $g$ bị chặn (@thm:fser-convolution). Tổng riêng là $S_N f = D_N * f$ (@eq:fser-partial-sum-kernel).
- Hai hàm thuộc $L^1(\mathbb{T})$ có cùng các hệ số thì bằng nhau hầu khắp nơi (@thm:fser-uniqueness). Nếu các hệ số khả tổng thì $S_N f$ hội tụ đều về $f$ (@thm:fser-absolute-convergence), và với $f \in C^1(\mathbb{T})$ có $f'$ thuộc lớp $C^1$ từng khúc, sai số không vượt quá $2 \lVert f'' \rVert_1 / N$ (@cor:fser-c2-convergence).
- Sóng tam giác cho $\sum_{k \text{ odd}} 1/k^2 = \pi^2/8$ và $\sum 1/n^2 = \pi^2/6$ (@cor:fser-odd-squares), và $\sum_{k \ge 1} \cos(k x)/k^2 = \pi^2/6 - \pi x/2 + x^2/4$ trên $[0, 2\pi]$ (@prop:fser-cosine-series).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e_n$ | sóng $e^{i n \theta}$ trên đường tròn, với $n$ nguyên | @sec:fser-examples |
| $\mathbb{T}$ | đường tròn $\mathbb{R}/2\pi\mathbb{Z}$, với độ đo $d \theta/2 \pi$ có khối lượng 1 | @sec:fser-circle |
| $\hat f(n)$ | hệ số Fourier thứ $n$ của $f$, bằng $\frac{1}{2\pi}$ nhân tích phân của $f(\theta) e^{-i n \theta}$ trên $[-\pi, \pi]$ | @sec:fser-coefficients |
| $S_N f$ | tổng riêng cấp $N$ của chuỗi Fourier của $f$, tổng của $\hat f(n) e_n$ trên $\lvert n \rvert \le N$ | @sec:fser-coefficients |
| $P_r$ | nhân Poisson, với các hệ số $r^{\lvert n \rvert}$ cho $0 \le r < 1$ | @sec:fser-coefficients |
| $f * g$ | tích chập trên đường tròn, bằng $(1/2 \pi)$ nhân tích phân của $f(\theta - \varphi) g(\varphi) \, d\varphi$ | @sec:fser-convolution |
