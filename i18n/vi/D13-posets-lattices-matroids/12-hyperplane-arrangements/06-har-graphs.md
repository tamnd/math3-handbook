---
title: "Đồ thị và cách tô màu"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/06-har-graphs.md
source_hash: "1c373ddf"
translator: agent
reviewed_by: ""
---

Một đồ thị cho một sắp xếp có một siêu phẳng ứng với mỗi cạnh. Các điểm không nằm trên siêu phẳng nào của nó là các cách tô màu của đồ thị, và đa thức đặc trưng của nó là đa thức sắc độ. Trong mục này, $\mathbb{K}$ là một trường, và các đồ thị là đơn: chúng không có khuyên và không có các cạnh song song.

::: definition def:har-graphical (Sắp xếp của đồ thị) {lean="none: Mathlib has `SimpleGraph` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $G$ là một đồ thị với tập đỉnh $[n]$ và tập cạnh $E$. **Sắp xếp của đồ thị** $G$ là sắp xếp
$$ \mathcal{A}_G = \bigl\{ \{ x \in \mathbb{K}^n : x_i = x_j \} : ij \in E \bigr\} $$
trong $\mathbb{K}^n$. **Sắp xếp bện** là $\mathcal{B}_n = \mathcal{A}_{K_n}$, gồm $\binom{n}{2}$ siêu phẳng $x_i = x_j$ với $1 \le i < j \le n$.
:::

Với một cạnh $ij$ có $i < j$, viết siêu phẳng dưới dạng $(u_j - u_i) \cdot x = 0$, trong đó $u_1, \dots, u_n$ là cơ sở chính tắc. Vectơ pháp tuyến $u_j - u_i$ của nó là vectơ $x_e$ của @eq:mtd-edge-vector cho cạnh $e = ij$ được định hướng từ $i$ đến $j$. Hai cạnh khác nhau có hai cặp đầu mút khác nhau. Các vectơ pháp tuyến của chúng có các tập phần tử khác không khác nhau, nên chúng không phải là bội của nhau, và chúng cho hai siêu phẳng khác nhau theo @lem:har-same-hyperplane. Vậy $\mathcal{A}_G$ có $\lvert E \rvert$ siêu phẳng. Chữ cái trong $\mathcal{B}_n$ không liên quan gì đến các tập con đã rút gọn $\mathcal{B}_p$ của @sec:har-finite-field.

::: proposition prop:har-graphical (Các sắp xếp của đồ thị) {lean="none: Mathlib has `SimpleGraph.Coloring` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $G$ là một đồ thị với tập đỉnh $[n]$ và $c$ thành phần liên thông. Khi đó $\mathcal{A}_G$ là sắp xếp tâm có hạng $n - c$, tập sắp thứ tự các giao của nó đẳng cấu với $L(M(G))$ và với dàn lát cắt $L_G$, và
$$ \chi(\mathcal{A}_G, t) = P(G, t) . $$ {#eq:har-graphical}
:::

::: proof
Mỗi siêu phẳng $x_i = x_j$ chứa $0$, nên $\mathcal{A}_G$ là sắp xếp tâm. Cho $M$ là matroid vectơ của các vectơ pháp tuyến, như trong @prop:har-geometric, phần 1. Đồng nhất mỗi siêu phẳng với cạnh của nó. Theo đoạn văn ở trên và @prop:mtd-graphs, một tập cạnh là độc lập trong $M$ khi và chỉ khi nó là một rừng. Vậy $M = M(G)$. Theo @prop:har-geometric, phần 1, $L(\mathcal{A}_G) \cong L(M(G))$, và @prop:glt-examples, phần 2, cho $L(M(G)) \cong L_G$. Hạng của $\mathcal{A}_G$ là hạng của $M(G)$, tức là $n - c$ theo @eq:mtd-graph-rank. Bây giờ @eq:har-matroid và @eq:glt-chromatic cho, với mỗi số nguyên $t \ge 0$,
$$ \chi(\mathcal{A}_G, t) = t^{n - (n - c)} \, \chi(M(G), t) = t^{c} \, \chi(M(G), t) = P(G, t) . $$
Hai vế là hai đa thức theo $t$ bằng nhau tại vô hạn giá trị, nên hai đa thức đó bằng nhau.
:::

Mệnh đề này đúng trên mọi trường. Trên $\mathbb{F}_p$ có một cách nhìn thứ hai. Cho $\mathcal{C}$ là một sắp xếp trong $\mathbb{F}_p^n$. Phần 3 của chứng minh của @thm:har-finite-field cũng áp dụng được khi thay $\mathcal{A}_p$ bằng $\mathcal{C}$, với @eq:har-whitney trên $\mathbb{F}_p$. Vậy số điểm không nằm trên siêu phẳng nào của $\mathcal{C}$ là $\chi(\mathcal{C}, p)$. Một điểm $x \in \mathbb{F}_p^n$ không nằm trên siêu phẳng nào của $\mathcal{A}_G$ khi và chỉ khi $x_i \neq x_j$ với mỗi cạnh $ij$. Đây là một cách tô màu đúng của $G$ dùng $p$ phần tử của $\mathbb{F}_p$ làm màu, trong đó đỉnh $i$ có màu $x_i$. Vậy số đếm là $P(G, p)$ với mọi số nguyên tố $p$, đúng như @eq:har-graphical nói.

Với sắp xếp bện, $L(\mathcal{B}_n) \cong L(M(K_n)) \cong \Pi_n$ theo @prop:glt-examples, phần 2. Một phần tử $y$ của $L(\mathcal{B}_n)$ tương ứng với phân hoạch của $[n]$ trong đó $i$ và $j$ nằm trong cùng một khối khi và chỉ khi $y$ là một tập con của siêu phẳng $x_i = x_j$. Vì $K_n$ liên thông, ta có
$$ \chi(\mathcal{B}_n, t) = P(K_n, t) = t (t - 1) (t - 2) \cdots (t - n + 1) . $$ {#eq:har-braid}
Một cách tô màu của $K_n$ cho $n$ đỉnh các màu khác nhau, nên đây cũng là một phép đếm trực tiếp.

Với $n \ge 1$, không gian con $W$ của @prop:har-essential là đường thẳng sinh bởi $(1, 1, \dots, 1)$, vì các vectơ $w$ của nó có $w_i = w_j$ với mọi $i$ và $j$. Vậy $\mathcal{B}_n$ có hạng $n - 1$, và nó không cốt yếu. Trên $\mathbb{R}$, không gian con $U = \{ x : x_1 + \dots + x_n = 0 \}$ có số chiều $n - 1$ và chỉ cắt $W$ tại $0$. Vậy ta có thể vẽ dạng cốt yếu của $\mathcal{B}_n$ trong $U$. Với $n = 3$, dạng này gồm ba đường thẳng đi qua một điểm của mặt phẳng $U$, tức là trường hợp 2 của @sec:har-opening. Theo @eq:har-essential, $\chi(\mathcal{B}_3, t) = t (t^2 - 3t + 2) = t (t - 1)(t - 2)$, đúng như @eq:har-braid nói.

@fig:har-braid cho thấy các sắp xếp bện với $n = 3$ và $n = 4$. Một điểm của $\mathbb{R}^n$ không nằm trên siêu phẳng nào của $\mathcal{B}_n$ có $n$ tọa độ khác nhau, và các tọa độ này được xếp theo một trong $n!$ thứ tự. Vậy $\mathcal{B}_n$ chia $\mathbb{R}^n$ thành $n!$ phần, và $(-1)^n \chi(\mathcal{B}_n, -1) = n(n-1) \cdots 1 = n!$.

::: figure fig:har-braid {fig=d13-har-braid width=0.85}
Bên trái: sắp xếp bện $\mathcal{B}_3$ được vẽ trong mặt phẳng $x_1 + x_2 + x_3 = 0$ của $\mathbb{R}^3$. Ba đường thẳng $x_i = x_j$ chia mặt phẳng thành $6$ phần, mỗi phần ứng với một thứ tự của $x_1, x_2, x_3$. Bên phải: với $n = 4$, không gian $U$ có số chiều $3$. Sáu mặt phẳng $x_i = x_j$ của $U$ cắt mặt cầu đơn vị của $U$ theo sáu đường tròn lớn, tức là các đường tròn có tâm $0$. Nửa phía sau của các đường tròn được vẽ bằng nét đứt.
:::

::: check chk:har-graphs

1. Tìm $\chi(\mathcal{A}_G, t)$ cho đường đi $G$ có các cạnh $12$ và $23$, và vẽ dạng cốt yếu của nó.
2. Cho $G$ không có cạnh nào. Khi đó $\mathcal{A}_G$ là gì, và $\chi(\mathcal{A}_G, t)$ là gì?
3. Có bao nhiêu điểm của $\mathbb{F}_5^4$ không nằm trên siêu phẳng nào của $\mathcal{B}_4$? Có bao nhiêu điểm như vậy của $\mathbb{F}_3^4$?
:::
