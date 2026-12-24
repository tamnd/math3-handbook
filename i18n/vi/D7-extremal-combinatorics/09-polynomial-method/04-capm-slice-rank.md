---
title: "Hạng lát"
source: content/D7-extremal-combinatorics/09-polynomial-method/04-capm-slice-rank.md
source_hash: "f30a8501"
translator: agent
reviewed_by: ""
---

## Từ hai biến đến ba biến

Một hàm hai biến $M(x, y)$ trên các tập hữu hạn $A$ và $B$ là một ma trận. Ma trận này có hạng không vượt quá $r$ khi và chỉ khi nó là tổng của $r$ tích $u(x) \, g(y)$. Từ đó ta có một cách để chặn số phần tử của một tập. Nếu $M$ là một ma trận đường chéo có các hàng và các cột ứng với các phần tử của $A$ và không có số 0 nào trên đường chéo, thì $M$ có hạng $\lvert A \rvert$. Nếu ta cũng viết được $M$ thành tổng của ít tích, thì $A$ nhỏ.

Với các đường thẳng trong $\mathbb{F}_3^n$, ta có ba điểm chứ không phải hai, nên ta cần một khái niệm hạng cho các hàm ba biến. Trong mỗi tích, ta chỉ tách riêng một biến.

::: definition def:capm-slice-rank (Hạng lát)
Cho $A$, $B$ và $C$ là các tập hữu hạn, và cho $F$ là một trường. Một *lát* (slice) là một hàm trên $A \times B \times C$ với giá trị trong $F$ có một trong ba dạng
$$ u(x) \, g(y, z) , \qquad u(y) \, g(x, z) , \qquad u(z) \, g(x, y) . $$
**Hạng lát** (slice rank) của một hàm $T : A \times B \times C \to F$ là số $r \ge 0$ nhỏ nhất sao cho $T$ là tổng của $r$ lát. Hàm bằng 0 tại mọi điểm có hạng lát 0, vì nó là tổng rỗng.
:::

@fig:capm-slice-rank cho thấy các tầng của ba dạng này.

::: figure fig:capm-slice-rank {fig=d7-capm-slice-rank width=1}
Một hàm trên $A \times B \times C$ với $\lvert A \rvert = \lvert B \rvert = \lvert C \rvert = 3$ được vẽ thành một hình lập phương gồm 27 số. Trong một lát dạng thứ nhất, ba tầng có $x$ không đổi là các bội của cùng một bảng $g(y, z)$. Dạng thứ hai và dạng thứ ba có các tầng như vậy theo $y$ và theo $z$.
:::

