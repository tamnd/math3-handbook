---
title: "Karamata và Weyl"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/07-trid-weyl.md
source_hash: "5b74c7d4"
translator: agent
reviewed_by: ""
---

Vết nhiệt là biến đổi Laplace của $dN$. Một định lý Tauber đi ngược từ biến đổi trở về $N$, nhờ dùng $dN \ge 0$.

::: theorem thm:trid-karamata (Định lý Tauber của Karamata)
Cho $N : [0, \infty) \to [0, \infty)$ là hàm không giảm với $N(0) = 0$, cho $\alpha > 0$ và $C \ge 0$, và giả sử $Z(t) = \int_0^\infty e^{-t\lambda} \, dN(\lambda)$ hữu hạn với $t > 0$ và $t^\alpha Z(t) \to C$ khi $t \to 0$. Khi đó $N(\lambda) / \lambda^\alpha \to C / \Gamma(\alpha + 1)$ khi $\lambda \to \infty$.
:::

::: proof
Với $t > 0$, cho $\nu_t$ là độ đo dương trên $[0, \infty)$ với $\int \varphi \, d\nu_t = t^\alpha \int \varphi(t\lambda) \, dN(\lambda)$, và đặt $d\nu = \frac{C}{\Gamma(\alpha)} x^{\alpha - 1} dx$. Với $s > 0$, $\int e^{-sx} \, d\nu_t = s^{-\alpha} (st)^\alpha Z(st) \to C s^{-\alpha} = \int e^{-sx} \, d\nu$. Theo tính tuyến tính, $\int P(e^{-x}) e^{-x} \, d\nu_t \to \int P(e^{-x}) e^{-x} \, d\nu$ với mọi đa thức $P$. Đặt $g(y) = 1/y$ khi $e^{-1} \le y \le 1$ và $g(y) = 0$ khi $0 \le y < e^{-1}$, nên $g(e^{-x}) e^{-x} = \mathbf{1}_{[0, 1]}(x)$ và $t^\alpha N(1/t)$ là $\nu_t([0, 1])$, sai khác bước nhảy của $N$ tại $1/t$; chứng minh cũng dùng được cho $[0, 1)$ theo cùng cách.

Cho $\varepsilon > 0$. Có các hàm liên tục $h_1 \le g \le h_2$ trên $[0, 1]$ chỉ khác $g$ ở gần $e^{-1}$, với các giá trị trong $[0, e]$, sao cho $\int (h_2 - h_1)(e^{-x}) e^{-x} \, d\nu = \frac{C}{\Gamma(\alpha)} \int_0^1 (h_2 - h_1)(y) (\log \tfrac1y)^{\alpha - 1} \, dy < \varepsilon$. Theo @thm:sw-weierstrass, có các đa thức $P_1, P_2$ với $h_1 - 2\varepsilon \le P_1 \le h_1$ và $h_2 \le P_2 \le h_2 + 2\varepsilon$ trên $[0, 1]$. Vì $\nu_t \ge 0$ nên $\nu_t([0, 1])$ nằm giữa $\int P_1(e^{-x}) e^{-x} \, d\nu_t$ và $\int P_2(e^{-x}) e^{-x} \, d\nu_t$. Cho $t \to 0$. Với $c = \int e^{-x} \, d\nu = C$, các giới hạn của hai đầu lệch không quá $\varepsilon + 2c\varepsilon$ so với $\nu([0, 1]) = \frac{C}{\alpha \Gamma(\alpha)} = \frac{C}{\Gamma(\alpha + 1)}$. Vì $\varepsilon$ tùy ý nên $t^\alpha N(1/t) \to C / \Gamma(\alpha + 1)$.
:::

Đây là **định lý Tauber của Karamata**, với chứng minh ngắn mà Karamata tìm ra năm 1931 [@karamata1931]. Định lý không cho tốc độ hội tụ, và nó cần $N$ không giảm (@exr:trid-karamata-monotone).

