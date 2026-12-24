---
title: "Nhiệt"
source: content/N9-partial-differential-equations/11-fourier-fundamental/02-pfs-heat.md
source_hash: "2971c3cb"
translator: agent
reviewed_by: ""
---

## Một chớp nhiệt

Giả sử vật thể $\mathbb{R}^n$ lạnh cho đến khi một đơn vị nhiệt xuất hiện tại điểm $0$ ở thời điểm $0$. Khi đó nhiệt độ là [[heat-kernel|nhân nhiệt]] $K_t(x) = (4\pi t)^{-n/2} e^{-|x|^2/(4t)}$ của @prop:pht-kernel. Trong không gian và thời gian, đây là một hàm duy nhất
$$ E(x, t) = K_t(x) \ \text{ với } t > 0 , \qquad E(x, t) = 0 \ \text{ với } t \le 0 . $$ {#eq:pfs-heat}
Vì $\int K_t \, dx = 1$ với mỗi $t > 0$, tích phân của $E$ trên $\mathbb{R}^n \times (-T, T)$ bằng $T$. Vậy $E$ khả tích địa phương và xác định một phân bố ôn hòa.

::: proposition prop:pfs-heat (Nghiệm cơ bản của toán tử nhiệt) {lean="none: Mathlib has no fundamental solution of the heat operator as a distribution"}
1. Hàm $E$ của @eq:pfs-heat thỏa mãn $(\partial_t - \Delta)E = \delta$ trên $\mathbb{R}^n \times \mathbb{R}$.
2. Với $f \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$, hàm
$$ (E * f)(x, t) = \int_{-\infty}^t \int_{\mathbb{R}^n} K_{t-s}(x - y) \, f(y, s) \, dy \, ds $$ {#eq:pfs-heat-source}
trơn và là nghiệm của $u_t = \Delta u + f$.
:::

Phần 2 suy ra từ phần 1 và @prop:lcvx-solve. Phần 1 nói rằng $\langle E, -\varphi_t - \Delta\varphi \rangle = \varphi(0, 0)$ với mỗi hàm thử $\varphi$. Sau phép biến đổi theo $x$, đây là một lần tích phân từng phần theo $t$ với mỗi $\xi$ (@exr:pfs-heat-proof). N7 có trường hợp $n = 1$ (@exr:lcvx-heat).

Nếu $f = 0$ khi $t < 0$ thì @eq:pfs-heat-source là công thức Duhamel @eq:pht-duhamel. Nguồn $f$ là một tổng các chớp tại các điểm $(y, s)$, và mỗi chớp có tác động $E(x - y, t - s)$. Một nhiệt độ ban đầu $g$ cũng là một nguồn, chỉ tác động tại thời điểm $0$. Với $g$ liên tục và bị chặn, đặt $u = K_t * g$ khi $t > 0$ và $u = 0$ khi $t \le 0$. Khi đó phép tích phân từng phần trên $t > \varepsilon$ với $\varepsilon \to 0$ cho thấy $u_t - \Delta u$ là phân bố $\varphi \mapsto \int g(x) \varphi(x, 0) \, dx$.

::: example ex:pfs-heat-transform (Nhân nhiệt từ phép biến đổi theo mọi biến)
Ta tìm $E$ từ phép chia, với các biến đối ngẫu $(\xi, \tau)$ của $(x, t)$. Ký hiệu của $\partial_t - \Delta$ là $2\pi i \tau + 4\pi^2|\xi|^2$, và không điểm thực duy nhất của nó là $(0, 0)$. Nghịch đảo khả tích gần điểm này. Khi $|\xi| \le 1$ và $|\tau| \le 1$, ta có $|2\pi i\tau + 4\pi^2|\xi|^2| \ge |\tau| + |\xi|^2$ sai khác một thừa số hằng. Tích phân của nghịch đảo theo $\tau$ không vượt quá một hằng số nhân với $1 + \log\frac{1}{|\xi|}$, và hàm này khả tích theo $\xi$. Ở những chỗ khác, nghịch đảo bị chặn. Vậy nó là biến đổi của một nghiệm cơ bản ôn hòa.

Đó là nghiệm nào? Với $\xi \ne 0$, nghịch đảo là $\int_0^\infty e^{-4\pi^2 t|\xi|^2} \, e^{-2\pi i t\tau} \, dt$. Đây là biến đổi theo $t$ của hàm bằng $e^{-4\pi^2 t|\xi|^2}$ khi $t > 0$ và bằng $0$ khi $t \le 0$. Theo @thm:ftr-gaussian, với số $\frac{1}{4\pi t}$ thay cho $\delta$ ở đó, hàm $K_t$ có biến đổi $e^{-4\pi^2 t|\xi|^2}$ theo $x$. Ta thử bằng một hàm Schwartz và dùng định lý Fubini, trước hết với $0 < t < T$ rồi cho $T \to \infty$. Vậy biến đổi ngược theo cả hai biến là $E$.
:::

## Có phải chỉ có một?

::: definition def:pfs-forward (Nghiệm cơ bản tiến) {lean="none: Mathlib has distributions but no differential operator P(D) with constant coefficients from a polynomial acting on them"}
Cho $L$ là một toán tử vi phân với hệ số hằng trên $\mathbb{R}^n \times \mathbb{R}$. Một **nghiệm cơ bản tiến** của $L$ là một phân bố $E$ với $LE = \delta$ và với giá nằm trong nửa không gian $\{ (x, t) : t \ge 0 \}$.
:::

Với toán tử nhiệt, điều này không xác định $E$. Hàm của Tychonoff (@thm:pht-tychonoff) là nghiệm của $u_t = u_{xx}$, trơn trên $\mathbb{R}^2$, bằng $0$ khi $t \le 0$ và không đồng nhất bằng $0$ khi $t > 0$. Vậy $E + u$ là một nghiệm cơ bản tiến khác khi $n = 1$, và $E + u(x_1, t)$ là một nghiệm như vậy khi $n > 1$. Nghiệm này không ôn hòa: $E$ là nghiệm cơ bản tiến ôn hòa duy nhất (@exr:pfs-difference). Phương trình sóng thì tốt hơn.

::: check chk:pfs-heat
1. Hàm $E$ nào ứng với toán tử $\partial_t - \kappa\Delta$ với $\kappa > 0$?
2. Hãy cho nghiệm cơ bản của $-\partial_t - \Delta$ có giá nằm trong $t \le 0$.
3. Hàm $E$ của @eq:pfs-heat không liên tục ở đâu?
:::
