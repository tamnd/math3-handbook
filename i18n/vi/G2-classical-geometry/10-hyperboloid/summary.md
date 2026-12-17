---
title: Tóm tắt
source: content/G2-classical-geometry/10-hyperboloid/summary.md
source_hash: "7fd5b241"
translator: agent
reviewed_by: ""
---

- Dạng Lorentz $\langle x, y \rangle = x_1 y_1 + x_2 y_2 - x_3 y_3$ chia các vectơ thành kiểu thời gian, kiểu không gian và kiểu ánh sáng (@def:hyb-lorentz-form, @def:hyb-timelike). Với các vectơ kiểu thời gian, bất đẳng thức Cauchy-Schwarz đổi chiều (@thm:hyb-reverse-cauchy-schwarz).
- Mô hình hyperboloid là tầng trên $\langle x, x \rangle = -1$, với $\cosh d(x, y) = -\langle x, y \rangle$ (@def:hyb-hyperboloid). Các đường thẳng của nó được cắt ra bởi các mặt phẳng $n^{\perp}$ có pháp vectơ kiểu không gian (@prop:hyb-line-normal), và đường thẳng qua $x$ và $y$ có pháp vectơ $J(x \times y)$ (@prop:hyb-unique-line).
- Các phép đẳng cự là các ma trận của $\mathrm{O}^+(2,1)$ (@thm:hyb-isometries), và mỗi phép là tích của nhiều nhất ba phép phản xạ (@thm:hyb-three-reflections, @lem:hyb-swap).
- Một phép đẳng cự có định thức $1$ là eliptic, parabolic hoặc một phép tịnh tiến, tùy theo vết của nó nhỏ hơn, bằng hoặc lớn hơn $3$ (@thm:hyb-classification).
- Định lý côsin và định lý sin đúng với $\cosh$ và $\sinh$ (@thm:hyb-law-cosines, @thm:hyb-law-sines), các góc xác định các cạnh (@thm:hyb-dual-law-cosines), và tổng các góc nhỏ hơn $\pi$ (@thm:hyb-angle-sum).
- Hai đường thẳng cắt nhau, song song giới hạn hoặc siêu song song, tùy theo $|\langle m, n \rangle|$ nhỏ hơn, bằng hoặc lớn hơn $1$ (@prop:hyb-two-reflections). Góc song song thỏa mãn $\tan(\Pi(d)/2) = e^{-d}$ (@thm:hyb-angle-of-parallelism).
- $\mathbf{H}^2$ là một mặt phẳng Hilbert trong đó tiên đề Playfair không đúng, nên tiên đề song song là độc lập (@thm:hyb-independence). @alg:hyb-decompose và @alg:hyb-classify tính toán với các phép đẳng cự.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\langle x, y \rangle$ | dạng Lorentz | @sec:hyb-lorentz |
| $\mathbf{H}^2$ | mô hình hyperboloid của mặt phẳng hyperbolic | @sec:hyb-model |
| $L_n$ | đường thẳng có pháp vectơ đơn vị $n$ | @sec:hyb-model |
| $\mathrm{O}(2,1)$ | nhóm Lorentz | @sec:hyb-lorentz-group |
| $\mathrm{O}^+(2,1)$ | nhóm con của nhóm Lorentz giữ tầng trên | @sec:hyb-lorentz-group |
| $r_n$ | phép phản xạ qua $L_n$ | @sec:hyb-lorentz-group |
| $R_\theta$, $B_t$, $P_s$ | phép quay, phép tịnh tiến và ánh xạ parabolic mẫu | @sec:hyb-classification |
| $\Pi(d)$ | góc song song | @sec:hyb-parallels |
