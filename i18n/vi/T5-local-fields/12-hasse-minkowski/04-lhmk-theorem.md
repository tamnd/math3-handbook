---
title: "Định lý"
source: content/T5-local-fields/12-hasse-minkowski/04-lhmk-theorem.md
source_hash: "e3cb154f"
translator: agent
reviewed_by: ""
---

::: theorem thm:lhmk-hasse-minkowski (Hasse và Minkowski) {lean="none: Mathlib không có định lý Hasse-Minkowski"}
Cho $Q$ là một dạng toàn phương $n \geq 1$ biến trên $\mathbb{Q}$. Tồn tại $x \in \mathbb{Q}^n$ với $x \neq 0$ và $Q(x) = 0$ khi và chỉ khi với mỗi chỗ $v$ của $\mathbb{Q}$, tồn tại $x_v \in \mathbb{Q}_v^n$ với $x_v \neq 0$ và $Q(x_v) = 0$.
:::

Đây là [[hasse-minkowski-theorem|định lý Hasse-Minkowski]] đầy đủ. T2 đã phát biểu nó và chứng minh trường hợp $n = 3$ (@thm:padl-hasse-minkowski). Định lý không đòi hỏi một hệ thức nào giữa các nghiệm địa phương $x_v$. Ta có thể tìm chúng lần lượt, từng nghiệm một.

::: proof
Một nghiệm trên $\mathbb{Q}$ là một nghiệm trên mỗi $\mathbb{Q}_v$. Đó là một chiều. Với chiều kia, giả sử $Q$ có nghiệm trên mỗi $\mathbb{Q}_v$.

*Kế hoạch.* Ta đi lên theo hạng. Hạng $2$ và $3$ là số học đã biết. Ở hạng $4$, ta tách $Q$ thành hai dạng hai biến và tìm một số hữu tỉ mà cả hai dạng đều biểu diễn. Mục trước cho một số có các ký hiệu đúng, và hạng $3$ cho thấy cả hai dạng biểu diễn số ấy. Từ hạng $5$ trở đi, ta lại tách ra một dạng hai biến và chọn một giá trị của nó. Giá trị này chỉ cần tốt tại hữu hạn chỗ, vì một dạng khả nghịch hạng $3$ có nghiệm.

*Rút gọn bài toán.* Theo @thm:form-orthogonal-basis, ta có thể lấy $Q = a_1x_1^2 + \dots + a_nx_n^2$ với $a_i \in \mathbb{Q}$. Nếu một $a_i$ nào đó bằng $0$ thì vectơ đơn vị thứ $i$ là một nghiệm trên $\mathbb{Q}$. Vậy giả sử mọi $a_i \neq 0$. Ta có thể nhân $Q$ với một phần tử của $\mathbb{Q}^\times$. Với $n = 1$, không có nghiệm địa phương nào, và ta không phải chứng minh gì.

*Hạng $2$.* Cho $Q = x_1^2 - ax_2^2$. Nghiệm trên $\mathbb{R}$ cho thấy $a > 0$, và nghiệm trên $\mathbb{Q}_p$ cho thấy $a$ là bình phương trong $\mathbb{Q}_p$. Vậy $v_p(a)$ chẵn với mỗi số nguyên tố $p$. Do đó $a = \prod_p p^{v_p(a)}$ là bình phương của một số hữu tỉ, và $Q$ có nghiệm.

*Hạng $3$.* Đây là @thm:padl-ternary. @sec:lhmk-computing cho một chứng minh thứ hai, và chứng minh đó còn tìm ra nghiệm.

*Các giá trị chung.* Ta sẽ dùng nhận xét sau hai lần. Cho $f$ và $g$ là các dạng không suy biến trên một trường, và giả sử $f \perp (-g)$ có một nghiệm $(y, z)$. Khi đó $f$ và $g$ cùng biểu diễn một số khác $0$. Điều này đúng nếu $f(y) = g(z) \neq 0$. Nếu $f(y) = g(z) = 0$ thì $y \neq 0$ hoặc $z \neq 0$. Vậy một trong hai dạng là đẳng hướng. Theo @prop:lqfm-isotropic, dạng đó biểu diễn mọi số, kể cả các giá trị của dạng kia.

