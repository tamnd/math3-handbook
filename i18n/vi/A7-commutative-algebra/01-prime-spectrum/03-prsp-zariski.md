---
title: "Tôpô Zariski"
source: content/A7-commutative-algebra/01-prime-spectrum/03-prsp-zariski.md
source_hash: "262450f0"
translator: agent
reviewed_by: ""
---

Trên đường thẳng $\mathbb{C}$, tập không điểm của các đa thức là các tập hữu hạn và toàn bộ đường thẳng. Trên $\operatorname{Spec} A$, tập không điểm của các phần tử đóng vai trò tương tự. Chúng tạo thành các tập đóng của một tôpô, và ta chỉ cần vài từ ngữ về tôpô.

Một tôpô trên một tập $X$ là một cách chọn các tập con của $X$, gọi là tập đóng, tuân theo ba quy tắc. Các tập $\emptyset$ và $X$ là đóng. Mọi giao của các tập đóng, với số lượng bất kỳ, là đóng. Hợp của hai tập đóng là đóng. Phần bù của các tập đóng là các tập mở. Bao đóng của một tập con $Y$ là giao của mọi tập đóng chứa $Y$, tức là tập đóng nhỏ nhất chứa $Y$. Một tập con $Y$ là trù mật khi bao đóng của nó là $X$. Một ánh xạ $g : X \to X'$ giữa hai không gian như vậy là liên tục khi nghịch ảnh ngược của mọi tập đóng là đóng. Một tập con $Y$ của $X$ có tôpô riêng của nó, với các tập đóng là các tập $Y \cap F$ với $F$ đóng trong $X$. Mục 1.8 nối các từ ngữ này với G1.

Với một tập con $S$ của một vành $A$, đặt
$$ V(S) = \{ \mathfrak{p} \in \operatorname{Spec} A : S \subseteq \mathfrak{p} \} , $$ {#eq:prsp-zero-set}
là tập các điểm mà tại đó mọi phần tử của $S$ triệt tiêu. Nếu $I$ là iđêan sinh bởi $S$, thì $V(S) = V(I)$, vì một iđêan nguyên tố chứa $S$ đúng khi nó chứa $I$. Và $V(I) = V(\operatorname{rad}(I))$, vì một iđêan nguyên tố chứa $I$ thì chứa mọi $f$ với $f^n \in I$.

::: proposition prop:prsp-closed-sets (Các quy tắc cho các tập V(I))
Cho $A$ là một vành.

1. $V(0) = \operatorname{Spec} A$ và $V(1) = \emptyset$.
2. Với mọi họ iđêan $(I_j)_{j \in J}$, $V\bigl(\sum_j I_j\bigr) = \bigcap_j V(I_j)$.
3. Với hai iđêan $I$ và $I'$, $V(II') = V(I \cap I') = V(I) \cup V(I')$.
4. Nếu $I \subseteq I'$, thì $V(I') \subseteq V(I)$.
:::

::: lean prop:prsp-closed-sets
:::

Chứng minh là @exr:prsp-closed-sets. Quy tắc 3 là quy tắc cần đến tính nguyên tố: nếu $\mathfrak{p}$ chứa $II'$ nhưng không chứa $I$, lấy $a \in I$ với $a \notin \mathfrak{p}$. Khi đó $ab \in \mathfrak{p}$ với mọi $b \in I'$, nên $I' \subseteq \mathfrak{p}$.

::: definition def:prsp-zariski (Tôpô Zariski)
Ta gọi **tôpô Zariski** trên $\operatorname{Spec} A$ là tôpô có các tập đóng là các tập $V(I)$ với các iđêan $I$ của $A$.
:::

::: lean def:prsp-zariski
:::

Các quy tắc 1 đến 3 của @prop:prsp-closed-sets nói rằng các tập này thỏa mãn ba quy tắc của một tôpô. Từ nay, $\operatorname{Spec} A$ là tập các iđêan nguyên tố cùng với tôpô này.

::: example ex:prsp-spec-z-closed (Các tập đóng của $\operatorname{Spec}\mathbb{Z}$)
Mọi iđêan của $\mathbb{Z}$ có dạng $(n)$ với một $n \ge 0$ nào đó. Với $n \ge 1$, $V(n)$ là tập hữu hạn các iđêan nguyên tố $(p)$ với $p$ chia hết $n$, và $V(1) = \emptyset$. Còn $V(0)$ là toàn bộ không gian. Vậy các tập đóng của $\operatorname{Spec}\mathbb{Z}$ là toàn bộ không gian và các tập hữu hạn gồm các iđêan nguyên tố khác không. Điểm $(0)$ không nằm trong tập đóng nào ngoài toàn bộ không gian, nên mọi tập mở khác rỗng đều chứa nó. Đó là lý do trong @fig:prsp-spec-z điểm $(0)$ được vẽ trải ra trên cả đường. Điều tương tự đúng với $\operatorname{Spec}\mathbb{C}[x]$ cùng các tập hữu hạn gồm các điểm $(x - a)$.
:::