Hạng lát không vượt quá $\lvert A \rvert$, vì
$$ T(x, y, z) = \sum_{a \in A} \delta_a(x) \, T(a, y, z) , $$ {#eq:capm-trivial-slices}
trong đó $\delta_a(x)$ bằng 1 với $x = a$ và bằng 0 với các $x$ khác. Tương tự, hạng lát không vượt quá $\lvert B \rvert$ và không vượt quá $\lvert C \rvert$. Nếu ta thu hẹp $T$ về các tập nhỏ hơn $A' \subseteq A$, $B' \subseteq B$, $C' \subseteq C$, thì mỗi lát vẫn là một lát. Vậy hạng lát không tăng.

::: example ex:capm-exactly-one (Một hàm có hạng lát 2)
Cho $T(x, y, z)$ trên $\{0, 1\}^3$ bằng 1 nếu đúng một trong ba số $x, y, z$ bằng 1, và bằng 0 nếu không. Hạng lát không vượt quá 2, vì các tập có hai phần tử. Hạng lát khác 0. Giả sử hạng lát bằng 1, chẳng hạn $T(x, y, z) = u(x) \, g(y, z)$. Khi đó $T(1, 0, 0) = 1$ cho $u(1) \ne 0$, và $T(0, 1, 0) = 1$ cho $g(1, 0) \ne 0$. Vậy $T(1, 1, 0) = u(1) \, g(1, 0) \ne 0$. Nhưng $T(1, 1, 0) = 0$. Hàm này đối xứng, nên hai dạng còn lại cũng không thể xảy ra vì cùng lý do. Hạng lát là 2.
:::

::: pitfall pit:capm-tensor-rank (Hạng lát không phải là số các tích của ba hàm)
Cho $\lvert A \rvert = m$, và cho $T(x, y, z)$ trên $A \times A \times A$ bằng 1 với $y = z$ và bằng 0 nếu không. Hàm này không phụ thuộc vào $x$, nên nó là một lát $1 \cdot g(y, z)$ và có hạng lát 1. Nhưng nếu $T$ là tổng của $r$ tích $u(x) \, v(y) \, w(z)$, thì ta cố định $x$ và được ma trận đơn vị viết thành tổng của $r$ tích $v(y) \, w(z)$. Vậy $r \ge m$. Một lát có thể chứa một hàm hai biến tùy ý.
:::

## Các hàm đường chéo

Một ma trận đường chéo không có số 0 trên đường chéo thì có hạng đầy đủ. Với hạng lát, điều tương tự cũng đúng, nhưng chứng minh cần thêm một bước. Ta viết $F^A$ cho không gian vectơ gồm mọi hàm $A \to F$. *Giá* của $v \in F^A$ là tập mọi $x \in A$ với $v(x) \ne 0$.

::: lemma lem:capm-support (Một vectơ có giá lớn)
Cho $A$ là một tập hữu hạn, và cho $V$ là một không gian con của $F^A$ có số chiều $d$. Khi đó $V$ chứa một vectơ mà giá có ít nhất $d$ phần tử.
:::

::: proof
Lấy $v \in V$ là một vectơ mà giá $S$ có nhiều phần tử nhất có thể, và giả sử $\lvert S \rvert < d$. Ánh xạ tuyến tính $V \to F^S$ thu hẹp mỗi hàm về $S$ không đơn ánh, vì $\dim F^S = \lvert S \rvert < d$. Vậy có một $w \ne 0$ trong $V$ sao cho $w(x) = 0$ với mọi $x \in S$. Vectơ $v + w$ bằng $v$ trên $S$ và bằng $w$ ngoài $S$. Vậy giá của vectơ này chứa mọi phần tử của $S$ và ít nhất một phần tử nữa. Điều đó mâu thuẫn với cách chọn $v$.
:::

::: lemma lem:capm-diagonal (Hàm đường chéo có hạng lát đầy đủ)
Cho $A$ là một tập hữu hạn, $F$ là một trường, và $T : A \times A \times A \to F$ là một hàm với
$$ T(x, y, z) \ne 0 \iff x = y = z . $$
Khi đó hạng lát của $T$ là $\lvert A \rvert$.
:::

Kế hoạch như sau: ta lấy tổng theo $x$ với các trọng số làm mất mọi lát dạng thứ nhất. Khi đó còn lại một ma trận theo $y$ và $z$. Ma trận này là ma trận đường chéo, và các trọng số được chọn sao cho nhiều phần tử trên đường chéo của nó khác 0.

::: proof
Theo @eq:capm-trivial-slices, hạng lát không vượt quá $\lvert A \rvert$. Giả sử hạng lát nhỏ hơn. Khi đó
$$ T(x, y, z) = \sum_{i=1}^{a} u_i(x) \, f_i(y, z) + \sum_{j=1}^{b} v_j(y) \, g_j(x, z) + \sum_{k=1}^{c} w_k(z) \, h_k(x, y) $$
với $a + b + c < \lvert A \rvert$. Gọi $V$ là không gian gồm mọi $\lambda \in F^A$ thỏa mãn $\sum_{x \in A} \lambda(x) \, u_i(x) = 0$ với $i = 1, \dots, a$. Đây là $a$ phương trình tuyến tính, nên $\dim V \ge \lvert A \rvert - a$. Theo @lem:capm-support, có một $\lambda \in V$ mà giá có ít nhất $\lvert A \rvert - a$ phần tử.

Xét ma trận $M(y, z) = \sum_{x \in A} \lambda(x) \, T(x, y, z)$. Với $y \ne z$, mọi số hạng đều bằng 0. Với $y = z$, chỉ còn lại số hạng có $x = y$, nên $M(y, y) = \lambda(y) \, T(y, y, y)$. Giá trị này khác 0 đúng với các $y$ thuộc giá của $\lambda$. Vậy $M$ là một ma trận đường chéo có hạng ít nhất là $\lvert A \rvert - a$.

Mặt khác, ta thay $T$ bằng tổng ở trên. Nhóm thứ nhất cho 0, vì $\lambda \in V$. Vậy
$$ M(y, z) = \sum_{j=1}^{b} v_j(y) \Big( \sum_{x \in A} \lambda(x) \, g_j(x, z) \Big) + \sum_{k=1}^{c} w_k(z) \Big( \sum_{x \in A} \lambda(x) \, h_k(x, y) \Big) . $$
Đây là tổng của $b + c$ tích của một hàm theo $y$ và một hàm theo $z$, nên $M$ có hạng không vượt quá $b + c$. Do đó $\lvert A \rvert - a \le b + c$, mâu thuẫn.
:::

Bổ đề này biến một cận của hạng lát thành một cận của số phần tử của một tập. Ta cần một hàm $T$ trên $\mathbb{F}_3^n$ mà thu hẹp của nó về mỗi tập mũ $A$ khác 0 đúng trên đường chéo, và là tổng của ít lát. Mục tiếp theo tìm một hàm như vậy. T. Tao đưa chứng minh về dạng đối xứng này trong một bài viết trên blog vào tháng 5 năm 2016 [@tao2016slice].

::: check chk:capm-slice-rank
1. Cho $T(x, y, z) = 1$ với mọi $x, y, z$ trong một tập hữu hạn khác rỗng $A$. Hạng lát của hàm này là bao nhiêu?
2. Cho $V \subseteq \mathbb{R}^3$ là mặt phẳng gồm mọi $(v_1, v_2, v_3)$ với $v_1 + v_2 + v_3 = 0$. Những giá nào xuất hiện trong $V$? Không gian $V$ có chứa một vectơ với nhiều hơn $\dim V$ tọa độ khác 0 không?
3. Chứng minh của @lem:capm-diagonal dùng $T(x, x, x) \ne 0$ ở chỗ nào, và dùng việc $T$ bằng 0 ngoài đường chéo ở chỗ nào?
:::
