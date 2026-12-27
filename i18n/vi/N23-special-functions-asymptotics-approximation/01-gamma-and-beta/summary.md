---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/summary.md
source_hash: "74615a69"
translator: agent
reviewed_by: ""
---

- Quy tắc $f(x + 1) = x f(x)$ và $f(1) = 1$ chưa đủ để xác định $\Gamma$. Mọi nghiệm có dạng $p \, \Gamma$ với một hàm $p$ có chu kỳ 1 (@ex:gmfn-all-solutions).
- Hàm $\ln \Gamma$ lồi trên $(0, \infty)$ (@prop:gmfn-gamma-log-convex), và $\Gamma$ là nghiệm dương duy nhất của quy tắc có $f(1) = 1$ và có tính chất này (@thm:gmfn-bohr-mollerup). Chứng minh cho các cận $L_n(x) \le \Gamma(x) \le L_n(x) (1 + \frac1n)^x$ với $0 < x \le 1$ (@cor:gmfn-gauss-bounds).
- Một nghiệm chỉnh hình trên $\operatorname{Re} z > 0$ và bị chặn với $1 \le \operatorname{Re} z < 2$ là $F(1) \, \Gamma$ (@thm:gmfn-wielandt).
- Hàm $\psi = \Gamma'/\Gamma$ có chuỗi $\psi(z) = -\gamma - \frac1z + \sum_{n \ge 1} \big( \frac1n - \frac{1}{n + z} \big)$ và quy tắc $\psi(z + 1) = \psi(z) + \frac1z$ (@thm:gmfn-digamma-series). Ta cũng có $\psi(1 - z) - \psi(z) = \pi \cot \pi z$ (@prop:gmfn-digamma-reflection).
- Hàm $\operatorname{Log} \Gamma$ chỉnh hình trên mặt phẳng có vết cắt. Hàm này có chuỗi lũy thừa $-\gamma z + \sum_{k \ge 2} \frac{(-1)^k \zeta(k)}{k} z^k$ tại 1 (@prop:gmfn-taylor), và không phải là lôgarit chính của $\Gamma$ (@pit:gmfn-log-branch).
- Một tích phân $\int_0^\infty f(t, z) \, dt$ của các hàm chỉnh hình là chỉnh hình nếu mỗi tập compact các giá trị $z$ có một cận khả tích chung (@lem:gmfn-parameter).
- Công thức nhân là $\prod_{k=0}^{m-1} \Gamma(z + \frac km) = (2\pi)^{(m-1)/2} m^{1/2 - mz} \Gamma(mz)$ (@thm:gmfn-multiplication). Một tích hội tụ của các thừa số hữu tỉ là một thương của các giá trị của $\Gamma$ (@thm:gmfn-rational-product).
- Các số $\psi(\frac pq)$ là tổng hữu hạn của các côsin và lôgarit (@thm:gmfn-gauss-digamma), và chúng cho tổng của các chuỗi hội tụ có số hạng hữu tỉ và cực điểm đơn (@cor:gmfn-rational-series).
- Tích phân của $x_1^{a_1 - 1} \cdots x_d^{a_d - 1} (1 - x_1 - \dots - x_d)^{a_0 - 1}$ trên đơn hình là $\frac{\Gamma(a_0) \cdots \Gamma(a_d)}{\Gamma(a_0 + \dots + a_d)}$ (@thm:gmfn-dirichlet). Tích phân này cho thể tích của tập $\sum |x_i|^p \le 1$ với mỗi $p > 0$ (@cor:gmfn-p-balls).
- Ta có $\frac{1}{\Gamma(z)} = \frac{1}{2\pi i} \int_H e^t t^{-z} \, dt$ với mọi số phức $z$ (@thm:gmfn-hankel). Trên một đường thẳng đứng, công thức này cho tích phân beta Cauchy (@prop:gmfn-cauchy-beta).
- Hai hàm $\gamma(a, x)$ và $\Gamma(a, x)$ là hai phần của tích phân cho $\Gamma(a)$ (@def:gmfn-incomplete), và hàm thứ nhất có một chuỗi (@prop:gmfn-incomplete-series). Với $x > 0$, số $\operatorname{erfc}(x)$ nằm giữa hai cận đơn giản, và thương của hai cận tiến tới 1 (@prop:gmfn-erfc-bounds).
- Một phép dịch chuyển 16 bước cùng với 16 số hạng của chuỗi lũy thừa cho $\Gamma(2 + 3i)$ tới 14 chữ số (@alg:gmfn-shift), và quy tắc hình thang trên một parabol cho $1/\Gamma$ (@eq:gmfn-contour-rule).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L_n(x)$ | phân thức Gauss, $n^x n!$ chia cho $x(x + 1) \cdots (x + n)$ | @sec:gmfn-bohr-mollerup |
| $\psi(z)$ | hàm digamma, $\Gamma'(z)/\Gamma(z)$ | @sec:gmfn-digamma |
| $\operatorname{Log} \Gamma$ | lôgarit chỉnh hình của $\Gamma$ trên mặt phẳng có vết cắt, thực trên $(0, \infty)$ | @sec:gmfn-digamma |
| $H_n$ | số điều hòa $1 + \frac12 + \dots + \frac1n$ | @sec:gmfn-digamma |
| $T_k(c)$ | tổng của $j^{-k}$ trên các số nguyên $j \ge c$ | @sec:gmfn-computing |
| $S_d$ | đơn hình gồm mọi $x$ có $x_i > 0$ và $x_1 + \dots + x_d < 1$ | @sec:gmfn-dirichlet |
| $B_p^d$ | tập mọi $x \in \mathbb{R}^d$ có $\sum \lvert x_i \rvert^p \le 1$ | @sec:gmfn-dirichlet |
| $H_{r,\delta}$ | chu tuyến Hankel với đường tròn bán kính $r$ và hai tia tạo góc $\delta$ với trục âm | @sec:gmfn-hankel |
| $(a)_n$ | ký hiệu Pochhammer $a(a + 1) \cdots (a + n - 1)$ | @sec:gmfn-incomplete |
| $\gamma(a, x)$ | hàm gamma không đầy đủ dưới, tích phân trên $(0, x)$ | @sec:gmfn-incomplete |
| $\Gamma(a, x)$ | hàm gamma không đầy đủ trên, tích phân trên $(x, \infty)$ | @sec:gmfn-incomplete |
| $\operatorname{erf}$ | hàm sai số, $\frac{2}{\sqrt\pi}$ nhân với tích phân của $e^{-t^2}$ trên $(0, x)$ | @sec:gmfn-incomplete |
| $\operatorname{erfc}$ | hàm sai số bù $1 - \operatorname{erf}$ | @sec:gmfn-incomplete |
