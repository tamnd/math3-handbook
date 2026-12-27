---
title: Bổ đề Yoneda
source: content/F14-monoidal-categories/07-enriched-categories/06-enrc-yoneda.md
source_hash: "1c90d5c0"
translator: agent
reviewed_by: ""
---

Bốn người bạn sống trên một con phố dài, ở các số nhà $0$, $1$, $4$ và $6$. Bạn muốn biết từ $1$ đến $6$ bao xa, nhưng mỗi người bạn $z$ chỉ nói với bạn các khoảng cách $d(z, 6)$ và $d(z, 1)$. Hiệu $d(z, 6) - d(z, 1)$ là $5$ với hai người ở $0$ và ở $1$, là $-1$ với người ở $4$ và $-5$ với người ở $6$. Hiệu lớn nhất là câu trả lời. Vì sao cách này luôn đúng?

## Dạng yếu

Trong bổ đề Yoneda hiệp biến (@cor:yon-covariant), một phần tử $u \in F(a)$ cho phép biến đổi $\operatorname{Hom}(a, b) \to F(b)$, $f \mapsto F(f)(u)$. Trong @eq:enrc-action, ta đã viết $f \cdot u$ cho điều này trong bối cảnh làm giàu.

::: theorem thm:enrc-weak-yoneda (Bổ đề Yoneda yếu)
Cho $\mathcal{V}$ là một phạm trù monoidal đóng, $\mathcal{A}$ là một $\mathcal{V}$-phạm trù, $a$ là một vật của $\mathcal{A}$ và $F \colon \mathcal{A} \to \mathcal{V}$ là một $\mathcal{V}$-hàm tử. Ánh xạ $\theta \mapsto \theta_a^\flat \circ j_a$ là một song ánh từ các phép biến đổi $\mathcal{V}$-tự nhiên $\mathcal{A}(a, -) \Rightarrow F$ đến các cấu xạ $I \to F(a)$. Nghịch đảo của nó đưa $u$ đến phép biến đổi có $\theta_b^\flat = 1_{\mathcal{A}(a, b)} \cdot u \colon \mathcal{A}(a, b) \to F(b)$.
:::

