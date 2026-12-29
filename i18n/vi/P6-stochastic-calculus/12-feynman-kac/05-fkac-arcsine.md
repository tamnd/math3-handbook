---
title: Luật arcsin, lần thứ hai
source: content/P6-stochastic-calculus/12-feynman-kac/05-fkac-arcsine.md
source_hash: "c7598d59"
translator: agent
reviewed_by: ""
---

Phương pháp của Kac tìm phân phối của thời gian $A_t$ trong @eq:fkac-time-above. Thế $V = \lambda \mathbf{1}_{(0, \infty)}$ cho trọng số $e^{-\lambda A_t}$, và một thừa số $e^{-\alpha t}$ khử biến thời gian. Vì $V$ không liên tục nên chứng minh làm trơn nghiệm.

::: proposition prop:fkac-kac-transform (Phép biến đổi của Kac)
Cho $B$ xuất phát từ $0$, và lấy $\alpha > 0$ và $\lambda \ge 0$. Khi đó
$$ \begin{aligned} &\int_0^\infty e^{-\alpha t} \, \mathbb{E} \, e^{-\lambda A_t} \, dt \\ &= \frac{1}{\sqrt{\alpha (\alpha + \lambda)}} . \end{aligned} $$ {#eq:fkac-kac-transform}
:::

::: proof
*Bước 1: phương trình trên hai nửa đường thẳng.* Đặt $W(x) = \alpha + \lambda \mathbf{1}\{x > 0\}$, $\beta = \sqrt{2(\alpha + \lambda)}$ và $\gamma = \sqrt{2 \alpha}$. Hàm bị chặn
$$ \begin{aligned} \phi(x) &= \frac{1}{\alpha + \lambda} + A e^{-\beta x} \quad (x \ge 0) , \\ \phi(x) &= \frac1\alpha + C e^{\gamma x} \quad (x < 0) \end{aligned} $$
là nghiệm của $\frac12 \phi'' - W \phi = -1$ trên mỗi nửa đường thẳng. Các hằng số làm cho $\phi$ và $\phi'$ liên tục tại $0$, tức là $\frac{1}{\alpha + \lambda} + A = \frac1\alpha + C$ và $-\beta A = \gamma C$, là
$$ \begin{gathered} A = \frac{\lambda \gamma}{\alpha (\alpha + \lambda)(\beta + \gamma)} , \\ C = -\frac{\beta}{\gamma} A . \end{gathered} $$
Khi đó $\phi \in C^1(\mathbb{R})$, và $\phi''$ bị chặn và liên tục ngoài $0$. Với $\alpha = \gamma^2/2$ và $\alpha + \lambda = \beta^2/2$, ta được
$$ \begin{aligned} \phi(0) &= \frac{2}{\beta^2} + \frac{2 (\beta - \gamma)}{\gamma \beta^2} \\ &= \frac{2}{\beta \gamma} = \frac{1}{\sqrt{\alpha (\alpha + \lambda)}} . \end{aligned} $$

*Bước 2: làm trơn.* Đặt $\rho_n(y) = n \rho(n y)$ với $\rho \in C^\infty_c$, $\rho \ge 0$, có giá trong $[-1, 1]$ và $\int \rho = 1$, và đặt $\phi_n = \phi * \rho_n$. Khi đó $\phi_n' = \phi' * \rho_n$, và $\phi_n'' = \phi'' * \rho_n$ với $\phi''$ lấy ngoài $0$, vì khi lấy tích phân từng phần ở hai phía của bước nhảy, các số hạng biên triệt tiêu nhau do $\phi'$ liên tục. Vậy $\phi_n$, $\phi_n'$, $\phi_n''$ bị chặn đều theo $n$, và $\phi_n \to \phi$ đều. Đặt
$$ \begin{aligned} e_n &= \tfrac12 \phi_n'' - W \phi_n + 1 \\ &= \tfrac12 (\phi'' * \rho_n - \phi'') - W (\phi_n - \phi) \quad \text{ngoài } 0 . \end{aligned} $$
Khi đó $e_n$ bị chặn đều theo $n$, và $e_n(x) \to 0$ với $x \ne 0$.

*Bước 3: công thức Itô.* Đặt $Z_t = e^{-\alpha t - \lambda A_t}$, khi đó $dZ_t = -W(B_t) Z_t \, dt$. Công thức Itô (@thm:itof-ito) và quy tắc tích (@thm:itof-product) cho
$$ \begin{aligned} d\big( Z_t \phi_n(B_t) \big) &= Z_t \big( -1 + e_n(B_t) \big) \, dt \\ &\quad + Z_t \phi_n'(B_t) \, dB_t . \end{aligned} $$
Tích phân theo $dB$ có trung bình $0$ (@cor:itoi-isometry), nên
$$ \begin{aligned} \mathbb{E} \, Z_t \phi_n(B_t) - \phi_n(0) &= -\int_0^t \mathbb{E} Z_s \, ds \\ &\quad + \mathbb{E} \int_0^t Z_s e_n(B_s) \, ds . \end{aligned} $$
Vì $\mathbb{P}(B_s = 0) = 0$ với $s > 0$, định lý Fubini cho $e_n(B_s) \to 0$ với hầu hết $(s, \omega)$, và số hạng cuối dần tới $0$ theo định lý hội tụ bị trội. Do đó $\mathbb{E} \, Z_t \phi(B_t) - \phi(0) = -\int_0^t \mathbb{E} Z_s \, ds$. Khi $t \to \infty$, bất đẳng thức $0 < Z_t \le e^{-\alpha t}$ cho $\phi(0) = \int_0^\infty \mathbb{E} Z_s \, ds$, tức là @eq:fkac-kac-transform.
:::

Bước 1 là biến đổi Laplace theo $t$ của phương trình Kac trong @sec:fkac-opening. Vì $\phi''$ có bước nhảy tại $0$, công thức Itô không áp dụng được cho chính $\phi$, và Bước 2 làm trơn nó.

::: theorem thm:fkac-arcsine (Luật arcsin)
Với $0 \le a \le 1$, ta có $\mathbb{P}(A_1 \le a) = \frac{2}{\pi} \arcsin \sqrt a$.
:::

::: proof
Theo tính co giãn (@thm:brown-invariance), $A_t = t \int_0^1 \mathbf{1}\{B_{tu} > 0\} \, du$ có cùng phân phối với $t A_1$. Nhờ định lý Fubini, @eq:fkac-kac-transform với $\alpha = 1$ trở thành
$$ \begin{aligned} &\mathbb{E} \int_0^\infty e^{-t (1 + \lambda A_1)} \, dt \\ &\qquad = \mathbb{E} \, \frac{1}{1 + \lambda A_1} \\ &\qquad = \frac{1}{\sqrt{1 + \lambda}} , \qquad \lambda \ge 0 . \end{aligned} $$
Gọi $\mu$ là phân phối của $A_1$ và $\nu$ là luật arcsin của @eq:fkac-arcsine. Với $a = \sin^2 \theta$, ta có $\nu(da) = \frac2\pi \, d\theta$ trên $(0, \pi/2)$, và với $v = \tan\theta$, ta được
$$ \begin{aligned} &\int \frac{\nu(da)}{1 + \lambda a} \\ &\qquad = \frac2\pi \int_0^{\pi/2} \frac{d\theta}{1 + \lambda \sin^2 \theta} \\ &\qquad = \frac2\pi \int_0^\infty \frac{dv}{1 + (1 + \lambda) v^2} \\ &\qquad = \frac{1}{\sqrt{1 + \lambda}} . \end{aligned} $$
Vậy $\int (1 + \lambda a)^{-1} \, d\mu = \int (1 + \lambda a)^{-1} \, d\nu$ với $\lambda \ge 0$. Với $0 \le \lambda < 1$, ta có $(1 + \lambda a)^{-1} = \sum_k (-\lambda)^k a^k$ đều trên $[0, 1]$, nên các chuỗi lũy thừa $\sum_k (-\lambda)^k m_k$ và $\sum_k (-\lambda)^k n_k$ theo các mômen của $\mu$ và $\nu$ trùng nhau trên $[0, 1)$, và $m_k = n_k$ với mọi $k$. Theo định lý Weierstrass (@thm:sw-weierstrass), $\int g \, d\mu = \int g \, d\nu$ với mọi hàm $g$ liên tục trên $[0, 1]$. Có các hàm liên tục $g_k$ giảm dần tới $\mathbf{1}_{[0, a]}$, nên theo định lý hội tụ bị trội (@thm:mct-dominated), ta có $\mu[0, a] = \nu[0, a] = \frac2\pi \arcsin \sqrt a$.
:::

P4 đã chứng minh cùng luật này bằng cách đếm quỹ đạo (@prop:dnsk-arcsine). Chứng minh ở đây tính một phép biến đổi bằng một phương trình, như Kac đã làm. @fig:fkac-kac so sánh @eq:fkac-kac-transform với một phép mô phỏng.

::: figure fig:fkac-kac {fig=p6-fkac-kac width=0.75}
Phép biến đổi của Kac $1/\sqrt{1 + \lambda}$ của @eq:fkac-kac-transform với $\alpha = 1$, khi $0 \le \lambda \le 10$ (đường cong), và các ước lượng của $\mathbb{E} \, e^{-\lambda T A_1}$ do `KacSimulated` tính với hạt giống $127$ tại $\lambda = 0.5$, $1$, $2$, $4$ và $8$ (các chấm), kèm các thanh dài hai sai số chuẩn về mỗi phía. Ở đây $T$ có phân phối mũ với trung bình $1$, độc lập với quỹ đạo, và $A_1$ là tỉ lệ trên lưới của $4000$ quỹ đạo có $2^{12}$ bước. Các chấm nằm cao hơn đường cong một chút, từ $1.7$ đến $2.4$ sai số chuẩn.
:::

Nếu $T$ có phân phối mũ với tốc độ $\alpha$ và độc lập với $B$ thì $A_T$ có cùng phân phối với $T A_1$, nên vế trái của @eq:fkac-kac-transform là $\frac1\alpha \mathbb{E} \, e^{-\lambda T A_1}$. Cùng một bộ quỹ đạo được dùng cho cả năm giá trị của $\lambda$, nên năm sai số tương quan mạnh với nhau, và ở đây chúng đều cùng dấu.

::: check chk:fkac-arcsine
1. Kiểm tra rằng $\phi(x) \to 1/(\alpha + \lambda)$ khi $x \to \infty$ và $\phi(x) \to 1/\alpha$ khi $x \to -\infty$. Giải thích hai giới hạn này bằng các quỹ đạo: một quỹ đạo xuất phát ở xa về bên phải sẽ ở đó trong một thời gian dài.
2. Khai triển @eq:fkac-kac-transform với $\alpha = 1$ đến bậc nhất theo $\lambda$, và một lần nữa suy ra $\mathbb{E} A_1 = \frac12$.
:::
