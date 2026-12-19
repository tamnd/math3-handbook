---
title: Đường thẳng cắt đường cong
source: content/T4-elliptic-curves/01-plane-cubics/03-cubc-intersection.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Mục này đếm các điểm của một đường thẳng trên một đường cong, dựa vào sự kiện rằng trên một trường đóng đại số, một đa thức bậc $d$ một biến là tích của $d$ nhân tử tuyến tính.

## Thu hẹp một đường cong lên một đường thẳng

Cho $C : F = 0$ là một đường cong bậc $d$ trên $K$, và cho $L$ là đường thẳng qua hai điểm phân biệt $[p]$ và $[q]$ của $\mathbb{P}^2(K)$. Các điểm của $L$ là $[sp + tq]$ với $[s : t] \in \mathbb{P}^1(K)$. Đặt $G(s, t) = F(sp + tq)$. Khi đó $G$ bằng 0 hoặc thuần nhất bậc $d$. Nếu $G = 0$, mọi điểm của $L$ nằm trên $C$, kể cả trên một mở rộng của $K$: $L$ nằm trong $C$. Một điểm $R = [s_0p + t_0q]$ nằm trên $C$ khi và chỉ khi $G(s_0, t_0) = 0$, tức là, theo định lý nhân tử, khi dạng tuyến tính $t_0s - s_0t$ chia hết $G$.

::: definition def:cubc-multiplicity (Bội giao của một đường thẳng)
Cho $L$ là một đường thẳng không nằm trong đường cong $C : F = 0$, với các điểm $[sp + tq]$, và cho $G(s, t) = F(sp + tq)$. **Bội giao** $I_R(C, L)$ của $C$ và $L$ tại điểm $R = [s_0p + t_0q]$ là số mũ của lũy thừa cao nhất của $t_0s - s_0t$ chia hết $G$. Đường thẳng $L$ tiếp xúc với $C$ tại $R$ khi $I_R(C, L) \geq 2$.
:::

Vậy $I_R(C, L) \geq 1$ khi và chỉ khi $R$ nằm trên $C$. Một cặp khác $p' = \alpha p + \beta q$, $q' = \gamma p + \delta q$ cho $G(\alpha s + \gamma t, \beta s + \delta t)$, một phép thế tuyến tính khả nghịch, nên bội không phụ thuộc vào $p$ và $q$.

Với một đường thẳng afin $y = mx + k$ trên đường cong $f(x, y) = 0$, hãy lấy $p = (0, k, 1)$ và $q = (1, m, 0)$. Khi đó $G(1, t) = f(t, mt + k)$, nên tại một điểm afin $(x_0, y_0)$, $I$ là bội của nghiệm $x_0$ của $f(x, mx + k)$, đúng là cách đếm của @sec:cubc-examples.

## Cách đếm trên một trường đóng đại số

::: theorem thm:cubc-line-cubic (Một đường thẳng cắt một đường cong bậc d tại d điểm)
Cho $C$ là một đường cong bậc $d$ trên $K$, và cho $L$ là một đường thẳng không nằm trong $C$. Khi đó $\sum_{R} I_R(C, L) \leq d$, với tổng lấy trên các điểm $R$ của $L$ có tọa độ trong $K$. Nếu $K$ đóng đại số thì dấu bằng xảy ra. Nói riêng, trên một trường đóng đại số, một đường thẳng cắt một đường bậc ba phẳng tại ba điểm, tính cả bội.
:::

::: proof
Viết $G = t^e H$ với $t$ không chia hết $H$. Khi đó $g(s) = H(s, 1)$ có bậc $d - e$. Điểm $[1 : 0]$, tức là $[p]$, đóng góp $e$. Mỗi điểm khác $[s_0 : 1]$ đóng góp bội của nghiệm $s_0$ của $g$, và tổng các bội này nhiều nhất là $d - e$. Nếu $K$ đóng đại số thì $g = c\prod_{i = 1}^{d - e}(s - a_i)$ và
$$ G(s, t) = c\, t^e \prod_{i = 1}^{d - e} (s - a_i t) , $$
nên tổng bằng $e + (d - e) = d$.
:::

Trên $\mathbb{Q}$ tổng có thể nhỏ hơn: $y = 0$ cắt $y^2 = x^3 - 2$ tại không điểm hữu tỉ nào.

## Tiếp tuyến và gradient

