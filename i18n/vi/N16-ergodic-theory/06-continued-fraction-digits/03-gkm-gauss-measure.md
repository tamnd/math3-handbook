---
title: "Độ đo của Gauss"
source: content/N16-ergodic-theory/06-continued-fraction-digits/03-gkm-gauss-measure.md
source_hash: "1e851bff"
translator: agent
reviewed_by: ""
---

Độ đo Lebesgue không bất biến: tập $\{ x : a_1(x) = 1 \}$ có độ dài $\frac12$, nhưng nghịch ảnh của nó có độ dài $\sum_k m(I(k, 1)) = \sum_k \frac{1}{(k + 1)(2k + 1)} = 0.386$.

::: definition def:gkm-gauss-measure (Độ đo Gauss)
**Độ đo Gauss** là độ đo xác suất $\mu$ trên $[0, 1)$ với
$$ \mu(E) = \frac{1}{\log 2} \int_E \frac{dx}{1 + x} . $$ {#eq:gkm-gauss-measure}
:::

Một khoảng $(a, b)$ có $\mu((a, b)) = \log_2 \frac{1 + b}{1 + a}$. Mật độ này nằm giữa $\frac{1}{2 \log 2} = 0.7213$ và $\frac{1}{\log 2} = 1.4427$, nên
$$ \frac{1}{2 \log 2} \, m(E) \le \mu(E) \le \frac{1}{\log 2} \, m(E) $$ {#eq:gkm-compare}
với mỗi tập Borel $E$. Vậy $m$ và $\mu$ có cùng các tập có độ đo không.

::: theorem thm:gkm-gauss-measure (Tính bất biến của độ đo Gauss)
Ánh xạ $G$ bảo toàn độ đo Gauss, nên $([0, 1), \mu, G)$ là một hệ.
:::

::: proof
@ex:mps-gauss kiểm tra rằng $\mathcal{L}\rho = \rho$ với mật độ $\rho$ của $\mu$. Sau đây là một chứng minh bằng các khoảng. Các tập $[0, t)$ với $0 < t \le 1$ tạo thành một π-hệ sinh ra các tập Borel, nên theo @prop:mps-pi-system ta chỉ cần thử chúng. Bỏ qua các số hữu tỉ, tập $G^{-1}[0, t)$ là hợp của các khoảng $(\frac{1}{k + t}, \frac1k)$, $k \ge 1$. Vậy
$$ \mu(G^{-1}[0, t)) = \sum_{k \ge 1} \log_2 \frac{1 + \frac1k}{1 + \frac{1}{k + t}} = \sum_{k \ge 1} \Big( \log_2 \frac{k + 1}{k + 1 + t} - \log_2 \frac{k}{k + t} \Big) . $$
Đây là một tổng lồng nhau và nó bằng $\log_2(1 + t) = \mu([0, t))$, vì $\log_2 \frac{K + 1}{K + 1 + t} \to 0$.
:::

Trong @fig:gkm-map tổng các độ đo Gauss của các nghịch ảnh của $E$ bằng độ đo của $E$.

::: figure fig:gkm-map {fig=n16-gkm-map width=0.75}
Các nhánh đầu tiên của $G$ với $E = [0.4, 0.7]$ trên trục tung và các nghịch ảnh của nó trên trục hoành. Ta có $\mu(E) = 0.2801$, và ba nghịch ảnh đầu tiên có các độ đo $0.1102$, $0.0479$ và $0.0268$.
:::

## Mật độ này từ đâu đến

Chứng minh trên kiểm tra mật độ, nhưng nó không nói làm thế nào để tìm ra mật độ ấy. Ánh xạ $G$ quên chữ số đầu tiên. Ta hãy lưu các chữ số mà nó quên vào một tọa độ thứ hai $y$: khi $x$ trở thành $Gx$, thì $y$ nhận chữ số đầu tiên mới $a_1(x)$.

::: proposition prop:gkm-extension (Mở rộng tự nhiên của phép biến đổi Gauss)
Trên $X \times X$, đặt
$$ \widehat{G}(x, y) = \Big( Gx, \ \frac{1}{a_1(x) + y} \Big) , \qquad \widehat\mu(E) = \frac{1}{\log 2} \iint_E \frac{dx \, dy}{(1 + xy)^2} . $$ {#eq:gkm-extension}

1. Ánh xạ $\widehat{G}$ là một song ánh từ $X \times X$ lên chính nó, và nó bảo toàn độ đo xác suất $\widehat\mu$.
2. Tọa độ thứ nhất đưa $\widehat\mu$ tới $\mu$.
3. Hệ $(X \times X, \widehat\mu, \widehat{G})$ đẳng cấu với mở rộng tự nhiên của $(X, \mu, G)$.
:::

::: proof
1. Một điểm $(u, v) \in X \times X$ có đúng một nghịch ảnh: $a_1(x)$ phải là $k = a_1(v)$, và khi đó $y = \frac1v - k$ và $x = \frac{1}{k + u}$. Trên dải $a_1(x) = k$ ta có $u = \frac1x - k$ và $v = \frac{1}{k + y}$. Vậy định thức Jacobi có giá trị tuyệt đối $x^{-2} (k + y)^{-2}$, và $1 + uv = \frac{1/x + y}{k + y} = \frac{1 + xy}{x (k + y)}$. Vậy $(1 + uv)^{-2} \, du \, dv = (1 + xy)^{-2} \, dx \, dy$. Theo phép đổi biến (@thm:cvar-change-of-variables) $\widehat{G}$ bảo toàn $\widehat\mu$ trên mỗi dải. Các ảnh của các dải rời nhau, và chúng lấp đầy $X \times X$.
2. Với $0 < x < 1$ ta có $\int_0^1 \frac{dy}{(1 + xy)^2} = \frac1x \big( 1 - \frac{1}{1 + x} \big) = \frac{1}{1 + x}$. Vậy ảnh này có mật độ của $\mu$, và $\widehat\mu$ là một độ đo xác suất.
3. Một điểm của mở rộng tự nhiên trong @thm:mps-natural-extension là một lịch sử $(x_0, x_1, \dots)$ trong $X$ với $G x_{i+1} = x_i$. Đưa $(x, y)$ tới lịch sử gồm các tọa độ thứ nhất của $\widehat{G}^{-i}(x, y)$. Với $y = [0; b_1, b_2, \dots]$ lịch sử này là $x_0 = x$ và $x_i = [0; b_i, \dots, b_1, a_1, a_2, \dots]$. Vậy ánh xạ này là đơn ánh, và nó là toàn ánh, vì $b_i = a_1(x_i)$ đọc được từ lịch sử. Nó đo được, và ánh xạ ngược của nó cũng vậy, vì $y$ là giới hạn của các số $[0; a_1(x_1), \dots, a_1(x_n)]$. Nó chuyển $\widehat{G}$ thành ánh xạ của mở rộng tự nhiên. Với mỗi $n$, tọa độ $x_n$ có phân phối $\mu$, theo phần 1 và phần 2. Theo phần 1 của @thm:mps-natural-extension chỉ có một độ đo xác suất như vậy.
:::

Mật độ $(1 + xy)^{-2}$ đối xứng theo $x$ và $y$. Vậy các chữ số có cùng phân phối khi ta đọc chúng từ phải sang trái.

Theo @fig:gkm-extension $\widehat{G}$ hoạt động như ánh xạ thợ làm bánh của @prop:mps-baker, với vô hạn dải.

::: figure fig:gkm-extension {fig=n16-gkm-extension width=0.95}
Trái: hình vuông với các đường cong mà trên đó mật độ của $\widehat\mu$ là hằng số, và các dải $a_1(x) = 1, 2, 3$. Phải: ảnh của chúng qua $\widehat{G}$, chính là các dải $a_1(y) = 1, 2, 3$. Một dải và ảnh của nó có cùng độ đo.
:::

Các nhân tử trong @eq:gkm-matrix là đối xứng. Vậy tích chuyển vị, có các hàng $(p_{n-1}, q_{n-1})$ và $(p_n, q_n)$, là tích ứng với các chữ số theo thứ tự ngược lại. Cột thứ hai của nó cho
$$ \frac{q_{n-1}}{q_n} = [0; a_n, a_{n-1}, \dots, a_1] . $$ {#eq:gkm-reverse}
Nếu ta dùng công thức của $\widehat{G}$ cả với $y = 0$, thì $\widehat{G}^n(x, 0) = \big( G^n x, \frac{q_{n-1}(x)}{q_n(x)} \big)$ (xem @exr:gkm-pair-law).

::: check chk:gkm-gauss-measure
1. Tính $\mu(I(k))$ với khoảng $I(k)$ hạng $1$.
2. Tính $\mu(I(1, 2))$ và so sánh nó với độ dài $\frac{1}{12}$.
3. Trong dải $a_1(x) = 1$, điểm nào của $X \times X$ là điểm bất động của $\widehat{G}$?
:::
