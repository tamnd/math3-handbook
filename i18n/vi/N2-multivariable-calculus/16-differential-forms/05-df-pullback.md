---
title: Kéo lùi
source: content/N2-multivariable-calculus/16-differential-forms/05-df-pullback.md
source_hash: "a7a9fbbd"
translator: agent
reviewed_by: ""
---

Quy tắc đổi biến của hàm một biến được viết là $\int_{\varphi(a)}^{\varphi(b)} f(y) \, dy = \int_a^b f(\varphi(x)) \, \varphi'(x) \, dx$. Ta thay $y$ bởi $\varphi(x)$ và $dy$ bởi $\varphi'(x) \, dx$. Phép kéo lùi làm điều tương tự cho các dạng nhiều biến.

## Định nghĩa

Cho $U \subseteq \mathbb{R}^m$ và $V \subseteq \mathbb{R}^n$ là các tập mở, với các tọa độ $x_1, \dots, x_m$ trên $U$ và $y_1, \dots, y_n$ trên $V$. Cho $\boldsymbol{\varphi} = (\varphi_1, \dots, \varphi_n) \colon U \to V$ là ánh xạ trơn.

::: definition def:pullback-form (Kéo lùi của một dạng)
**Kéo lùi** của một $k$-dạng $\omega = \sum_I a_I \, dy_I$ trên $V$ bởi $\boldsymbol{\varphi}$ là $k$-dạng trên $U$
$$ \boldsymbol{\varphi}^{*} \omega = \sum_I (a_I \circ \boldsymbol{\varphi}) \; d\varphi_{i_1} \wedge \dots \wedge d\varphi_{i_k} , \qquad d\varphi_i = \sum_{j=1}^{m} \frac{\partial \varphi_i}{\partial x_j} \, dx_j . $$ {#eq:df-pullback}
Với một hàm $f$ trên $V$, $\boldsymbol{\varphi}^{*} f = f \circ \boldsymbol{\varphi}$.
:::

::: lean def:pullback-form
:::

Vậy ta thế $\mathbf{y} = \boldsymbol{\varphi}(\mathbf{x})$ vào các hệ số và thay $dy_i$ bởi $d\varphi_i$. Giá trị của $d\varphi_i$ trên một vectơ $\mathbf{v}$ là tọa độ thứ $i$ của $D\boldsymbol{\varphi}(\mathbf{x}) \, \mathbf{v}$. Cùng với phần 3 của @prop:df-wedge-rules, điều này cho ý nghĩa của phép kéo lùi:
$$ (\boldsymbol{\varphi}^{*} \omega)(\mathbf{x})(\mathbf{v}_1, \dots, \mathbf{v}_k) = \omega(\boldsymbol{\varphi}(\mathbf{x}))\big( D\boldsymbol{\varphi}(\mathbf{x}) \, \mathbf{v}_1, \dots, D\boldsymbol{\varphi}(\mathbf{x}) \, \mathbf{v}_k \big) . $$ {#eq:df-pullback-value}
Để đo các vectơ tại $\mathbf{x}$, phép kéo lùi đẩy chúng tới bằng đạo hàm và đo các ảnh bằng $\omega$ (@fig:df-pullback). Từ @eq:df-pullback, $\boldsymbol{\varphi}^{*}(\alpha \wedge \beta) = \boldsymbol{\varphi}^{*} \alpha \wedge \boldsymbol{\varphi}^{*} \beta$. Từ @eq:df-pullback-value và quy tắc dây chuyền $D(\boldsymbol{\psi} \circ \boldsymbol{\varphi}) = D\boldsymbol{\psi} \, D\boldsymbol{\varphi}$ (@thm:chain-rule-rn), $(\boldsymbol{\psi} \circ \boldsymbol{\varphi})^{*} \omega = \boldsymbol{\varphi}^{*}(\boldsymbol{\psi}^{*} \omega)$.

::: figure fig:df-pullback {fig=n2-pullback width=0.95}
Ánh xạ tọa độ cực $\mathbf{P}(r, \theta) = (r \cos\theta, r \sin\theta)$. (a) Miền xác định, với các vectơ $\mathbf{e}_1$, $\mathbf{e}_2$ tại điểm $(r, \theta) = (1.5, 0.6)$ và một ô nhỏ của lưới. (b) Ảnh: ô trở thành một mảnh của một hình vành khăn, và $D\mathbf{P}$ biến $\mathbf{e}_1$ và $\mathbf{e}_2$ thành $(\cos\theta, \sin\theta)$ và $r(-\sin\theta, \cos\theta)$. Hình bình hành của chúng có diện tích $r = 1.5$, nên $\mathbf{P}^{*}(dx \wedge dy) = r \, dr \wedge d\theta$.
:::

::: example ex:df-polar-pullback (Tọa độ cực)
Với ánh xạ tọa độ cực $\mathbf{P}$ của @def:polar-map, với $x = r \cos\theta$ và $y = r \sin\theta$,
$$ \mathbf{P}^{*} dx = \cos\theta \, dr - r \sin\theta \, d\theta , \qquad \mathbf{P}^{*} dy = \sin\theta \, dr + r \cos\theta \, d\theta . $$
Tích ngoài của chúng là $r \cos^2\theta \, dr \wedge d\theta - r \sin^2\theta \, d\theta \wedge dr = r \, dr \wedge d\theta$. Thừa số $r$ là thừa số của tích phân trong tọa độ cực (@thm:polar-integral).
:::

## Kéo lùi và d

::: theorem thm:pullback-commutes-d (Kéo lùi giao hoán với d)
Cho $\boldsymbol{\varphi} \colon U \to V$ thuộc lớp $C^2$, và cho $\omega$ là một $k$-dạng thuộc lớp $C^1$ trên $V$. Khi đó $\boldsymbol{\varphi}^{*}(d\omega) = d(\boldsymbol{\varphi}^{*} \omega)$.
:::

::: proof
Với một hàm $f$ trên $V$, quy tắc dây chuyền cho
$$ \boldsymbol{\varphi}^{*}(df) = \sum_{i=1}^{n} \Big( \frac{\partial f}{\partial y_i} \circ \boldsymbol{\varphi} \Big) \sum_{j=1}^{m} \frac{\partial \varphi_i}{\partial x_j} \, dx_j = \sum_{j=1}^{m} \frac{\partial (f \circ \boldsymbol{\varphi})}{\partial x_j} \, dx_j = d(f \circ \boldsymbol{\varphi}) . $$
Giờ cho $\omega = a \, dy_I$. Khi đó $\boldsymbol{\varphi}^{*} \omega = (a \circ \boldsymbol{\varphi}) \, d\varphi_{i_1} \wedge \dots \wedge d\varphi_{i_k}$. Mỗi $d\varphi_i$ là khớp, nên $d(d\varphi_i) = 0$ theo @thm:d-squared-zero, và quy tắc tích @eq:df-d-product cho $d(d\varphi_{i_1} \wedge \dots \wedge d\varphi_{i_k}) = 0$. Lại theo quy tắc tích, và theo trường hợp của các hàm,
$$ d(\boldsymbol{\varphi}^{*} \omega) = d(a \circ \boldsymbol{\varphi}) \wedge d\varphi_{i_1} \wedge \dots \wedge d\varphi_{i_k} = \boldsymbol{\varphi}^{*}(da) \wedge \boldsymbol{\varphi}^{*}(dy_I) = \boldsymbol{\varphi}^{*}(da \wedge dy_I) = \boldsymbol{\varphi}^{*}(d\omega) . $$
:::

::: lean thm:pullback-commutes-d
:::

## Đổi biến

Cho $m = n$. Một dạng bậc $n$ trên $V$ là $g \, dy_1 \wedge \dots \wedge dy_n$. Phần 3 của @prop:df-wedge-rules áp dụng cho các vectơ $\mathbf{e}_1, \dots, \mathbf{e}_n$ cho $d\varphi_1 \wedge \dots \wedge d\varphi_n = \det D\boldsymbol{\varphi} \; dx_1 \wedge \dots \wedge dx_n$, và do đó
$$ \boldsymbol{\varphi}^{*}\big( g \, dy_1 \wedge \dots \wedge dy_n \big) = (g \circ \boldsymbol{\varphi}) \, \det D\boldsymbol{\varphi} \; dx_1 \wedge \dots \wedge dx_n . $$ {#eq:df-pullback-det}
Với một tập compact đo được Jordan $D$, định nghĩa tích phân của một dạng bậc $n$ bởi
$$ \int_D g \, dx_1 \wedge \dots \wedge dx_n = \int_D g , $$ {#eq:df-integral-top}
tức tích phân của Chương 10. Thứ tự $x_1, \dots, x_n$ của các thừa số là quan trọng: $\int_D g \, dx_2 \wedge dx_1 \wedge \dots = -\int_D g$. Giờ cho $\boldsymbol{\varphi}$ là một vi phôi với $\det D\boldsymbol{\varphi} > 0$ trên $U$. Khi đó @thm:change-of-variables, cùng với @eq:df-pullback-det, nói rằng
$$ \int_{\boldsymbol{\varphi}(D)} \omega = \int_D \boldsymbol{\varphi}^{*} \omega $$ {#eq:df-cov-forms}
với mỗi dạng liên tục $\omega$ bậc $n$. Nếu $\det D\boldsymbol{\varphi} < 0$ trên $U$, vế phải có thêm dấu trừ. Giá trị tuyệt đối của @eq:cov-formula được thay bởi dấu của định thức, dấu này cho biết $\boldsymbol{\varphi}$ giữ nguyên hay đảo ngược định hướng.

Trong số chiều 1, công thức @eq:df-cov-forms là quy tắc đổi biến. Một đường cong $\boldsymbol{\gamma} \colon [a, b] \to U$ kéo lùi một 1-dạng thành $\boldsymbol{\gamma}^{*} \omega = \omega(\boldsymbol{\gamma}(t))(\boldsymbol{\gamma}'(t)) \, dt$, nên @eq:df-line-integral nói rằng $\int_{\boldsymbol{\gamma}} \omega = \int_{[a, b]} \boldsymbol{\gamma}^{*} \omega$. Quy tắc $(\boldsymbol{\gamma} \circ \varphi)^{*} = \varphi^{*} \boldsymbol{\gamma}^{*}$ cùng với quy tắc đổi biến cho tính bất biến của tích phân đường khi đổi tham số (@thm:line-integral-reparametrization).

::: check chk:df-pullback
1. Cho $\boldsymbol{\varphi}(u, v) = (u^2, uv)$. Tính $\boldsymbol{\varphi}^{*}(x \, dy)$.
2. Cho $\boldsymbol{\varphi}(u, v) = (u + v, u - v)$. Tính $\boldsymbol{\varphi}^{*}(dx \wedge dy)$. $\boldsymbol{\varphi}$ có giữ nguyên định hướng không?
:::