::: theorem thm:trid-weyl-law (Định luật Weyl)
Với mọi tập mở $U \subset \mathbb{R}^n$ có $|U| < \infty$,
$$ N(\lambda, -\Delta_U) \sim \frac{\omega_n |U|}{(2\pi)^n} \, \lambda^{n/2} \qquad (\lambda \to \infty) . $$ {#eq:trid-weyl}
:::

::: proof
Đặt $Z_U(t) = \operatorname{tr} e^{t\Delta_U}$. Theo @prop:trid-heat-upper, $(4\pi t)^{n/2} Z_U(t) \le |U|$. Cho $\varepsilon > 0$. Tập $U$ là hợp đếm được của các hình lập phương đóng của lưới với các phần trong rời nhau, và phần trong của hữu hạn hình trong số đó lập thành một tập mở $W \subset U$ với $|W| > |U| - \varepsilon$. Theo phần 2 của @cor:mmax-monotone, $\lambda_k(-\Delta_U) \le \lambda_k(-\Delta_W)$ với mọi $k$, nên $Z_U(t) \ge Z_W(t)$. Một hình lập phương cạnh $s$ có $|\{d < \rho\}| = s^n - (s - 2\rho)^n \le 2n s^{n - 1} \rho$, nên $W$ thỏa mãn giả thiết của @thm:trid-heat-trace, và $\liminf_{t \to 0} (4\pi t)^{n/2} Z_U(t) \ge |W| > |U| - \varepsilon$. Do đó $t^{n/2} Z_U(t) \to (4\pi)^{-n/2} |U|$. Áp dụng @thm:trid-karamata với $\alpha = n/2$ ta được $N(\lambda) \sim |U| \lambda^{n/2} / ((4\pi)^{n/2} \Gamma(n/2 + 1))$, và $\omega_n = \pi^{n/2} / \Gamma(n/2 + 1)$ biến kết quả này thành @eq:trid-weyl.
:::

Với hình tròn đơn vị, @eq:trid-weyl trở thành $N(\lambda) \sim \lambda/4$ (@fig:trid-karamata).

::: figure fig:trid-karamata {fig=n12-trid-karamata width=0.95}
Hình tròn đơn vị. (a) Hàm đếm $N(\lambda)$ với $\lambda/4$ (nét đứt) và $\lambda/4 - \sqrt\lambda/2$ (nét chấm). (b) Đại lượng $4\pi t \operatorname{tr} e^{t\Delta_U}$ theo $t$, với giới hạn $\pi$ (nét chấm) và hiệu chỉnh do biên $\pi - \pi\sqrt{\pi t}$ (nét đứt).
:::

::: example ex:trid-disks (Vô hạn hình tròn)
Cho $U$ là hợp của các hình tròn rời nhau $D_k$ có bán kính $1/k$ và tâm $(2k, 0)$, $k \ge 1$. Tập này không bị chặn, biên của nó có độ dài vô hạn, và $|U| = \sum_k \pi / k^2 = \pi^3/6$. Vậy @eq:trid-weyl cho $N(\lambda) \sim \pi^2 \lambda / 24$. Để kiểm tra trực tiếp điều này, nhận xét rằng $D_k$ có các trị riêng của $D_1$ nhân với $k^2$, nên $N_U(\lambda) = \sum_k N_{D_1}(\lambda / k^2)$. Theo @prop:trid-heat-upper với $t = 1/\mu$, $N_{D_1}(\mu) \le e^{t\mu} Z_{D_1}(t) \le e\mu/4$, nên các số hạng của $\sum_k N_{D_1}(\lambda/k^2)/\lambda$ không quá $e/(4k^2)$. Vì $N_{D_1}(\mu)/\mu \to 1/4$ nên định lý hội tụ bị trội cho $N_U(\lambda)/\lambda \to \sum_k 1/(4k^2) = \pi^2/24$.
:::

Với một miền bị chặn có biên trơn mà trong đó các quỹ đạo bi-a tuần hoàn lập thành một tập có độ đo không,
$$ N(\lambda) = \frac{\omega_n |U|}{(2\pi)^n} \lambda^{n/2} - \frac{\omega_{n-1} |\partial U|}{4 (2\pi)^{n-1}} \lambda^{(n-1)/2} + o(\lambda^{(n-1)/2}) , $$
đây là một định lý của Ivrii [@ivrii1980]. Với hình tròn, số hạng thứ hai là $-\sqrt\lambda/2$, như trong @fig:trid-karamata.

::: check chk:trid-weyl
1. Công thức @eq:trid-weyl nói gì về $\lambda_k$ khi $k \to \infty$?
2. Trong chứng minh của @thm:trid-karamata, điều kiện $\nu_t \ge 0$ được dùng ở đâu?
:::
