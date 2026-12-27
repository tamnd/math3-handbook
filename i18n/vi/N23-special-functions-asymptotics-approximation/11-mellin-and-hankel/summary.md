---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/summary.md
source_hash: "6942f4d5"
translator: agent
reviewed_by: ""
---

- Biến đổi $f^*(s) = \int_0^\infty f(x) x^{s-1} \, dx$ chỉnh hình trong dải của nó. Độ lớn của $f$ tại 0 và tại $\infty$ cho hai mép của dải (@prop:melh-strip). Với $x = e^{-u}$, đó là một biến đổi Fourier. Một công thức cho $f^*$ chỉ xác định $f$ khi đi cùng với một dải (@pit:melh-strip).
- Nếu $f$ liên tục và $f^*$ khả tích trên đường thẳng $\operatorname{Re} s = c$, thì tích phân $\frac{1}{2\pi i} \int f^*(s) x^{-s} \, ds$ trên đường thẳng này là $f(x)$ (@thm:melh-inversion). Đối với các hàm bình phương khả tích, ta có công thức Parseval (@thm:melh-parseval).
- Một số hạng $c \, x^\lambda (\ln x)^k$ của $f$ tại 0 cho một cực điểm tại $-\lambda$ với phần chính $\frac{c (-1)^k k!}{(s + \lambda)^{k+1}}$ (@thm:melh-direct). Nếu $f^*$ giảm trên các đường thẳng đứng, thì các thặng dư của $f^*(s) x^{-s}$ ở bên trái của dải cho khai triển của $f$ tại 0 (@thm:melh-converse). Các cực điểm ở bên phải cho khai triển tại $\infty$, với một dấu trừ.
- Biến đổi của $\sum_k \lambda_k \, g(\mu_k x)$ là $g^*(s) \sum_k \lambda_k \mu_k^{-s}$ (@thm:melh-harmonic). Đối với $\sum d(n) e^{-nx}$, công thức này cho $\frac{\gamma - \ln x}{x} + \frac14 - \frac{x}{144}$ và các số hạng nhỏ hơn (@prop:melh-divisors). Các cực điểm trên một đường thẳng đứng cho các hàm tuần hoàn theo $\ln x$ (@ex:melh-binary).
- Nếu $\varphi$ chỉnh hình trong một nửa mặt phẳng, với một cận $C e^{Pu + A|v|}$ và $A < \pi$, thì $\sum \varphi(k) (-x)^k$ có biến đổi $\frac{\pi}{\sin \pi s} \, \varphi(-s)$ (@thm:melh-ramanujan). Không thể bỏ điều kiện $A < \pi$ (@pit:melh-ramanujan).
- Với $\nu > -1$ thực, biến đổi Hankel là unita trên $L^2((0, \infty), x \, dx)$, và là nghịch đảo của chính nó. Các hàm $x^\nu e^{-x^2/2} L_n^{(\nu)}(x^2)$ là các hàm riêng, ứng với các trị riêng $(-1)^n$ (@thm:melh-hankel-plancherel). Biến đổi Fourier của một hàm xuyên tâm trên $\mathbb{R}^d$ là một biến đổi Hankel cấp $\frac d2 - 1$ (@cor:melh-radial).
- Ta có $\int_0^\infty e^{-ax} J_0(bx) \, dx = \frac{1}{\sqrt{a^2 + b^2}}$ (@prop:melh-lipschitz). Tích phân của $\frac{\sin t}{t} J_0(rt)$ là $\frac\pi2$ với $r \le 1$ và là $\arcsin \frac1r$ với $r \ge 1$ (@prop:melh-disc). Sai khác một thừa số hằng, đó là điện thế của một đĩa tích điện trong chính mặt phẳng của đĩa (@ex:melh-charged-disc).
- Trên một lưới theo $\ln x$, quy tắc hình thang hội tụ theo hàm mũ đối với các hàm chỉnh hình trong một hình quạt (@ex:melh-grid). Ở đó biến đổi Hankel trở thành một tương quan. Hai đầu của lưới phải ở đủ xa (@pit:melh-cutoff).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f^*(s)$ | biến đổi Mellin của $f$ | @sec:melh-transform |
| $a$, $b$ | hai mép của một dải $a < \operatorname{Re} s < b$ | @sec:melh-transform |
| $c$ | phần thực của đường lấy tích phân | @sec:melh-inversion |
| $\lambda_k$, $\mu_k$ | các biên độ và các tần số của một tổng điều hòa | @sec:melh-sums |
| $g$, $G$ | hàm cơ sở và tổng điều hòa | @sec:melh-sums |
| $\Lambda(s)$ | chuỗi Dirichlet của một tổng điều hòa | @sec:melh-sums |
| $d(n)$, $D(x)$ | số ước của $n$, và tổng của $d(n) e^{-nx}$ | @sec:melh-opening |
| $B(x)$ | tổng của $1 - e^{-x/2^k}$ với $k \ge 0$ | @sec:melh-sums |
| $\varphi$, $\Phi$ | hàm trong định lý Ramanujan, và tổng của chuỗi lũy thừa tương ứng | @sec:melh-ramanujan |
| $P$, $A$, $\delta$ | các hằng số trong cận của $\varphi$ | @sec:melh-ramanujan |
| $\mathcal{H}_\nu$ | biến đổi Hankel cấp $\nu > -1$ | @sec:melh-hankel |
| $\phi_n$ | các hàm riêng của biến đổi Hankel | @sec:melh-hankel |
| $h$ | bước của một lưới theo $\ln x$ | @sec:melh-computing |
