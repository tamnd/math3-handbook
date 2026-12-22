---
title: Bài tập
source: content/N5-complex-analysis/05-laurent/exercises.md
source_hash: "8cf01696"
translator: agent
reviewed_by: ""
---

::: exercise exr:laur-annuli {level=1}
1. Tìm chuỗi Laurent của $\frac{1}{(z - 1)(z - 2)}$ trên $|z| < 1$, trên $1 < |z| < 2$ và trên $|z| > 2$.
2. Tìm chuỗi Laurent của $\frac{1}{z^2 (1 - z)}$ trên $0 < |z| < 1$.
:::

::: exercise exr:laur-types {level=1}
Phân loại điểm bất thường, và cho giá trị của hàm mở rộng khi nó bỏ được.

1. $\frac{z^2 - 1}{z - 1}$ tại $1$, và $\frac{\sin z}{z^2}$ tại $0$.
2. $z^2 \sin \frac1z$ và $\cos \frac1z$ tại $0$.
3. $\frac{1}{e^z - 1} - \frac{1}{z}$ tại $0$.
:::

::: exercise exr:laur-pole-orders {level=1}
Tìm cấp của mỗi cực điểm.

1. $\frac{1}{(z^2 + 1)^2}$ tại $i$, và $\frac{z}{\sin^2 z}$ tại $0$.
2. $\frac{1}{z (e^z - 1)}$ tại $0$, và $\frac{z - \pi}{\sin^2 z}$ tại $\pi$.
:::

::: exercise exr:laur-principal-parts {level=1}
Tìm phần chính của $\frac{e^z}{(z - 1)^2}$ tại $1$, của $\frac{1}{z \sin z}$ tại $0$, và của $\cot z$ tại $k\pi$ với một số nguyên $k$.
:::

::: exercise exr:laur-integrals {level=1}
Dùng chuỗi Laurent và @eq:laur-coefficients với $n = -1$ để tính các tích phân.

1. $\oint_{C(0, 1)} z^k e^{1/z} \, dz$ với mỗi số nguyên $k$.
2. $\oint_{C(0, 2)} \frac{dz}{z (z - 1)}$ và $\oint_{C(0, 1)} \cot z \, dz$.
:::

::: exercise exr:laur-bessel {level=2}
1. Chứng tỏ rằng $e^{z + 1/z} = \sum_{n \in \mathbb{Z}} c_n z^n$ trên $z \ne 0$, với $c_{-n} = c_n = \sum_{k \ge 0} \frac{1}{k! \, (n + k)!}$ với $n \ge 0$.
2. Chứng tỏ rằng $c_n = \frac{1}{\pi} \int_0^{\pi} e^{2 \cos t} \cos nt \, dt$.
3. Tính $c_0$ và $c_1$ với sáu chữ số thập phân.
:::

::: exercise exr:laur-bernoulli-numbers {level=2}
1. Tính $B_6$ và $B_8$ từ phần 2 của @prop:laur-bernoulli.
2. Chứng tỏ rằng $\tan z = \cot z - 2 \cot 2z$, và suy ra $\tan z = z + \frac{z^3}{3} + \frac{2 z^5}{15} + \cdots$ với $|z| < \pi/2$.
3. Bán kính hội tụ của chuỗi của $\tan z$ quanh $0$ là bao nhiêu?
:::

::: exercise exr:laur-tan-cot {level=2}
1. Chứng tỏ rằng các điểm bất thường của $\cot z$ là các cực điểm đơn tại các điểm $k\pi$, với $c_{-1} = 1$.
2. Chứng tỏ rằng các điểm bất thường của $\tan z$ là các cực điểm đơn tại các điểm $\frac{\pi}{2} + k\pi$, với $c_{-1} = -1$.
3. Chứng tỏ rằng $\pi \cot \pi z$ có một cực điểm đơn với $c_{-1} = 1$ tại mỗi số nguyên, và $\pi/\sin \pi z$ có $c_{-1} = (-1)^n$ tại $n$.
:::

::: exercise exr:laur-infinity-types {level=2}
1. Phân loại điểm bất thường tại $\infty$ của $\sin z$, của $\frac{z}{z^2 + 1}$ và của $P(1/z)$ với một đa thức $P$.
2. Cho $f$ chỉnh hình trên $\mathbb{C} \setminus \{0\}$, với các điểm bất thường bỏ được tại $0$ và tại $\infty$. Chứng tỏ rằng $f$ là hằng.
3. Cho $f$ chỉnh hình trên $\mathbb{C} \setminus \{0\}$, với các cực điểm tại $0$ và tại $\infty$. Chứng tỏ rằng $f(z) = \sum_{n = -m}^{M} c_n z^n$ với một $m$ và một $M$ nào đó.
:::

::: exercise exr:laur-laurent-proof {level=3}
Bài tập này chứng minh @thm:laur-laurent bằng cách tách $f$ thành hai phần. Cho $f$ chỉnh hình trên $A(a; r, R)$.

1. Với $|z - a| < \rho < R$ đặt $f_1(z) = \frac{1}{2\pi i} \oint_{C(a, \rho)} \frac{f(\zeta)}{\zeta - z} \, d\zeta$. Chứng tỏ rằng giá trị này không phụ thuộc vào $\rho$, và $f_1$ chỉnh hình trên $D(a, R)$.
2. Với $r < \rho < |z - a|$ đặt $f_2(z) = -\frac{1}{2\pi i} \oint_{C(a, \rho)} \frac{f(\zeta)}{\zeta - z} \, d\zeta$. Chứng tỏ rằng $f_2$ chỉnh hình trên $|z - a| > r$ và dần tới $0$ khi $z \to \infty$.
3. Chứng tỏ rằng $f = f_1 + f_2$ trên hình vành khăn, và chỉ có một cặp hàm như vậy.
4. Khai triển $f_1$ theo các lũy thừa của $z - a$ và $f_2$ theo các lũy thừa của $1/(z - a)$.
:::

