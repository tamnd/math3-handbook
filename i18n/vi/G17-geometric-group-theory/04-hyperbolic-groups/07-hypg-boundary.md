---
title: "Biên"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/07-hypg-boundary.md
source_hash: "07590928"
translator: agent
reviewed_by: ""
---

Trong mô hình đĩa, mỗi bán kính từ $0$ kết thúc tại một điểm của đường tròn đơn vị, và đường tròn này không thuộc $\mathbb{H}^2$. Mỗi không gian hyperbolic đều có một biên như vậy. Trong mục này, $X$ là một không gian mêtric riêng và $\delta$-hyperbolic, chẳng hạn đồ thị Cayley của một nhóm hyperbolic.

Hai tia trắc địa $c, c'$ trong $X$ được gọi là tương đương nếu các khoảng cách $d(c(t), c'(t))$, $t \geq 0$, bị chặn.

::: definition def:hypg-boundary (Biên)
**Biên Gromov** $\partial X$ là tập các lớp tương đương của các tia trắc địa trong $X$. Với một nhóm hyperbolic $G$, $\partial G$ là biên của đồ thị Cayley của nó.
:::

::: lemma lem:hypg-rays (Các tia và các lớp)
1. Cho $c, c'$ là hai tia, và giả sử $c(t)$ cách ảnh của $c'$ không quá $K$ với mọi $t \geq 0$. Khi đó $d(c(t), c'(t)) \leq 2K + d(c(0), c'(0))$ với mọi $t$, nên $c$ và $c'$ tương đương.
2. Cho $c$ là một tia và $o \in X$. Khi đó có một tia từ $o$ tương đương với $c$, mà mỗi điểm của nó cách $c$ không quá $\delta + d(o, c(0)) + 1$.
3. Nếu $c$ và $c'$ tương đương và $c(0) = c'(0)$, thì $d(c(t), c'(t)) \leq 4\delta$ với mọi $t$.
:::

::: proof
1. Giả sử $d(c(t), c'(s)) \leq K$. Khi đó $|s - t| \leq K + d(c(0), c'(0))$, và $d(c(t), c'(t)) \leq K + |s - t|$.

2. Cho $c_n$ là một đường trắc địa từ $o$ đến $c(n)$. Trong tam giác $o, c(0), c(n)$, mỗi điểm của $c_n$ cách $c$ không quá $\delta + d(o, c(0))$. Theo @lem:hypg-limit, một dãy con của dãy $c_n$ hội tụ đến một tia từ $o$. Bây giờ hãy dùng phần 1.

3. Với $o = c(0)$, ta có $(c(n) \mid c'(n))_o = n - \frac12 d(c(n), c'(n)) \to \infty$. Hãy dùng phần 2 của @lem:hypg-product.
:::

## Tôpô

Cố định một điểm $o \in X$. Cho $\mathcal{R}_o$ là tập mọi tia từ $o$ với mêtric $\sum_{n \geq 1} 2^{-n} \min\bigl( 1, \max_{t \leq n} d(c(t), c'(t)) \bigr)$. Sự hội tụ trong mêtric này là sự hội tụ đều trên các tập compact, và theo @lem:hypg-limit, tập này là compact. Theo phần 2 của bổ đề vừa rồi, ánh xạ $\pi \colon \mathcal{R}_o \to \partial X$ đưa mỗi tia đến lớp của nó là toàn ánh. Ta cho $\partial X$ tôpô thương.

::: proposition prop:hypg-boundary-compact (Biên là compact và khả mêtric)
1. Với tôpô này, $\partial X$ là compact và khả mêtric.
2. Cho $c_n$ và $c$ là các tia từ $o$ trong các lớp $\xi_n$ và $\xi$. Khi đó $\xi_n \to \xi$ khi và chỉ khi có một số $K$ sao cho với mỗi $t \geq 0$, ta có $d(c_n(t), c(t)) \leq K$ với mọi $n$ đủ lớn.
:::

::: proof
1. Vì là ảnh của một không gian compact, $\partial X$ là compact. Cho $E$ là tập mọi cặp tia tương đương trong $\mathcal{R}_o \times \mathcal{R}_o$. Theo phần 3 của @lem:hypg-rays, tập này được cho bởi điều kiện $d(c(t), c'(t)) \leq 4\delta$ với mọi $t$. Vậy $E$ đóng và compact.

Ánh xạ $\pi$ là ánh xạ đóng. Nếu $F \subseteq \mathcal{R}_o$ là tập đóng, thì $\pi^{-1}(\pi(F))$ là hình chiếu của tập compact $E \cap (F \times \mathcal{R}_o)$, nên nó đóng. Do đó với mỗi tập mở $U \subseteq \mathcal{R}_o$, tập $U^* = \{ \xi : \pi^{-1}(\xi) \subseteq U \}$ là mở, vì phần bù của nó là $\pi(\mathcal{R}_o \setminus U)$.

Hai lớp khác nhau là hai tập compact rời nhau trong $\mathcal{R}_o$, nên chúng có các lân cận mở rời nhau $U_1$ và $U_2$. Khi đó $U_1^*$ và $U_2^*$ tách hai điểm của $\partial X$. Vậy $\partial X$ là một không gian Hausdorff compact, do đó chính quy. Cho $\mathcal{B}$ là một cơ sở đếm được của $\mathcal{R}_o$. Các tập $U^*$, với $U$ là hợp của hữu hạn phần tử của $\mathcal{B}$, là một cơ sở đếm được của $\partial X$. Để thấy điều này, cho $W$ là một lân cận mở của $\xi$. Hữu hạn phần tử của $\mathcal{B}$ nằm trong $\pi^{-1}(W)$ phủ tập compact $\pi^{-1}(\xi)$. Với hợp $U$ của chúng, ta có $\xi \in U^* \subseteq W$. Theo @thm:metz-urysohn, $\partial X$ là khả mêtric.

2. Giả sử $\xi_n \to \xi$ và điều kiện không đúng với $K = 4\delta + 1$. Khi đó có một số $t$ và một dãy con với $d(c_n(t), c(t)) > 4\delta + 1$, và một dãy con của dãy này hội tụ đến một tia $c'$. Vì $\pi$ liên tục, lớp của $c'$ là $\xi$, nhưng $d(c'(t), c(t)) \geq 4\delta + 1$. Điều này mâu thuẫn với @lem:hypg-rays. Bây giờ giả sử điều kiện đúng. Mỗi dãy con của dãy $c_n$ có một dãy con hội tụ đến một tia $c'$. Khi đó $d(c'(t), c(t)) \leq K$ với mọi $t$, nên $c'$ thuộc lớp $\xi$, và $\xi_n \to \xi$ dọc theo dãy con đó. Vậy $\xi_n \to \xi$.
:::

::: theorem thm:hypg-boundary-map (Tựa đẳng cự và biên)
Cho $f \colon X \to Y$ là một tựa đẳng cự giữa hai không gian trắc địa riêng và hyperbolic. Với mỗi tia $c$ trong $X$, có một tia trong $Y$ có khoảng cách bị chặn đến $f \circ c$, và lớp của nó chỉ phụ thuộc vào lớp của $c$. Ánh xạ $\partial f \colon \partial X \to \partial Y$ thu được theo cách này là một phép đồng phôi, với mọi cách chọn các điểm gốc trong $X$ và $Y$. Nói riêng, tôpô của $\partial X$ không phụ thuộc vào $o$.
:::

::: proof
Cho $o \in X$ và $o' \in Y$ là các điểm gốc. Với một tia $c$ từ $o$, ánh xạ $f \circ c$ là một đường tựa trắc địa. Theo @cor:hypg-rays, có một tia từ $f(o)$ ở gần nó, và theo @lem:hypg-rays, có một tia như vậy từ $o'$. Vậy có một hằng số $K_1$ không phụ thuộc vào $c$, và một tia $c^f$ từ $o'$, sao cho mỗi điểm của $c^f$ cách một điểm của $f \circ c$ không quá $K_1$, và ngược lại. Nếu $c_1$ và $c_2$ tương đương, thì $f \circ c_1$ và $f \circ c_2$ có khoảng cách bị chặn, nên $c_1^f$ và $c_2^f$ tương đương theo phần 1 của @lem:hypg-rays. Vậy $\partial f$ được định nghĩa tốt, và nó không phụ thuộc vào cách chọn $c^f$.

*Tính liên tục.* Cho $\xi_n \to \xi$ với các tia $c_n, c$ từ $o$, và cho $K$ như trong @prop:hypg-boundary-compact. Cho $s \geq 0$. Khi đó $c^f(s)$ cách một điểm $f(c(t))$ nào đó không quá $K_1$. Với mọi $n$ đủ lớn, điểm này cách $f(c_n(t))$ không quá $LK + C$, và điểm sau cách một điểm $c^f_n(s')$ nào đó không quá $K_1$. Vậy $d(c^f(s), c^f_n(s')) \leq K_2 = 2K_1 + LK + C$. Cả hai tia đều bắt đầu tại $o'$, nên $|s - s'| \leq K_2$ và $d(c^f(s), c_n^f(s)) \leq 2K_2$. Cũng theo mệnh đề đó, $\partial f(\xi_n) \to \partial f(\xi)$.

*Ánh xạ ngược.* Theo định nghĩa, $\partial(f' \circ f) = \partial f' \circ \partial f$, và $\partial f$ là ánh xạ đồng nhất nếu $f \colon X \to X$ có khoảng cách bị chặn đến ánh xạ đồng nhất. Vậy một tựa nghịch đảo của $f$ cho một ánh xạ ngược liên tục của $\partial f$. Với $f = \mathrm{id}_X$ và hai điểm gốc, ta được khẳng định cuối cùng.
:::

Vậy $\partial G$ không phụ thuộc vào tập phần tử sinh hữu hạn, và hai nhóm hyperbolic tựa đẳng cự với nhau có các biên đồng phôi. Bằng phép nhân bên trái, $G$ tác động lên $\partial G$ bởi các phép đồng phôi.

## Hai biên

::: example ex:hypg-boundaries (Đường tròn và tập Cantor)
1. *Mặt phẳng hyperbolic.* Trong mô hình đĩa, các tia từ $0$ là các bán kính. Theo @eq:qiso-cosine, hai bán kính với góc $\gamma \neq 0$ thỏa mãn $\cosh d(c(t), c'(t)) = 1 + \sinh^2 t \, (1 - \cos\gamma)$, và đại lượng này không bị chặn. Vậy hướng cho một song ánh từ đường tròn $S^1$ đến $\partial\mathbb{H}^2$. Song ánh này liên tục, nên nó là một phép đồng phôi (@thm:tcpt-homeomorphism). Theo @thm:qiso-octagon, $\partial\pi_1(M_g) \cong S^1$ với $g \geq 2$.
2. *Các nhóm tự do.* Cho $F_n$ là nhóm tự do hạng $n \geq 2$. Các tia từ $1$ trong cây là các từ rút gọn vô hạn, và theo phần 3 của @lem:hypg-rays với $\delta = 0$, hai tia khác nhau không tương đương. Hai từ ở gần nhau nếu chúng có một phần đầu chung dài. Với $n = 2$, ta mã hóa bốn chữ cái đầu có thể có bằng $00, 01, 10, 11$, và ba chữ cái tiếp theo có thể có bằng $0, 10, 11$. Mỗi dãy trong $\{0, 1\}^{\mathbb{N}}$ có thể giải mã theo đúng một cách. Đây là một song ánh liên tục giữa hai không gian Hausdorff compact. Vậy $\partial F_2 \cong \{0, 1\}^{\mathbb{N}}$, và đây là tập Cantor (@thm:tych-cantor-cube, @fig:hypg-boundary). Với $n > 2$, hãy dùng các mã $0, 10, 110, \dots, 1 \cdots 10, 1 \cdots 11$ với số lượng thích hợp.
:::

::: figure fig:hypg-boundary {fig=g17-hypg-boundary width=1.0}
(a) Cây Cayley của $F_2$. Một tia từ $1$ kết thúc tại một điểm của biên. (b) Các phần của biên ứng với các từ có $1$, $2$, $3$ và $4$ chữ cái, được vẽ như các khoảng. Các điểm còn lại với mọi số chữ cái tạo thành một tập Cantor.
:::

::: corollary cor:hypg-surface-not-free (Các nhóm mặt không phải là tự do ảo)
Với $g \geq 2$, nhóm $\pi_1(M_g)$ không có nhóm con tự do nào có chỉ số hữu hạn.
:::

::: proof
Giả sử $F$ là một nhóm con như vậy. Nó hữu hạn sinh và tựa đẳng cự với $\pi_1(M_g)$ (@prop:qiso-first), nên nó có hạng hữu hạn $n$, và $\partial F$ đồng phôi với một đường tròn. Nhưng $\partial F$ không có điểm nào khi $n = 0$ và có hai điểm khi $n = 1$. Khi $n \geq 2$, nó là một tập Cantor, và tập này không liên thông.
:::

::: check chk:hypg-boundary
1. Biên của một không gian bị chặn là gì, và biên của $\mathbb{Z} \times \mathbb{Z}/2$ là gì?
2. Trong $\mathbb{R}^2$, xét các tia từ $0$, và đồng nhất hai tia có khoảng cách bị chặn. Tập này là gì? Đường xoắn ốc của @prop:qiso-spiral là một đường tựa trắc địa. Khẳng định nào của @cor:hypg-rays không đúng với nó?
3. Các từ vô hạn $ababab\cdots$ và $abbbbb\cdots$ cách nhau bao xa tại thời điểm $t$?
:::
