---
title: "Đa thức đặc trưng"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/04-glt-characteristic.md
source_hash: "eff97031"
translator: agent
reviewed_by: ""
---

Hàm Möbius của một dàn hình học, lấy tổng theo từng hạng, cho một đa thức. Với dàn của một đồ thị, đa thức này đếm các cách tô màu. Mục này định nghĩa đa thức đó và chứng minh hai công thức cho nó: một tổng theo các phẳng và một tổng theo mọi tập con.

## Định nghĩa

Trong một dàn hữu hạn $L$, ta viết tắt $\mu(x) = \mu(\hat{0}, x)$, trong đó $\mu$ là [[mobius-function-poset|hàm Möbius]] của D2 (@def:mob-mobius).

::: definition def:glt-characteristic (Đa thức đặc trưng và các số Whitney) {lean="none: Mathlib has `IncidenceAlgebra.mu`, but no characteristic polynomial of a lattice; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $L$ là một dàn hình học có hạng $r$ với hàm hạng $\rho$. **Các số Whitney của dàn** $L$ là các số sau, với $0 \le k \le r$:
$$ W_k = \lvert \{ x \in L : \rho(x) = k \} \rvert , \qquad w_k = \sum_{\rho(x) = k} \mu(x) . $$
Các số $W_k$ là các số Whitney loại hai, và các số $w_k$ là các số Whitney loại một. *Đa thức đặc trưng* của $L$ là
$$ \chi(L, t) = \sum_{x \in L} \mu(x) \, t^{r - \rho(x)} = \sum_{k=0}^{r} w_k \, t^{r-k} . $$ {#eq:glt-characteristic}
**Đa thức đặc trưng của matroid** $M$ là $\chi(M, t) = \chi(L(M), t)$ nếu $M$ không có phần tử khuyên, và $\chi(M, t) = 0$ nếu $M$ có một phần tử khuyên.
:::

Đa thức $\chi(L, t)$ có bậc $r$ và hệ số cao nhất $w_0 = \mu(\hat{0}) = 1$. Mỗi nguyên tử $a$ có $\mu(a) = -1$, nên $w_1 = -W_1$. Với $r \ge 1$, giá trị tại $t = 1$ là $\sum_x \mu(\hat{0}, x) = 0$ theo @eq:mob-recursion. Theo @thm:mfl-sign, phần 3, $(-1)^{\rho(x)} \mu(x) > 0$ với mọi $x$, nên các hệ số đổi dấu xen kẽ: $(-1)^k w_k > 0$ với $0 \le k \le r$. Ta viết $\lvert w_k \rvert = (-1)^k w_k$.

::: example ex:glt-fano-char (Matroid Fano)
Trong dàn $L(F_7)$ của @fig:glt-fano, mỗi điểm có $\mu = -1$. Mỗi đường thẳng phủ ba điểm, nên giá trị của nó là $-(1 - 3) = 2$. Với $E$, hệ thức truy hồi cho $\mu(E) = -(1 - 7 + 7 \cdot 2) = -8$. Do đó các số Whitney là $W = (1, 7, 7, 1)$ và $w = (1, -7, 14, -8)$, và
$$ \chi(F_7, t) = t^3 - 7 t^2 + 14 t - 8 = (t - 1)(t - 2)(t - 4) . $$ {#eq:glt-fano-char}
Với dàn lát cắt của chu trình độ dài 4, các giá trị trong @fig:glt-bond cho $w = (1, -4, 6, -3)$ và $\chi(M(C_4), t) = t^3 - 4t^2 + 6t - 3$.
:::

Các nghiệm $1, 2, 4$ của @eq:glt-fano-char là các số nguyên. Với $M(K_4)$, các nghiệm là $1, 2, 3$, theo @eq:glt-k4-poly và @prop:glt-chromatic ở dưới. @sec:glt-modular-flats giải thích các nghiệm này.

## Một tổng theo mọi tập con

::: proposition prop:glt-subsets (Tổng theo các tập con) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $M$ là một matroid có hạng $r$ trên một tập hữu hạn $E$, với hàm hạng $r$. Khi đó
$$ \chi(M, t) = \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \, t^{r - r(A)} . $$ {#eq:glt-subsets}
:::

::: proof
Kế hoạch: nhóm các tập con theo bao đóng của chúng, và chỉ ra rằng phép đếm có dấu các tập có bao đóng $F$ cho kết quả $\mu(F)$.

Nếu $M$ có một phần tử khuyên $\ell$, thì $A \mapsto A \mathbin{\triangle} \{\ell\}$ ghép các tập con của $E$ thành từng cặp. Hai tập trong một cặp có cùng hạng, vì $\ell \in \operatorname{cl}(\emptyset)$, và số phần tử của chúng khác tính chẵn lẻ. Vậy tổng bằng $0$, tức là bằng $\chi(M, t)$.

Bây giờ cho $M$ không có phần tử khuyên, khi đó $\hat{0} = \emptyset$. Với một phẳng $F$, đặt
$$ g(F) = \sum_{A \subseteq E, \ \operatorname{cl}(A) = F} (-1)^{\lvert A \rvert} . $$
Với một phẳng $G$, một tập $A$ có $\operatorname{cl}(A) \subseteq G$ khi và chỉ khi $A \subseteq G$. Vậy
$$ \sum_{F \le G} g(F) = \sum_{A \subseteq G} (-1)^{\lvert A \rvert} , $$
và tổng này bằng $1$ với $G = \emptyset$ và bằng $0$ với $G \neq \emptyset$. Đây là các phương trình của @eq:mob-recursion cho $\mu(\hat{0}, \cdot)$, và chúng xác định các giá trị theo từng hạng một. Vậy $g(F) = \mu(F)$ với mọi phẳng $F$. Mỗi tập $A$ có $r(A) = r(\operatorname{cl}(A))$, nên
$$ \sum_{A \subseteq E} (-1)^{\lvert A \rvert} t^{r - r(A)} = \sum_{F} g(F) \, t^{r - r(F)} = \chi(M, t) . $$
:::

Với một matroid không có phần tử khuyên, chứng minh trên cho $\mu(F) = \sum_{\operatorname{cl}(A) = F} (-1)^{\lvert A \rvert}$. Với một matroid đơn, điều này gần với @thm:mfl-crosscut, định lý lấy tổng theo các tập nguyên tử có hội $F$. Ở đây các tập $A$ có $\operatorname{cl}(A) = F$ chính là các tập nguyên tử đó.

## Các cách tô màu

D3 dùng [[chromatic-polynomial|đa thức sắc độ]] $P(G, t)$ để đếm các cách tô màu đúng của một đồ thị $G$ bằng $t$ màu (@def:vcol-chromatic-polynomial). Với một đa đồ thị, một cách tô màu là đúng khi hai đầu mút của mỗi cạnh có màu khác nhau. Vậy một đa đồ thị có khuyên không có cách tô màu đúng nào, và các cạnh song song được tính như một cạnh.

::: proposition prop:glt-chromatic (Các cách tô màu và dàn các phẳng) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $G$ là một đa đồ thị có $n$ đỉnh và $c$ thành phần liên thông. Khi đó với mọi số nguyên $t \ge 0$,
$$ P(G, t) = t^{c} \, \chi(M(G), t) . $$ {#eq:glt-chromatic}
:::

::: proof
Với một tập cạnh $A$, một ánh xạ $h$ từ tập đỉnh vào $\{1, \dots, t\}$ là hằng trên mỗi thành phần liên thông của $(V, A)$ khi và chỉ khi $h(u) = h(v)$ với mọi cạnh $uv \in A$. Có $t^{c(A)}$ ánh xạ như vậy. Với một ánh xạ $h$, cho $B(h)$ là tập gồm các cạnh có hai đầu mút nhận cùng một màu; khi đó $h$ là cách tô màu đúng khi và chỉ khi $B(h) = \emptyset$. Ánh xạ $h$ được đếm trong $t^{c(A)}$ khi và chỉ khi $A \subseteq B(h)$, và $\sum_{A \subseteq B(h)} (-1)^{\lvert A \rvert}$ bằng $1$ khi $B(h) = \emptyset$ và bằng $0$ trong các trường hợp còn lại. Vậy
$$ P(G, t) = \sum_{A \subseteq E} (-1)^{\lvert A \rvert} \, t^{c(A)} . $$
Theo @eq:mtd-graph-rank, $c(A) = n - r(A)$, và $r(M(G)) = n - c$. Vậy $t^{c(A)} = t^{c} \, t^{r(M(G)) - r(A)}$, và @prop:glt-subsets cho kết quả.
:::

Hai vế của @eq:glt-chromatic là các đa thức theo $t$ bằng nhau tại mọi số nguyên $t \ge 0$, nên chúng bằng nhau như các đa thức. Nếu $G$ có khuyên, thì cả hai vế đều bằng $0$. Với $K_n$, phép đếm các cách tô màu cho $P(K_n, t) = t(t - 1) \cdots (t - n + 1)$: các đỉnh nhận các màu khác nhau, được chọn lần lượt từng đỉnh một. Theo @prop:glt-examples, phần 2, điều này cho
$$ \chi(\Pi_n, t) = (t - 1)(t - 2) \cdots (t - n + 1) . $$ {#eq:glt-partition-char}
Số hạng tự do là $\mu(\hat{0}, \hat{1}) = (-1)^{n-1} (n - 1)!$, như trong @thm:mob-partition-lattice. Với $C_4$, mệnh đề này cho $P(C_4, t) = t^4 - 4t^3 + 6t^2 - 3t$, như trong @ex:vcol-four-cycle. Các chương trình trong `examples/D13/flats` kiểm tra @eq:glt-chromatic cho mọi đồ thị có nhiều nhất năm đỉnh, cho một số đa đồ thị, và cho $K_6$.

## Phép xóa và phép co

D3 chứng minh @thm:vcol-deletion-contraction cho các đồ thị đơn: $P(G, t) = P(G - e, t) - P(G / e, t)$ với mọi cạnh $e$. Chứng minh đó đếm các cách tô màu, và nó đúng nguyên văn cho một đa đồ thị nếu $G / e$ giữ lại mọi cạnh khác $e$. Khi đó một cạnh song song với $e$ trở thành một khuyên của $G / e$. Cho $e$ là một cạnh không phải là khuyên, sao cho việc bỏ $e$ đi không làm tăng số thành phần liên thông. Khi đó $G$, $G - e$ và $G / e$ đều có $c$ thành phần liên thông, và phép chia cho $t^c$ cho
$$ \chi(M(G), t) = \chi(M(G - e), t) - \chi(M(G / e), t) . $$ {#eq:glt-deletion-contraction}
Chẳng hạn, $C_4 - e$ là một đường đi có ba cạnh, với $\chi = (t - 1)^3$, và $C_4 / e$ là một tam giác, với $\chi = (t - 1)(t - 2)$. Hiệu của chúng lại là $t^3 - 4t^2 + 6t - 3$. Chương 10 định nghĩa phép xóa và phép co cho mọi matroid.

::: check chk:glt-characteristic

1. Chỉ ra rằng $\chi(B_n, t) = (t - 1)^n$.
2. Dùng @prop:glt-subsets để tìm $\chi(M, t)$ cho matroid $U_{1,2}$ gồm hai phần tử song song. So sánh với dàn các phẳng.
3. Tìm $\chi(M(T), t)$ cho một cây $T$ có $m$ cạnh.
:::
