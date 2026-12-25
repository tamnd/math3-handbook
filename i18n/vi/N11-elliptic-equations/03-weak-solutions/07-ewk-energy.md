---
title: "Năng lượng và hệ số thay đổi"
source: content/N11-elliptic-equations/03-weak-solutions/07-ewk-energy.md
source_hash: "0fb2f955"
translator: agent
reviewed_by: ""
---

## Năng lượng nhỏ nhất

Với $A$ đối xứng, nghiệm yếu lại là hàm có năng lượng nhỏ nhất, như trong nguyên lý Dirichlet (@thm:pne-weak).

::: proposition prop:ewk-minimum (Cực tiểu của năng lượng)
Cho $U$ bị chặn, $A$ đối xứng, $b = 0$ và $c \ge 0$. Cho $\ell \in H^{-1}(U)$ và $g \in H^1(U)$, và cho $u$ là nghiệm yếu của $Lu = \ell$ với $u - g \in H_0^1(U)$. Với $v \in H^1(U)$ sao cho $v - g \in H_0^1(U)$, đặt
$$ J(v) = \frac12 a(v, v) - \ell(v - g) . $$ {#eq:ewk-energy-functional}
Khi đó $J(v) = J(u) + \frac12 a(v - u, v - u)$. Vậy $J$ đạt cực tiểu tại $u$ và chỉ tại $u$.
:::

::: proof
Đặt $w = v - u \in H_0^1(U)$. Vì $a$ đối xứng, $\frac12 a(u + w, u + w) = \frac12 a(u, u) + a(u, w) + \frac12 a(w, w)$. Ở đây $a(u, w) = \ell(w)$, và $\ell(v - g) = \ell(u - g) + \ell(w)$. Trừ hai đẳng thức. Số hạng cuối dương khi $w \ne 0$ theo @eq:ewk-poincare.
:::

Nếu $A$ không đối xứng, hoặc $b \ne 0$, thì nói chung không có năng lượng như vậy: tại một điểm cực tiểu của $\frac12 a(v, v) - \ell(v)$ chỉ có phần đối xứng của $a$ xuất hiện. Vậy định lý Lax-Milgram cho nhiều hơn phương pháp trực tiếp. Phương pháp trực tiếp lại cho nhiều hơn theo một hướng khác: nó dùng được cho các năng lượng không phải là bậc hai (@prop:wtop-direct-method và N17).

## Khi các hệ số hội tụ

Ta không thể đo $A$ một cách chính xác. Một sai số nhỏ trong $A$ có gây ra một sai số nhỏ trong $u$ không?

::: proposition prop:ewk-stability (Tính ổn định)
Cho $U$ bị chặn và $\ell \in H^{-1}(U)$. Cho các $A_k$ thỏa mãn @eq:ewk-elliptic với cùng $a_0$, $a_1$ với mọi $k$, và cho $A_k \to A$ hầu khắp nơi. Cho $u_k, u \in H_0^1(U)$ là các nghiệm yếu của $-\operatorname{div}(A_k \nabla u_k) = \ell$ và $-\operatorname{div}(A \nabla u) = \ell$. Khi đó $u_k \to u$ trong $H^1(U)$.
:::

::: proof
Giới hạn $A$ cũng thỏa mãn @eq:ewk-elliptic. Với $v \in H_0^1(U)$, cả $\int_U A_k \nabla u_k \cdot \nabla v \, dx$ lẫn $\int_U A \nabla u \cdot \nabla v \, dx$ đều bằng $\ell(v)$. Vậy
$$ \int_U A_k \nabla (u_k - u) \cdot \nabla v \, dx = \int_U (A - A_k) \nabla u \cdot \nabla v \, dx . $$
Lấy $v = u_k - u$. Suy ra $a_0 \lVert \nabla (u_k - u) \rVert \le \lVert (A - A_k) \nabla u \rVert$. Vế phải tiến tới $0$ nhờ định lý hội tụ bị trội, với hàm trội $2a_1 |\nabla u|$. Dùng @eq:ewk-poincare.
:::

Đây là một công cụ cho các chương sau. Một $A$ đo được và bị chặn là giới hạn hầu khắp nơi của các ma trận trơn $A_k = A * \rho_{1/k}$ với cùng các cận, trong đó $A = a_0 I$ ngoài $U$. Vì vậy một ước lượng đã được chứng minh cho các hệ số trơn, với các hằng số chỉ phụ thuộc vào $a_0$ và $a_1$, chuyển được sang mọi hệ số.

## Khi các hệ số dao động

Một sự hội tụ yếu hơn của $A_k$ là không đủ. Ví dụ tốt nhất là một vật liệu gồm các lớp mỏng.

::: proposition prop:ewk-harmonic-mean (Các lớp mỏng)
Cho $A \colon \mathbb{R} \to [a_0, a_1]$ đo được và tuần hoàn với chu kỳ $1$, và đặt $\frac{1}{A_h} = \int_0^1 \frac{dy}{A(y)}$. Với $f \in L^2(0, 1)$ và $\varepsilon > 0$, cho $u_\varepsilon \in H_0^1(0, 1)$ là nghiệm yếu của
$$ -\big( A(\tfrac x\varepsilon) \, u_\varepsilon' \big)' = f . $$ {#eq:ewk-thin-layers}
Khi $\varepsilon \to 0$, $u_\varepsilon$ hội tụ đều và hội tụ yếu trong $H^1(0, 1)$ tới nghiệm $u \in H_0^1(0, 1)$ của $-A_h u'' = f$. Các thông lượng $A(\frac x\varepsilon) \, u_\varepsilon'$ hội tụ đều tới $A_h u'$.
:::

::: proof
*Một giá trị trung bình.* Đặt $B(y) = \frac{1}{A(y)}$ và $m = \int_0^1 B \, dy = \frac{1}{A_h}$. Ta khẳng định rằng với $g \in L^1(0, 1)$
$$ \int_0^x g(t) \, B(\tfrac t\varepsilon) \, dt \to m \int_0^x g(t) \, dt \qquad \text{đều theo } x \in [0, 1] . $$ {#eq:ewk-average}
Cho $g$ là hàm chỉ thị của một khoảng. Một khoảng có độ dài $s$ gồm các chu kỳ trọn vẹn có độ dài $\varepsilon$ và một phần dư ngắn hơn $\varepsilon$. Vậy tích phân của $B(\frac t\varepsilon)$ trên khoảng đó sai khác $ms$ một lượng không vượt quá $\frac{\varepsilon}{a_0}$. Điều này chứng minh khẳng định cho các hàm bậc thang. Vì $0 < B \le \frac{1}{a_0}$, và các hàm bậc thang trù mật trong $L^1(0, 1)$, khẳng định đúng với mọi $g$.

*Nghiệm.* Đặt $F(x) = \int_0^x f \, dt$. Phương trình @eq:ewk-thin-layers nói rằng $A(\frac x\varepsilon) \, u_\varepsilon' = c_\varepsilon - F$ với một hằng số $c_\varepsilon$. Vậy
$$ u_\varepsilon(x) = \int_0^x (c_\varepsilon - F(t)) \, B(\tfrac t\varepsilon) \, dt , $$
và $u_\varepsilon(1) = 0$ cho $c_\varepsilon$. Theo @eq:ewk-average với $g = F$ và $g = 1$, ta có $c_\varepsilon \to c = \int_0^1 F \, dt$, và $u_\varepsilon \to u$ đều với $u(x) = m \int_0^x (c - F) \, dt$. Hàm $u$ này thỏa mãn $u(0) = u(1) = 0$ và $A_h u' = c - F$, nên $-A_h u'' = f$. Thông lượng là $c_\varepsilon - F$, và nó hội tụ đều tới $c - F = A_h u'$.

*Sự hội tụ yếu.* Các đạo hàm $u_\varepsilon'$ bị chặn trong $L^2(0, 1)$, và $\int_0^1 u_\varepsilon' \varphi \, dx = -\int_0^1 u_\varepsilon \varphi' \, dx \to \int_0^1 u' \varphi \, dx$ với các hàm thử $\varphi$. Các hàm thử trù mật trong $L^2(0, 1)$, nên $u_\varepsilon' \rightharpoonup u'$.
:::

Số $A_h$ là trung bình điều hòa của $A$. Chứng minh của @eq:ewk-average cũng dùng được cho $A$ thay cho $B$, nên các hệ số $A(\frac x\varepsilon)$ hội tụ yếu tới trung bình cộng, nhưng các nghiệm không nhận ra trung bình cộng đó.

::: example ex:ewk-means (Hai trung bình)
Cho $A = 1$ trên một nửa của mỗi chu kỳ và $A = 4$ trên nửa kia. Khi đó $\frac{1}{A_h} = \frac12 (1 + \frac14) = \frac58$, nên $A_h = 1.6$. Đây là thông lượng trong @ex:ewk-wall. Trung bình cộng là $2.5$. Với $f = 1$, giới hạn là $u = \frac{x(1 - x)}{3.2}$ với giá trị lớn nhất $0.078$. Trung bình cộng sẽ cho $0.05$ (@fig:ewk-homogenization). Một khối gồm các lớp như vậy có độ dẫn nhiệt $1.6$ theo hướng vuông góc với các lớp. Dọc theo các lớp, hàm $u = x_2$ là nghiệm của phương trình, và thông lượng của nó có trung bình $2.5$. Vậy một hỗn hợp mịn của hai vật liệu với $A = k_i I$ hoạt động như một vật liệu mà trong đó $A$ không phải là một bội của $I$.
:::

::: figure fig:ewk-homogenization {fig=n11-ewk-homogenization width=0.95}
Các nghiệm của @eq:ewk-thin-layers với $f = 1$ và các lớp của @ex:ewk-means, khi $\varepsilon = \frac14, \frac18, \frac1{16}$, và giới hạn của chúng, màu hồng cánh sen. (a) Các hàm. Đường cong nét đứt ứng với trung bình cộng. (b) Các đạo hàm khi $\varepsilon = \frac18$ và ở giới hạn. Ngoài vùng ở giữa, chúng không tới gần nhau, nhưng các trung bình của chúng thì có.
:::

::: check chk:ewk-energy
1. Cho $A$ đối xứng, $g = 0$, $b = 0$ và $c \ge 0$, và cho $u$ là nghiệm yếu. Hãy biểu diễn $J(u)$ theo $a(u, u)$. Nó có dấu gì?
2. Trong @prop:ewk-stability, cho $A_k = A + \delta_k I$ với $\delta_k > 0$ và $\delta_k \to 0$. Hãy ước lượng $\lVert \nabla(u_k - u) \rVert$ theo $|\delta_k| \lVert \nabla u \rVert$.
3. Hãy chứng tỏ rằng $A_h$ không vượt quá trung bình cộng. Khi nào chúng bằng nhau?
:::
