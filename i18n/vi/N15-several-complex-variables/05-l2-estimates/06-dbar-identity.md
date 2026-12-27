---
title: "Đồng nhất thức cơ bản"
source: content/N15-several-complex-variables/05-l2-estimates/06-dbar-identity.md
source_hash: "18a7705f"
translator: agent
reviewed_by: ""
---

Trong trường hợp một biến, mọi kết quả đều bắt nguồn từ @lem:dbar-identity-one. Đối với các dạng kiểu $(0, 1)$ của $n$ biến, đồng nhất thức có thêm một số hạng, là chuẩn của $\bar\partial f$.

Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $\varphi \in C^\infty(\Omega)$ là một hàm thực. Ta viết $\varphi_{j \bar k} = \partial_j \bar\partial_k \varphi$ và, với một hàm $v$,
$$ \delta_j v = e^{\varphi} \, \partial_j (e^{-\varphi} v) = \partial_j v - (\partial_j \varphi) \, v . $$ {#eq:dbar-delta}
Tích phân của $\bar\partial_j (\bar v w e^{-\varphi})$ hoặc của $\partial_j (\bar v w e^{-\varphi})$ bằng 0 nếu $v, w \in C^1(\Omega)$ và một trong hai hàm này có giá compact. Theo quy tắc đạo hàm của tích,
$$ (v, \bar\partial_j w)_\varphi = - (\delta_j v, w)_\varphi , \qquad (v, \delta_j w)_\varphi = - (\bar\partial_j v, w)_\varphi , $$ {#eq:dbar-parts}
và đối với các hàm thuộc lớp $C^2$, vì $\delta_j = \partial_j - \partial_j \varphi$, ta có
$$ \delta_j \bar\partial_k - \bar\partial_k \delta_j = \varphi_{j \bar k} . $$ {#eq:dbar-commutator-n}

## Đồng nhất thức

::: proposition prop:dbar-identity (Đồng nhất thức cơ bản) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, $\varphi \in C^\infty(\Omega)$ là một hàm thực, và cho $f = \sum f_j \, d\bar z_j$ có các hệ số thuộc $C^2(\Omega)$ và có giá compact. Với $\delta_j$ của @eq:dbar-delta, ta có
$$ \int_\Omega \Big\lvert \sum_{j=1}^n \delta_j f_j \Big\rvert^2 e^{-\varphi} \, d\lambda + \int_\Omega \lvert \bar\partial f \rvert^2 e^{-\varphi} \, d\lambda = \sum_{j,k=1}^n \int_\Omega \lvert \bar\partial_k f_j \rvert^2 e^{-\varphi} \, d\lambda + \int_\Omega \sum_{j,k=1}^n \varphi_{j \bar k} \, f_j \bar f_k \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-identity}
:::

Đây là **đồng nhất thức cơ bản cho phức $\bar\partial$**. Ở đây $\lvert \bar\partial f \rvert^2$ là tổng theo $j < k$, như trong @eq:dbar-pointwise. Hàm dưới dấu tích phân cuối cùng là dạng Levi $L_\varphi(z; f(z))$ nhân với trọng. @fig:dbar-identity cho thấy bốn số hạng.

::: figure fig:dbar-identity {fig=n15-dbar-identity width=0.9}
Bốn số hạng của đồng nhất thức cơ bản dưới dạng hai thanh có cùng độ dài. Nếu $\bar\partial f = 0$ thì phần thứ nhất của thanh trên không nhỏ hơn phần ứng với dạng Levi.
:::

::: proof
*Số hạng thứ nhất.* Theo @eq:dbar-parts, trước hết dùng công thức bên trái, sau đó dùng @eq:dbar-commutator-n và công thức bên phải, ta có
$$ (\delta_k f_k, \delta_j f_j)_\varphi = - (f_k, \bar\partial_k \delta_j f_j)_\varphi = - (f_k, \delta_j \bar\partial_k f_j)_\varphi + (f_k, \varphi_{j \bar k} \, f_j)_\varphi = (\bar\partial_j f_k, \bar\partial_k f_j)_\varphi + (f_k, \varphi_{j \bar k} \, f_j)_\varphi . $$
Ta lấy tổng theo $j$ và $k$:
$$ \Big\lVert \sum_{j=1}^n \delta_j f_j \Big\rVert_\varphi^2 = \sum_{j,k=1}^n (\bar\partial_j f_k, \bar\partial_k f_j)_\varphi + \int_\Omega \sum_{j,k=1}^n \varphi_{j \bar k} \, f_j \bar f_k \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-first-term}

*Số hạng thứ hai.* Bình phương $\lvert \bar\partial_j f_k - \bar\partial_k f_j \rvert^2$ không thay đổi nếu ta đổi chỗ $j$ và $k$, và bằng 0 khi $j = k$. Vậy tổng theo $j < k$ bằng một nửa tổng theo tất cả các cặp:
$$ \lvert \bar\partial f \rvert^2 = \frac12 \sum_{j,k=1}^n \lvert \bar\partial_j f_k - \bar\partial_k f_j \rvert^2 = \sum_{j,k=1}^n \lvert \bar\partial_k f_j \rvert^2 - \sum_{j,k=1}^n \overline{\bar\partial_j f_k} \; \bar\partial_k f_j . $$ {#eq:dbar-half-sum}
Trong bước cuối, hai bình phương $\lvert \bar\partial_j f_k \rvert^2$ và $\lvert \bar\partial_k f_j \rvert^2$ cho cùng một tổng. Hai số hạng hỗn hợp cũng cho cùng một tổng, nhờ đổi chỗ $j$ và $k$. Ta lấy tích phân của @eq:dbar-half-sum với trọng rồi cộng vào @eq:dbar-first-term. Các tổng hỗn hợp triệt tiêu nhau.
:::

::: example ex:dbar-identity-two (Hai vế đối với một dạng trên $\mathbb{C}^2$)
Cho $n = 2$, $\varphi = \lvert z \rvert^2$ và $f = a \bar z_2 \, d\bar z_1 + b \bar z_1 \, d\bar z_2$ với $a, b \in \mathbb{C}$. Dạng này không có giá compact, nhưng nhờ có trọng nên không xuất hiện số hạng biên nào ở vô cùng. Ta dùng $\int \lvert z_j \rvert^2 e^{-\lvert z \rvert^2} d\lambda = \int \lvert z_1 z_2 \rvert^2 e^{-\lvert z \rvert^2} d\lambda = \pi^2$.

Ta có $\delta_1(\bar z_2) = - \bar z_1 \bar z_2$ và $\delta_2(\bar z_1) = - \bar z_1 \bar z_2$. Vậy số hạng thứ nhất bằng $\lvert a + b \rvert^2 \pi^2$. Tiếp theo, $\bar\partial f = (b - a) \, d\bar z_1 \wedge d\bar z_2$, và số hạng thứ hai bằng $\lvert a - b \rvert^2 \pi^2$. Ở vế phải, các đạo hàm $\bar\partial_2 f_1 = a$ và $\bar\partial_1 f_2 = b$ cho ta $(\lvert a \rvert^2 + \lvert b \rvert^2) \pi^2$. Dạng Levi là $\lvert f \rvert^2$, và lại cho ta chính số đó. Vậy đồng nhất thức là đẳng thức hình bình hành
$$ \lvert a + b \rvert^2 + \lvert a - b \rvert^2 = 2 \lvert a \rvert^2 + 2 \lvert b \rvert^2 . $$
Với $a = 2$ và $b = i$, cả bốn số hạng đều bằng $5 \pi^2$. Với $a = b$, dạng này đóng, và số hạng thứ nhất gấp đôi số hạng cuối cùng.
:::

## Đánh giá với ba trọng

Ta cần đánh giá cho các chuẩn của $T^* f$ và $S f$ với các trọng của @eq:dbar-three-weights. Khi đó hàm $\psi$ tham gia qua các đạo hàm cấp một. Đặt $\lvert \partial \psi \rvert^2 = \sum_j \lvert \partial_j \psi \rvert^2$.

::: corollary cor:dbar-estimate (Đánh giá cơ bản) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $\varphi \in C^\infty(\Omega)$ là một hàm thực. Cho $\eta_\nu$ và $\psi$ như trong @lem:dbar-cutoffs, cho $T$ và $S$ là các toán tử ứng với $q = 1$ và các trọng $\varphi_1 = \varphi - 2\psi$, $\varphi_2 = \varphi - \psi$, $\varphi_3 = \varphi$, và cho $\varepsilon > 0$.

1. Với mỗi dạng $f$ kiểu $(0, 1)$ có hệ số trong $C^\infty_c(\Omega)$, ta có
$$ \int_\Omega \sum_{j,k=1}^n \varphi_{j \bar k} \, f_j \bar f_k \, e^{-\varphi} \, d\lambda \le (1 + \varepsilon) \, \lVert T^* f \rVert_{\varphi_1}^2 + \lVert S f \rVert_{\varphi_3}^2 + \Big( 1 + \frac1\varepsilon \Big) \int_\Omega \lvert f \rvert^2 \lvert \partial \psi \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-estimate}
2. Đặt $A(z; w) = \sum_{j,k} \varphi_{j \bar k}(z) \, w_j \bar w_k - (1 + \frac1\varepsilon) \, \lvert \partial \psi(z) \rvert^2 \, \lvert w \rvert^2$, và giả sử $A(z; w) \ge 0$ với mọi $z \in \Omega$ và $w \in \mathbb{C}^n$. Khi đó với mỗi $f \in \operatorname{dom} T^* \cap \operatorname{dom} S$ ta có
$$ \int_\Omega A(z; f(z)) \, e^{-\varphi} \, d\lambda \le (1 + \varepsilon) \, \lVert T^* f \rVert_{\varphi_1}^2 + \lVert S f \rVert_{\varphi_3}^2 . $$ {#eq:dbar-estimate-all}
:::

::: proof
Phần 1. Theo @eq:dbar-adjoint-formula với $e^{-\varphi_2} = e^{\psi} e^{-\varphi}$ và $e^{\varphi_1} = e^{-2\psi} e^{\varphi}$, ta có
$$ T^* f = - e^{\varphi - 2 \psi} \sum_{j=1}^n \partial_j \big( e^{\psi} e^{-\varphi} f_j \big) = - e^{-\psi} \sum_{j=1}^n \big( \delta_j f_j + (\partial_j \psi) \, f_j \big) . $$ {#eq:dbar-adjoint-psi}
Vậy $\sum \delta_j f_j = - e^{\psi} \, T^* f - \sum (\partial_j \psi) \, f_j$. Theo $\lvert x + y \rvert^2 \le (1 + \varepsilon) \lvert x \rvert^2 + (1 + \frac1\varepsilon) \lvert y \rvert^2$ và bất đẳng thức Cauchy-Schwarz,
$$ \Big\lvert \sum_{j=1}^n \delta_j f_j \Big\rvert^2 e^{-\varphi} \le (1 + \varepsilon) \, \lvert T^* f \rvert^2 e^{2 \psi - \varphi} + \Big( 1 + \frac1\varepsilon \Big) \lvert \partial \psi \rvert^2 \lvert f \rvert^2 e^{-\varphi} , $$
và $e^{2 \psi - \varphi} = e^{-\varphi_1}$. Ta lấy tích phân, dùng @prop:dbar-identity và bỏ đi số hạng chứa $\lvert \bar\partial_k f_j \rvert^2$.

Phần 2. Với $f$ trơn và có giá compact, đây là phần 1. Với $f \in \operatorname{dom} T^* \cap \operatorname{dom} S$, lấy các dạng $g_i$ của @prop:dbar-density. Theo @thm:lsp-riesz-fischer, một dãy con hội tụ đến $f$ hầu khắp nơi, và khi đó $A(z; g_i(z)) \to A(z; f(z))$. Các hàm này đều $\ge 0$, nên theo bổ đề Fatou, @thm:mct-fatou, vế trái ứng với $f$ không vượt quá giới hạn dưới của các vế trái ứng với $g_i$. Các vế phải hội tụ theo @eq:dbar-graph-norm.
:::

Đối với một dạng $f$ tổng quát, tích phân cuối cùng của @eq:dbar-estimate có thể bằng vô cùng, nên trong phần 2 số hạng này nằm ở vế trái. Trong chứng minh định lý Hörmander, ta làm cho $\varphi$ lồi ở gần biên đến mức $A \ge 0$. Đó là chỗ tính giả lồi được dùng đến.

::: check chk:dbar-identity
1. Viết @eq:dbar-identity với $n = 1$ và so sánh với @lem:dbar-identity-one.
2. Cho $\varphi = 0$ và $f$ trơn có giá compact, thỏa mãn $\bar\partial f = 0$ và $\sum \partial_j f_j = 0$. Từ đồng nhất thức suy ra được điều gì?
3. Trong @eq:dbar-adjoint-psi, cho $\psi = 0$. Ta được công thức nào cho $T^* f$, và khi đó @eq:dbar-estimate trở thành gì khi $\varepsilon \to 0$?
:::