## Các tập mở cơ bản

Phần bù của $V(f)$ là tập các điểm mà tại đó $f$ không triệt tiêu,
$$ D(f) = \{ \mathfrak{p} \in \operatorname{Spec} A : f \notin \mathfrak{p} \} . $$ {#eq:prsp-basic-open}
Các tập này là mở, và mọi tập mở là một hợp của chúng: theo quy tắc 2, phần bù của $V(I)$ là hợp của các $D(f)$ với $f \in I$. Vì một iđêan nguyên tố chứa $fg$ đúng khi nó chứa $f$ hoặc $g$,
$$ D(f) \cap D(g) = D(fg) . $$ {#eq:prsp-basic-meet}
Vậy các tập $D(f)$ tạo thành một cơ sở của tôpô, đóng với các giao hữu hạn. Ta gọi chúng là các tập mở cơ bản. Hai trong số chúng dễ nhận ra. Theo @thm:prsp-nilradical, $D(f) = \emptyset$ đúng khi $f$ lũy linh. Và $D(f) = \operatorname{Spec} A$ đúng khi $f$ không nằm trong iđêan tối đại nào, tức là khi $f$ khả nghịch (A4, @cor:rquo-nonunit-maximal).

Mặt phẳng thực cho thấy một phần của $\operatorname{Spec}\mathbb{R}[x, y]$, đó là các iđêan tối đại $(x - a, y - b)$ với $(a, b) \in \mathbb{R}^2$. @fig:prsp-closed-sets và @fig:prsp-basic-open vẽ các tập đóng và các tập mở cơ bản trên phần này. Mục 1.5 cảnh báo việc đọc quá nhiều từ những hình như vậy.

::: figure fig:prsp-closed-sets {fig=a7-prsp-closed-sets width=0.95}
Ba tập đóng của $\operatorname{Spec}\mathbb{R}[x, y]$, được vẽ qua các điểm thực của chúng, với $f = x^2 + y^2 - 1$ và $g = x - y$. Trái: $V(fg) = V(f) \cup V(g)$, đường tròn và đường thẳng. Giữa: $V(f, g) = V(f) \cap V(g)$, hai điểm $\pm(1/\sqrt{2}, 1/\sqrt{2})$. Phải: $V(f^2) = V(f)$, lại là đường tròn.
:::

::: figure fig:prsp-basic-open {fig=a7-prsp-basic-open width=0.9}
Các tập mở cơ bản của $\operatorname{Spec}\mathbb{R}[x, y]$, được vẽ qua các điểm thực của chúng, với $f = x^2 + y^2 - 1$. Trái: $D(f)$, mặt phẳng bỏ đi đường tròn. Phải: $D(xf) = D(x) \cap D(f)$, tập này còn mất thêm đường thẳng $x = 0$.
:::

Toàn bộ không gian có một tính chất hữu hạn mà các tập compact của $\mathbb{R}^n$ cũng có.

::: proposition prop:prsp-quasi-compact (Phổ là tựa compact)
Mọi phủ mở của $\operatorname{Spec} A$ đều có một phủ con hữu hạn.
:::

::: proof
Trước hết cho phủ gồm các tập mở cơ bản, $\operatorname{Spec} A = \bigcup_{j \in J} D(f_j)$. Khi đó $\bigcap_j V(f_j) = \emptyset$, và theo quy tắc 2 đây là $V(I)$ với iđêan $I$ do các $f_j$ sinh ra. Một iđêan thực sự nằm trong một iđêan tối đại (A4, @prop:rquo-maximal-exists), vốn là một điểm của $V(I)$. Vậy $I = A$, và
$$ 1 = a_1 f_{j_1} + \dots + a_n f_{j_n} $$
với các $a_i \in A$ và $j_1, \dots, j_n \in J$ nào đó. Khi đó các $f_{j_i}$ sinh ra $A$, nên $V(f_{j_1}) \cap \dots \cap V(f_{j_n}) = \emptyset$, và các tập $D(f_{j_1}), \dots, D(f_{j_n})$ phủ $\operatorname{Spec} A$.

Bây giờ cho $(U_j)$ là một phủ mở bất kỳ. Mỗi $U_j$ là một hợp của các tập mở cơ bản, và tất cả các tập cơ bản này gộp lại phủ $\operatorname{Spec} A$. Theo phần đầu, hữu hạn trong số chúng phủ được nó. Mỗi tập ấy nằm trong một $U_j$ nào đó, và hữu hạn các $U_j$ này phủ $\operatorname{Spec} A$.
:::

::: lean prop:prsp-quasi-compact
:::

Ta nói $\operatorname{Spec} A$ là tựa compact, vì nhiều sách dành từ compact cho các không gian Hausdorff (Mục 1.8). Mỗi tập mở cơ bản $D(f)$ cũng tựa compact (@exr:prsp-basic-open).

## Ánh xạ giữa các phổ

Một đồng cấu vành cho một ánh xạ giữa các phổ theo chiều ngược lại.

::: proposition prop:prsp-functorial (Một đồng cấu vành cho một ánh xạ liên tục)
Cho $\varphi : A \to B$ là một đồng cấu vành, và với $\mathfrak{q} \in \operatorname{Spec} B$ đặt $\varphi^*(\mathfrak{q}) = \varphi^{-1}(\mathfrak{q})$.

1. Ánh xạ $\varphi^* : \operatorname{Spec} B \to \operatorname{Spec} A$ là liên tục. Với mọi iđêan $I$ và mọi $f \in A$,
$$ (\varphi^*)^{-1}(V(I)) = V(\varphi(I)B) , \qquad (\varphi^*)^{-1}(D(f)) = D(\varphi(f)) . $$
2. Với một iđêan $I$ của $A$ và ánh xạ thương $\pi : A \to A/I$, ánh xạ $\pi^*$ là một phép đồng phôi từ $\operatorname{Spec}(A/I)$ lên tập đóng $V(I)$ của $\operatorname{Spec} A$, với tôpô của một tập con.
:::

::: proof
Nghịch ảnh ngược của một iđêan nguyên tố là nguyên tố (A4, @exr:rquo-preimage-prime), nên $\varphi^*$ là một ánh xạ giữa các phổ. Với một iđêan nguyên tố $\mathfrak{q}$ của $B$, $I \subseteq \varphi^{-1}(\mathfrak{q})$ đúng khi $\varphi(I) \subseteq \mathfrak{q}$. Vì $\mathfrak{q}$ là một iđêan, điều này xảy ra đúng khi iđêan $\varphi(I)B$ nằm trong $\mathfrak{q}$. Đó là đẳng thức thứ nhất. Đẳng thức thứ hai suy ra, vì $f \notin \varphi^{-1}(\mathfrak{q})$ đúng khi $\varphi(f) \notin \mathfrak{q}$. Nghịch ảnh ngược của mọi tập đóng là đóng, nên $\varphi^*$ liên tục.

Với phần 2, chứng minh của @cor:prsp-radical-primes cho thấy $\mathfrak{q} \mapsto \pi^{-1}(\mathfrak{q})$ là một song ánh từ $\operatorname{Spec}(A/I)$ lên $V(I)$. Nó liên tục theo phần 1. Theo định lý tương ứng, một tập đóng của $\operatorname{Spec}(A/I)$ có dạng $V(J/I)$ với một iđêan $J \supseteq I$. Ảnh của nó là tập các iđêan nguyên tố chứa $J$, tức là $V(J) = V(I) \cap V(J)$. Vậy song ánh này biến các tập đóng thành các tập đóng của $V(I)$, và nó là một phép đồng phôi.
:::

::: lean prop:prsp-functorial
:::

Ngoài $\mathbb{Z} \to \mathbb{Q}$ ở Mục 1.1, sau đây là hai ánh xạ giữa các phổ.

- Ánh xạ thương $\mathbb{Z} \to \mathbb{Z}/12$ đồng nhất $\operatorname{Spec}\mathbb{Z}/12$ với tập đóng $V(12) = \{(2), (3)\}$ của $\operatorname{Spec}\mathbb{Z}$.
- Phép nhúng $\mathbb{Z} \to \mathbb{Z}[x]$ gửi một iđêan nguyên tố $P$ đến $P \cap \mathbb{Z}$. Vì $(p)$ là tối đại, $P \cap \mathbb{Z} = (p)$ đúng khi $P \in V(p)$. Vậy thớ trên $(p)$ là $V(p)$, mà phần 2 đồng nhất với $\operatorname{Spec}\mathbb{F}_p[x]$. Đây là đường thẳng đứng của @fig:prsp-opening.

::: check chk:prsp-zariski
1. Tìm $V(x^2 - 1)$ trong $\operatorname{Spec}\mathbb{C}[x]$, và viết $D(x^2 - 1)$ thành phần bù của một tập hữu hạn.
2. Trong $\operatorname{Spec}\mathbb{Z}$, $\{(0)\}$ có mở không? Tập các iđêan nguyên tố khác không có mở không?
3. Chứng minh rằng $D(f) = D(f^2)$ với mọi $f \in A$.
4. Tìm ảnh qua $\operatorname{Spec}\mathbb{Z}[x] \to \operatorname{Spec}\mathbb{Z}$ của điểm $(5, x - 2)$, và của $(x^2 + 1)$.
:::
