---
title: Định lý Stokes cho các hình lập phương
source: content/N2-multivariable-calculus/16-differential-forms/06-df-stokes-cubes.md
source_hash: "23ca99ba"
translator: agent
reviewed_by: ""
---

Để lấy tích phân một $k$-dạng, ta cần một tập có số chiều $k$ cùng với một chiều. Các tập đơn giản nhất như vậy là ảnh của hình lập phương $[0, 1]^k$.

## Hình lập phương và tích phân trên chúng

::: definition def:singular-cube (Hình lập phương kỳ dị)
Cho $k \ge 1$. Một **hình lập phương kỳ dị** có số chiều $k$ trong $U$, hay một $k$-lập phương kỳ dị, là một ánh xạ trơn $c \colon [0, 1]^k \to U$. Trơn nghĩa là $c$ mở rộng được thành một ánh xạ trơn trên một tập mở chứa $[0, 1]^k$. Một $0$-lập phương kỳ dị là một điểm của $U$. Một **xích lập phương** là một tổng hình thức $m_1 c_1 + \dots + m_r c_r$ của các $k$-lập phương kỳ dị với các hệ số nguyên.
:::

::: lean def:singular-cube
:::

Từ kỳ dị nói rằng $c$ không nhất thiết là đơn ánh: ảnh có thể là một đường cong, hay một điểm. Một đường cong trên $[0, 1]$ là một 1-lập phương kỳ dị, và một mảnh mặt trên hình vuông đơn vị là một 2-lập phương kỳ dị. Ánh xạ đồng nhất $I^k$ của $[0, 1]^k$ là một $k$-lập phương kỳ dị trong $\mathbb{R}^k$.

