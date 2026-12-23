---
title: Bất đẳng thức Harnack
source: content/N5-complex-analysis/08-harmonic/05-harm-harnack.md
source_hash: "0b1df593"
translator: agent
reviewed_by: ""
---

Một hàm điều hòa dương không thể thay đổi nhiều trên một đĩa. Các giá trị của nó bị ràng buộc với giá trị tại tâm, bởi các cận chỉ phụ thuộc vào khoảng cách tới tâm.

## Bất đẳng thức

::: theorem thm:harm-harnack (Bất đẳng thức Harnack)
Cho $u$ điều hòa trên $D(a, R)$ với $u \ge 0$. Khi đó với $|z - a| = r < R$,
$$ \frac{R - r}{R + r} \, u(a) \le u(z) \le \frac{R + r}{R - r} \, u(a) . $$ {#eq:harm-harnack}
:::

::: proof
Cho $r < \rho < R$. Hàm $w \mapsto u(a + \rho w)$ điều hòa trên một lân cận của $\bar{\mathbb{D}}$. Viết $z = a + re^{i\theta}$ và áp dụng @thm:harm-poisson-formula tại điểm $(r/\rho) e^{i\theta}$:
$$ u(z) = \frac{1}{2\pi} \int_0^{2\pi} P_{r/\rho}(\theta - t) \, u(a + \rho e^{it}) \, dt . $$
Theo phần 1 của @prop:harm-kernel-properties, $\frac{\rho - r}{\rho + r} \le P_{r/\rho} \le \frac{\rho + r}{\rho - r}$. Các giá trị của $u$ không âm, nên ta có thể đưa các cận này vào tích phân. Trung bình của $u$ trên đường tròn là $u(a)$ theo @thm:harm-mean-value. Vậy $\frac{\rho - r}{\rho + r} u(a) \le u(z) \le \frac{\rho + r}{\rho - r} u(a)$. Cho $\rho \to R$.
:::

::: lean thm:harm-harnack
:::

Đây là **bất đẳng thức Harnack**. Các cận là tốt nhất. Hàm $u(z) = P_r(\theta)$ với $z = re^{i\theta}$, tức là $\operatorname{Re} \frac{1 + z}{1 - z}$, dương và điều hòa trên $\mathbb{D}$ với $u(0) = 1$. Nó đạt cận trên trên nửa trục thực dương và đạt cận dưới trên nửa trục thực âm. @fig:harm-harnack cho thấy các cận.

::: figure fig:harm-harnack {fig=n5-harm-harnack width=0.6}
Các cận Harnack $\frac{1 - |x|}{1 + |x|}$ và $\frac{1 + |x|}{1 - |x|}$ với $-0.8 \le x \le 0.8$ trên trục thực, cho các hàm điều hòa dương trên $\mathbb{D}$ với $u(0) = 1$ (nét liền). Giữa chúng là $u = 1 + \frac{x}{2}$ (chấm) và $u = \operatorname{Re} \frac{1 + z}{1 - z}$ (nét đứt), hàm này đạt cận trên khi $x > 0$ và cận dưới khi $x < 0$.
:::

## Một định lý Liouville

::: corollary cor:harm-liouville (Định lý Liouville cho hàm điều hòa)
Một hàm điều hòa trên $\mathbb{C}$ bị chặn dưới là hằng. Một hàm điều hòa trên $\mathbb{C}$ bị chặn trên cũng vậy.
:::

::: proof
Cho $u \ge -c$. Khi đó $u + c \ge 0$ điều hòa trên mỗi đĩa $D(0, R)$. Với $z$ cố định, $|z| = r$, @eq:harm-harnack cho $\frac{R - r}{R + r}(u(0) + c) \le u(z) + c \le \frac{R + r}{R - r}(u(0) + c)$ với mọi $R > r$. Khi $R \to \infty$ cả hai cận đều tiến tới $u(0) + c$, nên $u(z) = u(0)$. Với một hàm bị chặn trên, áp dụng điều này cho $-u$.
:::

::: lean cor:harm-liouville
:::

Có một chứng minh thứ hai. Trên $\mathbb{C}$, $u = \operatorname{Re} f$ với một hàm nguyên $f$ (@thm:harm-conjugate-exists). Nếu $u \ge -c$ thì $|e^{-f}| = e^{-u} \le e^{c}$, nên $e^{-f}$ là một hàm nguyên bị chặn. Theo [[liouville-theorem|định lý Liouville]] nó là hằng, và khi đó $u$ là hằng.

## Nguyên lý Harnack

Bất đẳng thức Harnack kiểm soát các dãy tăng của hàm điều hòa.

::: theorem thm:harm-harnack-principle (Nguyên lý Harnack) {lean="none: Mathlib has no theorem on locally uniform limits of harmonic functions; the proof is long"}
Cho $U$ là một miền và $u_1 \le u_2 \le \cdots$ là các hàm điều hòa trên $U$. Khi đó hoặc $u_n \to \infty$ đều địa phương trên $U$, hoặc $u_n$ hội tụ đều địa phương trên $U$ tới một hàm điều hòa.
:::

::: proof
Với $m \ge n$ hàm $u_m - u_n$ điều hòa và không âm. Cho $\bar D(a, 2\rho) \subseteq U$. Với $|z - a| \le \rho$, @eq:harm-harnack với $R = 2\rho$ và $r \le \rho$ cho
$$ \tfrac{1}{3} \big( u_m(a) - u_n(a) \big) \le u_m(z) - u_n(z) \le 3 \big( u_m(a) - u_n(a) \big) . $$
Cho $A$ là tập các điểm $a \in U$ tại đó $\lim u_n(a)$ hữu hạn. Nếu $a \in A$, bất đẳng thức bên phải cho thấy $(u_n)$ là dãy Cauchy đều trên $\bar D(a, \rho)$, nên $A$ mở. Nếu $a \notin A$, bất đẳng thức bên trái với $n = 1$ cho thấy $u_m \to \infty$ đều trên $\bar D(a, \rho)$, nên $U \setminus A$ mở. Vì $U$ liên thông, $A = U$ hoặc $A$ rỗng.

Mỗi tập compact được phủ bởi hữu hạn đĩa $D(a, \rho)$ loại này, nên sự hội tụ, tới một giới hạn hữu hạn hoặc tới $\infty$, là đều địa phương. Trong trường hợp thứ nhất, gọi $u$ là giới hạn, và cho $\bar D(a, \rho) \subseteq U$. Theo @thm:harm-poisson-formula trên đĩa này, mỗi $u_n$ là tích phân Poisson của các giá trị của nó trên đường tròn. Các giá trị này hội tụ đều, nên $u$ là tích phân Poisson của chính các giá trị của nó trên đường tròn. Theo @eq:harm-herglotz, $u$ điều hòa trên $D(a, \rho)$.
:::

Đây là **nguyên lý Harnack**. Nó là tương tự cho hàm điều hòa của sự kiện trong N1 rằng một dãy số tăng bị chặn thì hội tụ. Chỉ cần cận tại một điểm. Chứng minh cũng cho thấy giới hạn đều địa phương của các hàm điều hòa là hàm điều hòa.

Phương pháp Perron cho bài toán Dirichlet trên một miền tổng quát (@exr:harm-perron) dựa trên nguyên lý Harnack. Nó lấy bao trên của một họ các hàm nằm dưới các giá trị biên, và nguyên lý này cho thấy bao đó điều hòa.

::: check chk:harm-harnack
1. Cho $u$ dương và điều hòa trên $\mathbb{D}$ với $u(0) = 2$. Hãy đưa ra các cận cho $u(1/2)$.
2. Chứng tỏ rằng $\log |z|$ trên $\mathbb{C} \setminus \{0\}$ không bị chặn trên và cũng không bị chặn dưới. Tại sao @cor:harm-liouville không áp dụng được?
3. Cho $u_n(z) = \operatorname{Re} \sum_{k = 0}^{n} z^k / 2^k$ trên $\mathbb{D}$. Dãy này có tăng không? Hãy tìm giới hạn.
:::