*Hạng $4$.* Ta viết $Q = \langle a, b, -c, -d \rangle$. Cho $v$ là một chỗ. Theo nhận xét trên, có $x_v \in \mathbb{Q}_v^\times$ mà cả $\langle a, b \rangle$ và $\langle c, d \rangle$ đều biểu diễn trên $\mathbb{Q}_v$. Theo @lem:lqfm-binary-values, ta có
$$ (x_v, -ab)_v = (a, b)_v \quad \text{và} \quad (x_v, -cd)_v = (c, d)_v . $$ {#eq:lhmk-common-value}
Bổ đề này được phát biểu cho các trường địa phương, nhưng chứng minh của nó chỉ dùng tính nhân của ký hiệu. Vậy nó cũng đúng với $\mathbb{R}$.

Ta dùng @thm:lhmk-given-symbols với hai số $-ab$ và $-cd$ và với các dấu $(a, b)_v$ và $(c, d)_v$. Điều kiện 1 và 2 đúng theo công thức tích, và điều kiện 3 là @eq:lhmk-common-value. Vậy có $x \in \mathbb{Q}^\times$ với
$$ (x, -ab)_v = (a, b)_v \quad \text{và} \quad (x, -cd)_v = (c, d)_v \quad \text{với mọi } v . $$
Cũng theo bổ đề ấy, $\langle a, b \rangle$ biểu diễn $x$ trên mỗi $\mathbb{Q}_v$. Vậy dạng $\langle a, b, -x \rangle$ có nghiệm trên mỗi $\mathbb{Q}_v$. Nó có hạng $3$, và ta đã biết định lý cho hạng này. Vậy nó có nghiệm trên $\mathbb{Q}$, và theo @cor:lqfm-represents, $\langle a, b \rangle$ biểu diễn $x$ trên $\mathbb{Q}$. Tương tự, $\langle c, d \rangle$ biểu diễn $x$ trên $\mathbb{Q}$. Từ $au_1^2 + bu_2^2 = x = cu_3^2 + du_4^2$, ta được nghiệm $(u_1, u_2, u_3, u_4)$ của $Q$. Vectơ này khác $0$, vì $x \neq 0$.

*Hạng $n \geq 5$.* Ta dùng quy nạp và giả sử định lý đúng với hạng $n - 1$. Ta viết $Q = h \perp (-g)$ với
$$ h = \langle a_1, a_2 \rangle , \qquad g = \langle -a_3, \dots, -a_n \rangle . $$
Hạng của $g$ là $n - 2 \geq 3$. Gọi $S$ là tập hữu hạn gồm các chỗ $\infty$, $2$ và mọi số nguyên tố $p$ với $v_p(a_i) \neq 0$ với một $i \geq 3$ nào đó.

Cho $v \in S$. Theo nhận xét về các giá trị chung, có $c_v \in \mathbb{Q}_v^\times$ mà cả $h$ và $g$ đều biểu diễn: $h(y_v) = c_v = g(z_v)$ với $y_v \in \mathbb{Q}_v^2$. Ánh xạ đa thức $h$ liên tục, và lớp $c_v\mathbb{Q}_v^{\times 2}$ mở. Vậy $h(y) \in c_v\mathbb{Q}_v^{\times 2}$ với mọi $y$ đủ gần $y_v$. Áp dụng xấp xỉ yếu cho hai tọa độ, ta được một $y \in \mathbb{Q}^2$ gần $y_v$ với mọi $v \in S$. Đặt $c = h(y)$. Khi đó
$$ c \in c_v\mathbb{Q}_v^{\times 2} \quad \text{với mọi } v \in S . $$ {#eq:lhmk-choice}

Bây giờ ta xét dạng $Q_1 = \langle c \rangle \perp (-g)$ hạng $n - 1$. Ta chứng tỏ rằng nó có nghiệm trên mỗi $\mathbb{Q}_v$.

- Với $v \in S$, dạng $g$ biểu diễn $c_v$, nên theo @eq:lhmk-choice nó biểu diễn $c$. Vậy $Q_1$ có nghiệm.
- Với $v \notin S$, dạng $g$ là một dạng khả nghịch có hạng ít nhất là $3$, và $v$ là một số nguyên tố lẻ. Theo @prop:lqfm-unimodular, $g$ có nghiệm, nên $Q_1$ cũng có nghiệm.

Theo giả thiết quy nạp, $Q_1$ có nghiệm trên $\mathbb{Q}$. Vậy có $t \in \mathbb{Q}$ và $z \in \mathbb{Q}^{n - 2}$, không đồng thời bằng $0$, với $ct^2 = g(z)$. Khi đó $h(ty) = t^2c = g(z)$, và $(ty, z)$ là một nghiệm của $Q$. Vectơ này khác $0$: nếu $z = 0$ thì $t \neq 0$, và $y \neq 0$ vì $h(y) = c \neq 0$.
:::

@fig:lhmk-common-value cho thấy bước ở hạng $4$, và @fig:lhmk-induction cho thấy bước từ hạng $n - 1$ đến hạng $n$.

::: figure fig:lhmk-common-value {fig=t5-lhmk-common-value width=0.95}
Các dạng $x^2 + 3y^2$ và $5z^2 + 7w^2$. Tại mỗi chỗ, mỗi lớp bình phương có một ô. Một ô được tô là một lớp mà dạng biểu diễn. Khung đậm đánh dấu lớp của $3$. Tại mọi chỗ, số $3$ nằm trong một lớp mà cả hai dạng đều biểu diễn. Với $p \neq 2, 3, 5, 7$, cả hai dạng biểu diễn mọi phần tử khả nghịch, nên $3$ không gây khó khăn ở đó.
:::

::: example ex:lhmk-rank-four (Một giá trị chung)
Cho $Q = x^2 + 3y^2 - 5z^2 - 7w^2$. Ta tìm một số hữu tỉ $c$ với
$$ (c, -3)_v = (1, 3)_v = 1 \quad \text{và} \quad (c, -35)_v = (5, 7)_v \quad \text{với mọi } v . $$
Các dấu $(5, 7)_v$ là $-1$ với $v = 5$ và $v = 7$, và là $1$ tại các chỗ khác. Ta thử $c = 3$. Vì luôn có $(3, -3)_v = 1$, điều kiện thứ nhất đúng. Với điều kiện thứ hai, ta tính $(3, -35)_5 = \left(\frac35\right) = -1$, $(3, -35)_7 = \left(\frac37\right) = -1$, $(3, -35)_3 = \left(\frac{-35}3\right) = \left(\frac13\right) = 1$ và $(3, -35)_2 = (-1)^{e(3)e(-35)} = 1$, vì $-35 \equiv 5 \pmod 8$. Vậy $c = 3$ đúng tại mọi chỗ.

Bây giờ cả hai dạng phải biểu diễn $3$ trên $\mathbb{Q}$, và do đó cả $12 = 4 \cdot 3$. Ta tìm được $12 = 3^2 + 3 \cdot 1^2$ và $12 = 5 \cdot 1^2 + 7 \cdot 1^2$. Điều này cho nghiệm $(3, 1, 1, 1)$ của $Q$.
:::

::: figure fig:lhmk-induction {fig=t5-lhmk-induction width=0.95}
Bước từ hạng $n - 1$ đến hạng $n$. Phần hai biến $h$ được thay bằng một giá trị $c$ của nó. Trong tập hữu hạn $S$, số $c$ được chọn sao cho $g$ biểu diễn nó. Tại mọi chỗ khác, $g$ có nghiệm, và mọi $c$ đều dùng được.
:::

::: example ex:lhmk-rank-five (Một giá trị cho mọi chỗ)
Cho $Q = x_1^2 + x_2^2 + x_3^2 - 7x_4^2 - 15x_5^2$. Ta viết nó thành $h \perp (-g)$ với $h = \langle -7, -15 \rangle$ và $g = \langle -1, -1, -1 \rangle$. Ở đây $S = \{\infty, 2\}$. Ta cần một giá trị $c = -(7s^2 + 15t^2)$ sao cho $-c$ là tổng của ba bình phương trong $\mathbb{R}$ và trong $\mathbb{Q}_2$. Giá trị $7$ xấu tại $2$, và $15$ cũng vậy. Nhưng $7 + 15 = 22$ thì tốt: $22 = 2 \cdot 11$ có định giá lẻ, nên nó không phải là $-1$ nhân với một bình phương trong $\mathbb{Q}_2$. Thật vậy, $22 = 9 + 9 + 4$, và $(3, 3, 2, 1, 1)$ là một nghiệm.

Theo @ex:lhmk-one-bad-place, dạng không có $x_5$ thì không có nghiệm tại $2$. Chỉ cần thêm một biến là đủ.
:::

::: pitfall pit:lhmk-one-variable-more (Định lý chỉ nói về nghiệm)
Định lý nói về các phương trình thuần nhất và về một nghiệm. Nó không nói rằng một hệ hai phương trình bậc hai có nghiệm nếu hệ có nghiệm tại mỗi chỗ. Nói chung, điều này sai. Phương trình của @sec:lhmk-failure cho một ví dụ, vì nó cũng chính là hệ $2y^2 = u^2 - 17w^2$, $uw = t^2$. Định lý cũng không nói gì về các nghiệm trong $\mathbb{Z}$ của $Q(x) = a$. Khi đó điều kiện tại mỗi số nguyên tố là một điều kiện trong $\mathbb{Z}_p$, và @sec:lhmk-integral cho thấy tất cả các điều kiện này gộp lại vẫn chưa đủ.
:::

::: check chk:lhmk-theorem
1. Chứng minh cho hạng $4$ dùng định lý Dirichlet ở đâu? Chứng minh cho hạng $5$ có dùng định lý này không?
2. Tìm một số mà cả $\langle 1, 1 \rangle$ và $\langle 3, 7 \rangle$ đều biểu diễn trên $\mathbb{Q}$, hoặc chứng tỏ rằng không có số nào như vậy.
3. Vì sao lập luận cho hạng $5$ không dùng được cho hạng $4$? Hãy xét các chỗ nằm ngoài $S$.
:::