Các đạo hàm riêng $F_X$, $F_Y$, $F_Z$ là các đạo hàm hình thức (@def:sepn-formal-derivative), nên chúng có nghĩa trên mọi trường. Viết $\nabla F = (F_X, F_Y, F_Z)$.

::: lemma lem:cubc-taylor (Thu hẹp lên một đường thẳng qua một điểm)
Cho $F$ thuần nhất bậc $d$ và cho $p, q \in K^3$. Khi đó
$$ F(sp + tq) = s^dF(p) + s^{d - 1}t\, \bigl(q \cdot \nabla F(p)\bigr) + t^2 H(s, t) $$
với một đa thức $H$ nào đó. Hơn nữa $p \cdot \nabla F(p) = d\, F(p)$.
:::

::: proof
Cả hai vế đều cộng tính theo $F$, nên hãy lấy một đơn thức. Khai triển $(sp_1 + tq_1)^i(sp_2 + tq_2)^j(sp_3 + tq_3)^k$, các số hạng không có $t$ cho $s^d$ nhân với giá trị của đơn thức tại $p$. Các số hạng có một $t$ cho $s^{d - 1}t$ nhân với đạo hàm của đơn thức tại $p$ theo hướng $q$. Với khẳng định thứ hai, đặt $q = p$: khi đó $F(sp + tp) = (s + t)^dF(p)$, với hệ số $d\,F(p)$ của $s^{d - 1}t$. Đây là đồng nhất thức Euler.
:::

Cho $R = [p]$ là một điểm của $C$ và $L$ là đường thẳng qua $[p]$ và $[q]$. Theo bổ đề, $t^2$ chia hết $G$ khi và chỉ khi $q \cdot \nabla F(p) = 0$.

1. Nếu $\nabla F(p) \neq 0$, các $q$ này tạo thành một mặt phẳng chứa $p$, nên đúng một đường thẳng qua $R$ tiếp xúc tại đó, là $F_X(p)X + F_Y(p)Y + F_Z(p)Z = 0$.
2. Nếu $\nabla F(p) = 0$, mọi đường thẳng qua $R$ cắt $C$ ít nhất hai lần tại $R$.

@sec:cubc-singular đặt tên cho các điểm thuộc loại thứ hai.

::: definition def:cubc-flex (Điểm uốn)
Cho $R$ là một điểm của đường cong $C : F = 0$ với $\nabla F(R) \neq 0$, và cho $T$ là tiếp tuyến của $C$ tại $R$. Nếu $T$ không nằm trong $C$ và $I_R(C, T) \geq 3$ thì $R$ là một **điểm uốn của đường cong** $C$.
:::

Điểm uốn của đường cong là dạng xạ ảnh của một [[inflection-point|điểm uốn]] trong giải tích. Trên một đường bậc ba, tiếp tuyến tại một điểm uốn không cắt đường cong ở chỗ nào khác.

::: example ex:cubc-tangent-e1 (Tiếp tuyến tại điểm 3, 5 của đường cong thứ nhất)
Đường cong thứ nhất có $F = Y^2Z - X^3 + 2Z^3$, với $\nabla F = (-3X^2,\ 2YZ,\ Y^2 + 6Z^2)$. Tại $(3, 5, 1)$ gradient bằng $(-27, 10, 31)$, nên tiếp tuyến là $-27X + 10Y + 31Z = 0$, chính là đường thẳng $y = (27x - 31)/10$ của @prop:cubc-fermat-tangent.
:::

::: example ex:cubc-o-flex (Điểm ở vô cực là một điểm uốn)
Cho $F = Y^2Z + a_1XYZ + a_3YZ^2 - X^3 - a_2X^2Z - a_4XZ^2 - a_6Z^3$, dạng thuần nhất của một phương trình Weierstrass. Tại $O = [0 : 1 : 0]$, gradient bằng $(0, 0, 1)$, nên tiếp tuyến là $Z = 0$. Với $p = (0, 1, 0)$ và $q = (1, 0, 0)$, $G(s, t) = F(t, s, 0) = -t^3$, nên $I_O(C, T) = 3$ và $O$ là một điểm uốn.
:::

@fig:cubc-multiplicity cho thấy ba trường hợp trên $y^2 = x^3 + 1$. Các đường thẳng $y = x + 1$, $y = 2x - 1$ và $y = 1$ cho $x(x + 1)(x - 2)$, $x(x - 2)^2$ và $x^3$, nên $(0, 1)$ là một điểm uốn.

