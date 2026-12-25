---
title: Phép biến đổi Möbius
source: content/N5-complex-analysis/09-conformal/02-conf-mobius.md
source_hash: "8ccb1608"
translator: agent
reviewed_by: ""
---

Các ánh xạ của mục này là thương của hai đa thức bậc nhất. Chúng được xác định trên toàn bộ [[extended-complex-plane|mặt phẳng phức mở rộng]] $\hat{\mathbb{C}} = \mathbb{C} \cup \{\infty\}$, và mỗi ánh xạ là một song ánh từ $\hat{\mathbb{C}}$ lên chính nó.

::: definition def:conf-mobius (Phép biến đổi Möbius)
Cho $a, b, c, d \in \mathbb{C}$ với $ad - bc \ne 0$. **Phép biến đổi Möbius** với các hệ số này là ánh xạ $T \colon \hat{\mathbb{C}} \to \hat{\mathbb{C}}$ với
$$ T(z) = \frac{az + b}{cz + d} . $$ {#eq:conf-mobius}
Nếu $c \ne 0$, ta đặt $T(-d/c) = \infty$ và $T(\infty) = \frac{a}{c}$. Nếu $c = 0$, ta đặt $T(\infty) = \infty$. Ta viết $T_M$ cho ánh xạ có ma trận $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$.
:::

::: lean def:conf-mobius
:::

Điều kiện $ad - bc \ne 0$ nói rằng [[determinant|định thức]] của $M$ khác $0$. Nó loại trừ các ánh xạ hằng: nếu $ad = bc$, tử số và mẫu số tỉ lệ với nhau. Các giá trị tại $\infty$ và tại $-d/c$ là các giới hạn của $T(z)$, nên $T$ liên tục trên $\hat{\mathbb{C}}$ với khoảng cách dây cung của Chương 1. Ở nơi $cz + d \ne 0$,
$$ T'(z) = \frac{a (cz + d) - c (az + b)}{(cz + d)^2} = \frac{ad - bc}{(cz + d)^2} \ne 0 , $$ {#eq:conf-mobius-derivative}
nên $T$ bảo giác trên $\mathbb{C}$ bỏ đi cực điểm.

## Ma trận

Một điểm $z \in \mathbb{C}$ tương ứng với vectơ $\binom{z}{1}$ của $\mathbb{C}^2$ và với mọi bội khác không của nó, và $\infty$ tương ứng với các bội của $\binom{1}{0}$. Khi đó mỗi vectơ khác không $\binom{z_1}{z_2}$ đại diện cho một điểm của $\hat{\mathbb{C}}$, là thương $\frac{z_1}{z_2}$, với $\frac{z_1}{0} = \infty$. Trong ngôn ngữ này một ánh xạ Möbius là một tích ma trận: vì
$$ M \binom{z}{1} = \binom{az + b}{cz + d} , $$
vectơ $M \binom{z}{1}$ đại diện cho $T_M(z)$, và $M \binom{1}{0} = \binom{a}{c}$ đại diện cho $T_M(\infty)$.

::: theorem thm:conf-mobius-group (Ánh xạ Möbius và ma trận)
Cho $M$ và $N$ là các ma trận phức $2 \times 2$ khả nghịch.

1. $T_M \circ T_N = T_{MN}$, và $T_I$ là ánh xạ đồng nhất.
2. $T_M$ là một song ánh của $\hat{\mathbb{C}}$, với ánh xạ ngược $T_{M^{-1}}$. Ánh xạ ngược của $\frac{az + b}{cz + d}$ là $\frac{dw - b}{-cw + a}$.
3. $T_M = T_N$ đúng khi $N = \lambda M$ với một số $\lambda \ne 0$.

Vậy các ánh xạ Möbius đóng với phép hợp thành và phép lấy nghịch đảo. Mỗi ánh xạ có một ma trận với định thức $1$, và ma trận này duy nhất sai khác dấu.
:::

::: proof
1. Nếu vectơ $v$ đại diện cho $z$, thì $N v$ đại diện cho $T_N(z)$, và $M(Nv) = (MN) v$ đại diện cho $T_M(T_N(z))$.
2. Theo phần 1, $T_M \circ T_{M^{-1}} = T_{M^{-1}} \circ T_M = T_I$. Ma trận $\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ là một bội của $M^{-1}$, nên nó cho cùng ánh xạ theo phần 3.
3. Nếu $N = \lambda M$, các vectơ $Nv$ và $Mv$ tỉ lệ với nhau. Ngược lại, cho $T_M = T_N$. Khi đó $P = M^{-1} N$ có $T_P = T_I$. Ánh xạ $T_P$ giữ cố định $0$, $\infty$ và $1$, nên $P \binom01$ là một bội của $\binom01$, $P \binom10$ là một bội của $\binom10$, và $P$ là ma trận chéo, $P = \operatorname{diag}(\lambda, \mu)$. Khi đó $T_P(1) = \frac{\lambda}{\mu} = 1$, nên $P = \lambda I$ và $N = \lambda M$. Nếu $\det M = 1$, thì $\lambda M$ có định thức $1$ đúng khi $\lambda^2 = 1$.
:::

::: lean thm:conf-mobius-group
:::

Trong ngôn ngữ đại số, các ánh xạ Möbius tạo thành một nhóm với phép hợp thành, và nhóm này là nhóm các ma trận khả nghịch modulo các ma trận vô hướng khác không. Chương trình của chương lưu một ánh xạ Möbius dưới dạng một ma trận phức $2 \times 2$, hợp thành các ánh xạ bằng [[matrix-product|tích ma trận]] và lấy nghịch đảo chúng bằng ma trận của phần 2.

## Bốn loại nhân tử

Mỗi ánh xạ Möbius là hợp của các ánh xạ thuộc bốn loại đơn giản: các phép tịnh tiến $z \mapsto z + b$, các phép co giãn $z \mapsto r z$ với $r > 0$, các phép quay $z \mapsto e^{i\theta} z$, và phép nghịch đảo $z \mapsto \frac{1}{z}$. Nếu $c = 0$, thì $T(z) = \frac{a}{d} z + \frac{b}{d}$ là một phép quay và một phép co giãn theo sau bởi một phép tịnh tiến. Nếu $c \ne 0$, phép chia cho
$$ \frac{az + b}{cz + d} = \frac{a}{c} - \frac{ad - bc}{c^2} \cdot \frac{1}{z + d/c} , $$ {#eq:conf-mobius-factors}
nên $T$ là phép tịnh tiến theo $\frac{d}{c}$, rồi phép nghịch đảo, rồi phép nhân với $-\frac{ad - bc}{c^2}$, rồi phép tịnh tiến theo $\frac{a}{c}$.

## Đường tròn và đường thẳng

Một *đường tròn trong* $\hat{\mathbb{C}}$ là một đường tròn trong $\mathbb{C}$ hoặc một đường thẳng trong $\mathbb{C}$ cùng với điểm $\infty$. Theo @thm:hol-stereographic-circles, đây là ảnh của các đường tròn trên [[riemann-sphere|mặt cầu Riemann]]. Mỗi đường tròn trong $\hat{\mathbb{C}}$ là tập nghiệm $z \in \mathbb{C}$, cùng với $\infty$ khi $A = 0$, của một phương trình
$$ A z \bar z + \bar\beta z + \beta \bar z + D = 0 , \qquad A, D \in \mathbb{R}, \quad \beta \in \mathbb{C}, \quad |\beta|^2 > AD . $$ {#eq:conf-circle}
Với $A \ne 0$ đây là đường tròn tâm $-\beta/A$ và bán kính $\sqrt{|\beta|^2 - AD}/|A|$, và với $A = 0$ nó là một đường thẳng. Đây là @eq:hol-circle-equation dưới dạng phức.

::: theorem thm:conf-circles (Đường tròn đi tới đường tròn) {lean="none: needs the circles of the extended plane and a split of a map into simple maps; the proof is long"}
Một phép biến đổi Möbius ánh xạ mỗi đường tròn trong $\hat{\mathbb{C}}$ lên một đường tròn trong $\hat{\mathbb{C}}$.
:::

::: proof
Theo @eq:conf-mobius-factors, chỉ cần kiểm tra bốn loại nhân tử. Các phép tịnh tiến, co giãn và quay biến đường tròn thành đường tròn và đường thẳng thành đường thẳng. Với phép nghịch đảo, đặt $z = \frac{1}{w}$ vào @eq:conf-circle và nhân với $w \bar w$. Ta được
$$ D w \bar w + \beta w + \bar\beta \bar w + A = 0 , $$
một phương trình cùng dạng với $A$ và $D$ đổi chỗ cho nhau và $\beta$ được thay bằng $\bar\beta$, và với cùng điều kiện $|\beta|^2 > AD$. Các điểm $z = 0$ và $z = \infty$ đi tới $w = \infty$ và $w = 0$. Chúng nằm trên đường tròn thứ nhất khi $D = 0$ hoặc $A = 0$, và ảnh của chúng nằm trên đường tròn thứ hai vì cùng lý do.
:::

Vậy một ánh xạ Möbius gửi một đường tròn đi qua cực điểm $-d/c$ của nó tới một đường thẳng, và mọi đường tròn khác tới một đường tròn. @fig:conf-mobius-grid cho thấy ảnh của một lưới ô vuông: mỗi đường lưới đi tới một cung của một đường tròn qua $T(\infty)$.

::: figure fig:conf-mobius-grid {fig=n5-conf-mobius-grid width=0.66 panels=2}
(a) Lưới các đường thẳng $x = k/4$ và $y = k/4$, $-4 \le k \le 4$, trong hình vuông $[-1, 1]^2$. (b) Ảnh của nó qua $T(z) = \frac{z + 1}{z - 2}$. Mỗi đường lưới kéo dài thành một đường thẳng qua $\infty$, nên ảnh của nó là một cung của một đường tròn qua $T(\infty) = 1$. Đường thẳng $y = 0$ đi qua cực điểm $2$, và ảnh của nó là một đoạn của trục thực. Ảnh của các đường nằm ngang và các đường thẳng đứng gặp nhau theo góc vuông.
:::

::: check chk:conf-mobius
1. Tìm ma trận của hợp của $z \mapsto \frac{z + 1}{z}$ với $z \mapsto 2z - 1$, theo cả hai thứ tự.
2. Tìm ánh xạ ngược của $T(z) = \frac{2z + i}{z - i}$.
3. Tìm ảnh của đường tròn $|z - 1| = 1$ qua $z \mapsto \frac{1}{z}$.
:::