::: proof
Một họ $\theta_b \colon I \to [\mathcal{A}(a, b), F(b)]$ là một họ $\theta_b^\flat \colon \mathcal{A}(a, b) \to F(b)$. Ta áp dụng $\flat$ vào @eq:enrc-natural và dùng @eq:enrc-flat-dot. Vậy $\theta$ là $\mathcal{V}$-tự nhiên khi và chỉ khi với mọi $f \colon X \to \mathcal{A}(b, c)$ và $g \colon Y \to \mathcal{A}(a, b)$, ta có
$$ \theta_c^\flat \circ (f \cdot g) = f \cdot (\theta_b^\flat \circ g) . $$ {#eq:enrc-equivariant}
Giả sử $\theta$ là $\mathcal{V}$-tự nhiên và đặt $u = \theta_a^\flat \circ j_a$. Khi $f$ là cấu xạ đồng nhất của $\mathcal{A}(a, c)$ và $g = j_a$, ta có $f \cdot j_a = f$, nên @eq:enrc-equivariant trở thành $\theta_c^\flat = 1_{\mathcal{A}(a, c)} \cdot u$. Vậy $u$ xác định $\theta$.

Ngược lại, cho $u \colon I \to F(a)$ là một cấu xạ bất kỳ và đặt $\theta_b^\flat = 1_{\mathcal{A}(a, b)} \cdot u$. Khi đó $\theta_b^\flat \circ g = g \cdot u$ với mỗi $g$, và @eq:enrc-equivariant là luật $(f \cdot g) \cdot u = f \cdot (g \cdot u)$ của @eq:enrc-action. Cấu xạ ứng với $\theta$ này là $\theta_a^\flat \circ j_a = j_a \cdot u = u$.
:::

Dạng yếu nói về các điểm $I \to F(a)$. Với $\mathcal{V} = [0, \infty]$, một điểm như thế là bất đẳng thức $0 \ge F(a)$, nên từ dạng yếu ta chỉ biết được có phải $F(a) = 0$ hay không. Bốn người bạn biết nhiều hơn.

## Dạng mạnh

Để có được vật $F(a)$ chứ không chỉ các điểm của nó, ta thay $I$ bằng một $X$ bất kỳ. Chứng minh vẫn như cũ, nhưng $X$ phải chuyển qua $\mathcal{A}(b, c)$, nên ta cần phép đối xứng.

::: theorem thm:enrc-strong-yoneda (Bổ đề Yoneda mạnh)
Cho $\mathcal{V}$ là một phạm trù monoidal đối xứng đóng, $\mathcal{A}$ là một $\mathcal{V}$-phạm trù, $a$ là một vật của $\mathcal{A}$ và $F \colon \mathcal{A} \to \mathcal{V}$ là một $\mathcal{V}$-hàm tử.

1. Với mỗi $X$ trong $\mathcal{V}$, ánh xạ $\theta \mapsto \theta_a^\flat \circ (1_X \otimes j_a)$ là một song ánh từ các phép biến đổi có hình dạng $X$ từ $\mathcal{A}(a, -)$ đến $F$ tới các cấu xạ $X \to F(a)$. Nó tự nhiên theo $X$.
2. Nếu $\mathcal{A}$ nhỏ và $\mathcal{V}$ có mọi giới hạn nhỏ, thì $\omega_a^\flat \circ (1 \otimes j_a)$ là một đẳng cấu của $\mathcal{V}$,
$$ [\mathcal{A}, \mathcal{V}](\mathcal{A}(a, -), F) \cong F(a) . $$ {#eq:enrc-yoneda}
:::

::: proof
Cho $\theta_b \colon X \to [\mathcal{A}(a, b), F(b)]$ là một họ, nên $\theta_b^\flat \colon X \otimes \mathcal{A}(a, b) \to F(b)$. Như trên, ta áp dụng $\flat$ vào @eq:enrc-family. Viết $B = \mathcal{A}(b, c)$ và $A = \mathcal{A}(a, b)$. Họ này là một phép biến đổi có hình dạng $X$ khi và chỉ khi
$$ \theta_c^\flat \circ (1_X \otimes M) = (1_B \cdot \theta_b^\flat) \circ (\sigma_{X, B} \otimes 1_A) \colon X \otimes B \otimes A \to F(c) . $$ {#eq:enrc-equivariant-shape}
Giả sử điều này đúng, và đặt $u = \theta_a^\flat \circ (1_X \otimes j_a)$. Khi $b = a$, ta hợp thành với $1_X \otimes 1_B \otimes j_a$. Ở vế trái, ta có $M \circ (1_B \otimes j_a) = 1_B$, và ta được
$$ \theta_c^\flat = (1_B \cdot u) \circ \sigma_{X, B} , \qquad B = \mathcal{A}(a, c) . $$ {#eq:enrc-yoneda-inverse}
Vậy $u$ xác định $\theta$. Ngược lại, cho trước $u \colon X \to F(a)$, ta định nghĩa $\theta$ bằng @eq:enrc-yoneda-inverse. Theo tính tự nhiên của $\sigma$, lục giác thứ nhất và @eq:enrc-action, ta có
$$ \begin{aligned} \theta_c^\flat \circ (1_X \otimes M) &= (M \cdot u) \circ \sigma_{X, B \otimes A} = (1_B \cdot (1_A \cdot u)) \circ (1_B \otimes \sigma_{X, A}) \circ (\sigma_{X, B} \otimes 1_A) \\ &= (1_B \cdot \theta_b^\flat) \circ (\sigma_{X, B} \otimes 1_A) , \end{aligned} $$
và đây là @eq:enrc-equivariant-shape. Cấu xạ ứng với $\theta$ này là $(1 \cdot u) \circ \sigma_{X, \mathcal{A}(a, a)} \circ (1_X \otimes j_a) = (j_a \cdot u) \circ \sigma_{X, I} = u$. Với $v \colon X' \to X$, họ $\theta_b \circ v$ được đưa đến $u \circ v$, nên song ánh là tự nhiên theo $X$.

Với phần 2, @prop:enrc-functor-category nói rằng $v \mapsto (\omega_b \circ v)_b$ là một song ánh tự nhiên từ $\mathcal{V}(X, [\mathcal{A}, \mathcal{V}](\mathcal{A}(a, -), F))$ đến các phép biến đổi có hình dạng $X$. Kết hợp với phần 1, ta thấy ánh xạ $v \mapsto \omega_a^\flat \circ (1 \otimes j_a) \circ v$ là một song ánh lên $\mathcal{V}(X, F(a))$ với mỗi $X$. Theo @cor:yon-iso, cấu xạ này là một đẳng cấu.
:::

Với $F = \mathcal{A}(b, -)$ và với $\mathcal{A}^{\mathrm{op}}$ thay cho $\mathcal{A}$ (@prop:enrc-opposite), đẳng cấu của phần 2 trở thành
$$ [\mathcal{A}^{\mathrm{op}}, \mathcal{V}](\mathcal{A}(-, a), \mathcal{A}(-, b)) \cong \mathcal{A}(a, b) . $$ {#eq:enrc-embedding}

## Khoảng cách đến mọi điểm

::: corollary cor:enrc-kuratowski (Bổ đề Yoneda cho các khoảng cách)
Cho $X$ là một không gian mêtric Lawvere.

1. Giả sử $g \colon X \to [0, \infty]$ thỏa $g(y) \le g(x) + d(x, y)$ với mọi $x$, $y$. Khi đó $g(a) = \sup_{x} (g(x) - d(a, x))^+$ với mỗi điểm $a$.
2. Với mọi điểm $x$ và $y$, ta có
$$ d(x, y) = \sup_{z \in X} \bigl( d(z, y) - d(z, x) \bigr)^+ , $$ {#eq:enrc-kuratowski}
và cận trên đúng đạt được tại $z = x$.
3. Ánh xạ $x \mapsto d(-, x)$ bảo toàn mọi khoảng cách, nếu giữa các hàm $f, f' \colon X \to [0, \infty]$ ta dùng khoảng cách $\sup_z (f'(z) - f(z))^+$. Với một không gian mêtric $X$, ta còn có $d(x, y) = \sup_z |d(z, y) - d(z, x)|$.
:::

::: proof
Phần 1 là @eq:enrc-yoneda với $\mathcal{V} = [0, \infty]$ và $F = g$. Theo @eq:enrc-sup, vế trái của @eq:enrc-yoneda là $\sup_x [d(a, x), g(x)]$, và @eq:enrc-hom cho công thức. Các vật đẳng cấu của $[0, \infty]$ thì bằng nhau. Phần 2 là @eq:enrc-embedding theo cùng cách đó. Tại $z = x$, số hạng là $(d(x, y) - 0)^+$. Phần 3 đọc phần 2 như một khoảng cách giữa các hàm. Trong một không gian mêtric, $|d(z, y) - d(z, x)|$ là số lớn hơn trong hai số $(d(z, y) - d(z, x))^+$ và $(d(z, x) - d(z, y))^+$, và cả hai cận trên đúng đều là $d(x, y)$.
:::

Bạn cũng có thể kiểm tra phần 2 bằng tay. Bất đẳng thức tam giác $d(z, y) \le d(z, x) + d(x, y)$ nói rằng không số hạng nào lớn hơn $d(x, y)$, kể cả khi một số khoảng cách là $\infty$. @fig:enrc-yoneda cho thấy các điểm dưới dạng các hàm.

::: figure fig:enrc-yoneda {fig=f14-enrc-yoneda width=0.95}
Các điểm $p = 0, 1, 4, 6$ của đường thẳng, mỗi điểm được biểu thị bằng hàm $z \mapsto d(z, p) = |z - p|$ của nó. Các đoạn thẳng đứng tại $z = 0$ và tại $z = 1$ cho thấy các hiệu $d(z, 6) - d(z, 1)$. Cả hai hiệu đều là $5$, khoảng cách từ $1$ đến $6$.
:::

::: example ex:enrc-four-points (Bốn người bạn)
Cho $X = \{0, 1, 4, 6\}$ với $|x - y|$ và lấy $x = 1$, $y = 6$. Các số hạng của @eq:enrc-kuratowski tại $z = 0, 1, 4, 6$ là $(6 - 1)^+ = 5$, $(5 - 0)^+ = 5$, $(2 - 3)^+ = 0$ và $(0 - 5)^+ = 0$. Cận trên đúng $5$ đạt được tại $z = 0$ và $z = 1$.
:::

Năm 1935, Kuratowski dùng các hàm $d(-, x)$ để đặt mỗi không gian mêtric bị chặn vào một không gian định chuẩn gồm các hàm với khoảng cách đều [@kuratowski1935].

::: check chk:enrc-yoneda
1. Phát biểu @thm:enrc-weak-yoneda cho các giá trị chân lý. Đó là mệnh đề nào về các tiền thứ tự?
2. Trong thị trấn, tính các số hạng của @eq:enrc-kuratowski với $x = c$ và $y = b$.
3. Bước nào trong chứng minh của @thm:enrc-strong-yoneda không thực hiện được nếu không có phép bện?
:::