::: exercise exr:laur-riemann-proof {level=3}
Cho $a$ là một điểm bất thường cô lập của $f$ với $(z - a) f(z) \to 0$ khi $z \to a$.

1. Đặt $h(z) = (z - a)^2 f(z)$ với $z \ne a$ và $h(a) = 0$. Chứng tỏ rằng $h$ khả vi phức tại $a$ với $h'(a) = 0$.
2. Suy ra @thm:laur-riemann-removable từ chuỗi Taylor của $h$, không dùng chuỗi Laurent.
3. Chỉ ra bằng một ví dụ rằng giả thiết không thể làm yếu thành “$(z - a) f(z)$ bị chặn gần $a$”.
:::

::: exercise exr:laur-cw-proof {level=3}
Cho $f$ có một điểm bất thường cốt yếu tại $a$.

1. Chứng tỏ rằng với mỗi $w \in \mathbb{C}$ có các điểm $z_n \to a$ với $f(z_n) \to w$.
2. Cho $f$ là hàm nguyên và không phải đa thức. Chứng tỏ rằng với mỗi $w \in \mathbb{C}$ có các điểm $z_n$ với $|z_n| \to \infty$ và $f(z_n) \to w$.
3. Chứng tỏ rằng $f^2$ có một điểm bất thường cốt yếu tại $a$. Dùng mô tả ba loại theo hành vi của $|f|$.
:::

::: exercise exr:laur-rational-proof {level=3}
1. Cho một chứng minh thứ hai của @thm:laur-rational. Cho $a_j$ là các cực điểm của $f$ trong $\mathbb{C}$ với các cấp $m_j$, và đặt $Q(z) = \prod_j (z - a_j)^{m_j}$. Chứng tỏ rằng $Qf$ là một đa thức, nhờ @thm:laur-entire-polynomial.
2. Ta nói $f$ có một không điểm cấp $m$ tại $\infty$ khi $f(1/w)$ có một không điểm cấp $m$ tại $0$. Cho $f$ hữu tỉ và khác hằng. Chứng tỏ rằng $f$ có số không điểm bằng số cực điểm trên $\hat{\mathbb{C}}$, tính cả cấp.
3. Suy ra $f$ nhận mỗi giá trị $w \in \hat{\mathbb{C}}$ cùng một số lần, tính cả cấp.
:::

::: exercise exr:laur-little-picard {level=4 source=picard1879}
Chương 11 chứng minh sự kiện sau: một hàm nguyên có cấp hữu hạn không có không điểm là $e^{p(z)}$ với một đa thức $p$. Dùng nó để chứng minh định lý Picard nhỏ cho các hàm nguyên $f$ có cấp hữu hạn. Nếu $f$ bỏ qua hai giá trị phân biệt $a$ và $b$, thì $f$ là hằng.
:::

::: exercise exr:laur-largest-annulus {level=4 source=laurent1843}
Cho $f$ chỉnh hình trên $A(a; r, R)$ với các hệ số Laurent $c_n$. Cho $A(a; r^*, R^*)$ là hình vành khăn lớn nhất quanh $a$ mà $f$ mở rộng chỉnh hình lên được.

1. Chứng tỏ rằng $1/R^* = \limsup_{n \to \infty} |c_n|^{1/n}$ và $r^* = \limsup_{n \to \infty} |c_{-n}|^{1/n}$.
2. Suy ra với mỗi $\rho_1$ và $\rho_2$ với $r^* < \rho_1 < \rho_2 < R^*$ có $C$ với $|c_n| \le C \rho_2^{-n}$ và $|c_{-n}| \le C \rho_1^{n}$ với $n \ge 0$.
3. Tìm $r^*$ và $R^*$ cho $1/\sin z$ trên $0 < |z| < \pi$.
:::

::: exercise exr:laur-compute {level=2 compute=true}
1. Với `examples/N5/laurent` hoặc chương trình của riêng bạn, tính $c_{-3}, \dots, c_3$ cho $e^{z + 1/z}$ trên đường tròn $|z| = 1$ với $N = 32$. So sánh với @exr:laur-bessel.
2. Với $f(z) = 1/(z(z - 1))$ trên đường tròn $|z| = 0.9$, tính $\tilde c_0$ với $N = 8$, $16$ và $32$. Giải thích các sai số bằng @eq:laur-aliasing.
:::

::: exercise exr:laur-lean {level=2 lean=true}
Trong Mathlib, `Complex.differentiableOn_update_limUnder_of_bddAbove` là định lý Riemann. Nếu $f$ khả vi phức trên $s \setminus \{c\}$, $s$ là một lân cận của $c$ và $\|f\|$ bị chặn ở đó, thì $f$, khi được gán giới hạn của nó làm giá trị tại $c$, khả vi phức trên $s$. Dùng nó, cùng với cận `Complex.sin_bound`, để chứng tỏ rằng $\sin z / z$ với giá trị này tại $0$ khả vi phức trên đĩa đơn vị.
:::

::: lean exr:laur-lean
:::