::: definition def:integral-form-cube (Tích phân của một dạng trên một hình lập phương)
Cho $k \ge 1$, cho $\omega$ là một $k$-dạng liên tục trên $U$, và cho $c$ là một $k$-lập phương kỳ dị trong $U$. Kéo lùi $c^{*} \omega$ là một dạng bậc $k$ trên $[0, 1]^k$, và tích phân của $\omega$ trên $c$ là
$$ \int_c \omega = \int_{[0, 1]^k} c^{*} \omega , $$ {#eq:df-integral-cube}
với vế phải như trong @eq:df-integral-top. Với một 0-lập phương kỳ dị, tức một điểm $\mathbf{p}$, và một hàm $f$, tích phân là $f(\mathbf{p})$. Trên một xích, $\int_{m_1 c_1 + \dots + m_r c_r} \omega = m_1 \int_{c_1} \omega + \dots + m_r \int_{c_r} \omega$.
:::

::: lean def:integral-form-cube
:::

Với $k = 1$, đây là tích phân đường của @eq:df-line-integral dọc theo đường cong $c$. Với $k = 2$ trong $\mathbb{R}^3$, cho $\omega$ là dạng thông lượng của $\mathbf{F}$. Theo @eq:df-pullback-value và @eq:df-two-form-flux, $c^{*} \omega = \mathbf{F}(c) \cdot (c_u \times c_v) \, du \wedge dv$. Vậy $\int_c \omega$ là thông lượng của $\mathbf{F}$ qua mảnh $c$ với pháp tuyến $c_u \times c_v$, như trong @def:flux-integral.

## Biên

Biên của một hình lập phương là một xích các hình lập phương có số chiều nhỏ hơn một. Với $1 \le i \le k$ và $\alpha \in \{0, 1\}$, mặt $(i, \alpha)$ của $c$ là $(k - 1)$-lập phương kỳ dị
$$ c_{(i, \alpha)}(t_1, \dots, t_{k-1}) = c(t_1, \dots, t_{i-1}, \alpha, t_i, \dots, t_{k-1}) , $$ {#eq:df-face}
trong đó ta đặt $\alpha$ vào vị trí $i$. Biên của $c$ là xích
$$ \partial c = \sum_{i=1}^{k} \sum_{\alpha = 0, 1} (-1)^{i + \alpha} \, c_{(i, \alpha)} . $$ {#eq:df-cube-boundary}
Với một 1-lập phương, $\partial c = c(1) - c(0)$, điểm cuối trừ điểm đầu. Với hình vuông $I^2$, bốn mặt cùng các dấu của chúng là bốn cạnh, đi ngược chiều kim đồng hồ (@fig:df-cube-boundary).

::: figure fig:df-cube-boundary {fig=n2-cube-boundary width=0.6}
Hình vuông đơn vị $I^2$ và bốn mặt của nó. Mặt $(i, \alpha)$ cố định tọa độ $t_i$ tại $\alpha$, chạy theo chiều của tọa độ còn lại, và mang dấu $(-1)^{i + \alpha}$. Với các dấu này, cạnh dưới và cạnh phải đi xuôi, còn cạnh trên và cạnh trái đi ngược, nên biên đi ngược chiều kim đồng hồ.
:::

## Định lý

::: theorem thm:stokes-cube (Định lý Stokes cho các hình lập phương) {lean="none: phát biểu dùng biên của một lập phương kỳ dị, mà thư viện này chưa định nghĩa"}
Cho $k \ge 1$, cho $\omega$ là một $(k - 1)$-dạng thuộc lớp $C^1$ trên $U$, và cho $c$ là một $k$-lập phương kỳ dị trong $U$. Khi đó
$$ \int_c d\omega = \int_{\partial c} \omega . $$ {#eq:df-stokes-cube}
:::

::: proof
Trước hết cho $c = I^k$, hình lập phương đồng nhất trong $\mathbb{R}^k$. Một $(k - 1)$-dạng trên $\mathbb{R}^k$ là tổng các số hạng $f \, dx_1 \wedge \dots \wedge \widehat{dx_i} \wedge \dots \wedge dx_k$, trong đó dấu mũ nghĩa là thừa số $dx_i$ bị bỏ đi. Cả hai vế của @eq:df-stokes-cube đều tuyến tính theo $\omega$, nên ta lấy $\omega$ bằng một số hạng như vậy. Trong $d\omega = \sum_j f_{x_j} \, dx_j \wedge dx_1 \wedge \dots \wedge \widehat{dx_i} \wedge \dots \wedge dx_k$, chỉ còn lại $j = i$, và việc chuyển $dx_i$ đến vị trí $i$ đi qua $i - 1$ thừa số. Với định lý Fubini (@thm:fubini-box), lấy tích phân theo $x_i$ trước, và định lý cơ bản của giải tích (@thm:ftc-second), ta được
$$ \int_{I^k} d\omega = (-1)^{i-1} \int_{[0, 1]^k} f_{x_i} = (-1)^{i-1} \int_{[0, 1]^{k-1}} \big( f(\dots, 1, \dots) - f(\dots, 0, \dots) \big) , $$
trong đó $f(\dots, \alpha, \dots)$ có $\alpha$ ở vị trí $i$ và $t_1, \dots, t_{k-1}$ ở các vị trí còn lại. Giờ đến biên. Trên mặt $(j, \alpha)$, tọa độ $x_j$ là hằng số $\alpha$, nên kéo lùi của $dx_j$ bằng 0. Với $j \ne i$, dạng $\omega$ chứa $dx_j$, và kéo lùi của nó lên mặt đó bằng 0. Với $j = i$, mặt biến $x_1, \dots, \widehat{x_i}, \dots, x_k$ thành $t_1, \dots, t_{k-1}$, và kéo lùi của $\omega$ là $f(\dots, \alpha, \dots) \, dt_1 \wedge \dots \wedge dt_{k-1}$. Với các dấu $(-1)^{i+1}$ cho $\alpha = 1$ và $(-1)^i$ cho $\alpha = 0$,
$$ \int_{\partial I^k} \omega = (-1)^{i+1} \int_{[0, 1]^{k-1}} f(\dots, 1, \dots) + (-1)^{i} \int_{[0, 1]^{k-1}} f(\dots, 0, \dots) , $$
và đó là cùng một số.

Giờ cho $c$ là một $k$-lập phương kỳ dị. Theo @thm:pullback-commutes-d và bước thứ nhất,
$$ \int_c d\omega = \int_{I^k} c^{*}(d\omega) = \int_{I^k} d(c^{*} \omega) = \int_{\partial I^k} c^{*} \omega . $$
Mặt $(i, \alpha)$ của $c$ là $c \circ I^k_{(i, \alpha)}$, nên $\int_{I^k_{(i, \alpha)}} c^{*} \omega = \int_{[0, 1]^{k-1}} (c \circ I^k_{(i, \alpha)})^{*} \omega = \int_{c_{(i, \alpha)}} \omega$. Lấy tổng trên các mặt cùng các dấu của chúng, ta được $\int_{\partial c} \omega$.
:::

## Lại bốn định lý

Định lý này chứa bốn định lý của @eq:df-four-theorems cho các hình lập phương, như trong @fig:df-stokes-unified.

- Với $k = 1$, một 0-dạng $f$ và một đường cong $c$, định lý là $\int_c df = f(c(1)) - f(c(0))$, tức định lý gradient.
- Với $k = 2$ trong $\mathbb{R}^2$ và $\omega = P \, dx + Q \, dy$, ta có $d\omega = (Q_x - P_y) \, dx \wedge dy$. Nếu $c$ là một vi phôi lên $D = c([0, 1]^2)$ với $\det Dc > 0$, thì @eq:df-cov-forms biến vế trái thành $\iint_D (Q_x - P_y) \, dA$, và vế phải là tích phân đường quanh $\partial D$, ngược chiều kim đồng hồ. Đây là định lý Green cho $D$.
- Với $k = 2$ trong $\mathbb{R}^3$ và dạng công $\omega$ của $\mathbf{F}$, $d\omega$ là dạng thông lượng của $\operatorname{curl} \mathbf{F}$, và định lý là định lý Stokes cho mảnh $c$ trên hình vuông đơn vị (@thm:stokes-patch).
- Với $k = 3$, hình hộp $c(\mathbf{t}) = (a_1 + (b_1 - a_1) t_1, \ a_2 + (b_2 - a_2) t_2, \ a_3 + (b_3 - a_3) t_3)$ và dạng thông lượng $\omega$ của $\mathbf{F}$, $d\omega = \operatorname{div} \mathbf{F} \, dx \wedge dy \wedge dz$. Mặt $(1, 0)$ nằm trong mặt phẳng $x = a_1$, pháp tuyến $c_{t_2} \times c_{t_3}$ của nó hướng theo $+\mathbf{e}_1$, và dấu của nó là $-1$. Vậy nó được tính với pháp tuyến hướng ra ngoài $-\mathbf{e}_1$, và điều tương tự đúng trên năm mặt còn lại. Đây là định lý Gauss cho hình hộp (@thm:gauss-box).

::: check chk:df-stokes-cube
1. Kiểm tra @thm:stokes-cube với $c = I^2$ và $\omega = x \, dy$: tính cả hai vế.
2. Một 3-lập phương kỳ dị có bao nhiêu mặt? Viết các dấu của các mặt $(1, 0)$, $(2, 1)$ và $(3, 1)$.
:::