::: figure fig:cubc-multiplicity {fig=t4-cubc-multiplicity width=1}
Ba đường thẳng cắt $y^2 = x^3 + 1$. Trái: $y = x + 1$ cắt nó tại $(-1, 0)$, $(0, 1)$ và $(2, 3)$, mỗi điểm một lần. Giữa: tiếp tuyến $y = 2x - 1$ cắt nó hai lần tại $(2, 3)$ và một lần tại $(0, -1)$. Phải: tiếp tuyến $y = 1$ cắt nó ba lần tại điểm uốn $(0, 1)$.
:::

## Một cônic cắt một đường cong bậc d tại 2d điểm

Cho $K$ đóng đại số với $2 \neq 0$, và cho $Q : G = 0$ với $G(v) = v^{\mathsf T}Sv$ cho một ma trận đối xứng khả nghịch $S$ cỡ $3 \times 3$. Chọn một điểm $[p_0]$ của $Q$ và một mặt phẳng $W$ của $K^3$ không chứa $p_0$, với cơ sở $w_1$, $w_2$. Với $v = sw_1 + tw_2$, đặt
$$ \varphi(s, t) = G(v)\, p_0 - 2\,(p_0^{\mathsf T}Sv)\, v , $$
là điểm thứ hai mà đường thẳng qua $[p_0]$ và $[v]$ cắt $Q$. Khi đó $[s : t] \mapsto [\varphi(s, t)]$ là một song ánh từ $\mathbb{P}^1(K)$ lên $Q(K)$, với các tọa độ thuần nhất bậc 2 (@exr:cubc-bezout-conic-param). Với một đường cong $C : F = 0$ bậc $d$, định nghĩa $I_R(C, Q)$ là bội của nghiệm $[s_0 : t_0]$ của $F \circ \varphi$, trong đó $R = [\varphi(s_0, t_0)]$.

::: proposition prop:cubc-bezout-conic (Một cônic cắt một đường cong bậc d tại 2d điểm)
Cho $K$ đóng đại số với $2 \neq 0$, cho $Q$ là một cônic $v^{\mathsf T}Sv = 0$ với $S$ khả nghịch, và cho $C$ là một đường cong bậc $d$ với $Q(K) \not\subseteq C(K)$. Khi đó $\sum_{R \in Q(K)} I_R(C, Q) = 2d$.
:::

::: proof
Đa thức $F \circ \varphi$ khác 0, vì $\varphi$ là toàn ánh lên $Q(K)$, nên nó thuần nhất bậc $2d$. Như trong chứng minh của @thm:cubc-line-cubic, nó là tích của $2d$ nhân tử tuyến tính. Vì $\varphi$ là một song ánh, tổng các bội bằng $2d$.
:::

::: example ex:cubc-parabola-e2 (Một parabol và đường cong thứ hai)
Parabol $YZ = X^2$ có song ánh đơn giản hơn $[s : t] \mapsto [st : s^2 : t^2]$. Thay nó vào $F = Y^2Z - X^3 - Z^3$: $F(st, s^2, t^2) = t^2\,(s^4 - s^3t - t^4)$. Nhân tử $t^2$ nói rằng chúng cắt nhau hai lần tại $O$, nơi cả hai có tiếp tuyến $Z = 0$. Nhân tử $s^4 - s^3t - t^4$ cho bốn điểm afin $(x, x^2)$ với $x^4 - x^3 - 1 = 0$.
:::

::: remark rem:cubc-bezout (Định lý Bézout)
Đường thẳng và cônic là hai trường hợp đầu tiên của **định lý Bézout cho đường cong**. Hai đường cong phẳng xạ ảnh bậc $d$ và $e$ trên một trường đóng đại số, không có thành phần chung, cắt nhau tại đúng $de$ điểm, tính theo một bội thích hợp. Bội tổng quát và chứng minh cần thêm đại số; xem [@silvermantate2015, Appendix A]. Chương 2 dùng trường hợp $d = e = 3$: hai đường bậc ba cắt nhau tại chín điểm.
:::

::: check chk:cubc-intersection
1. Tìm bội giao của đường thẳng $y = 0$ và đường cong $y^2 = x^3 - x$ tại mỗi điểm mà chúng cắt nhau.
2. Từ gradient, tìm tiếp tuyến của $Y^2Z = X^3 + Z^3$ tại $[2 : 3 : 1]$.
3. $(0, 0)$ có phải là một điểm uốn của $y^2 + y = x^3 - x$ không? Tìm tiếp tuyến tại đó và điểm còn lại mà nó cắt đường cong.
:::
