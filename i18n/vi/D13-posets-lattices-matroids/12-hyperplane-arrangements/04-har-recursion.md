---
title: "Tổng Whitney và hệ thức truy hồi"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/04-har-recursion.md
source_hash: "62cdbc26"
translator: agent
reviewed_by: ""
---

Khó tính trực tiếp hàm Möbius trong @def:har-characteristic. Mục này viết $\chi(\mathcal{A}, t)$ thành một tổng theo các tập con của $\mathcal{A}$, và từ tổng này rút ra một hệ thức truy hồi mỗi lần bỏ đi một siêu phẳng.

## Tổng Whitney

::: proposition prop:har-whitney (Tổng Whitney) {lean="none: Mathlib has `IncidenceAlgebra.mu` and `Finset.powerset` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$. Khi đó
$$ \chi(\mathcal{A}, t) = \sum_{\mathcal{B} \subseteq \mathcal{A}, \ \mathcal{B} \text{ tâm}} (-1)^{\lvert \mathcal{B} \rvert} \, t^{\dim \bigcap \mathcal{B}} = \sum_{\mathcal{B} \subseteq \mathcal{A}, \ \mathcal{B} \text{ tâm}} (-1)^{\lvert \mathcal{B} \rvert} \, t^{n - \operatorname{rank} \mathcal{B}} . $$ {#eq:har-whitney}
:::

::: proof
Hai tổng bằng nhau theo từng hạng tử, theo @eq:har-dim. Với $x \in L(\mathcal{A})$, đặt
$$ f(x) = \sum_{\mathcal{B} \subseteq \mathcal{A}, \ \bigcap \mathcal{B} = x} (-1)^{\lvert \mathcal{B} \rvert} . $$
Mỗi tập con tâm $\mathcal{B}$ có $\bigcap \mathcal{B} \in L(\mathcal{A})$, nên tổng thứ nhất của @eq:har-whitney là $\sum_{x} f(x) \, t^{\dim x}$. Ta chỉ ra rằng $f(x) = \mu(x)$.

Cố định $x \in L(\mathcal{A})$. Một tập $\mathcal{B}$ có $\bigcap \mathcal{B} \le x$, tức là $x \subseteq \bigcap \mathcal{B}$, khi và chỉ khi $\mathcal{B} \subseteq \mathcal{A}_x$. Vậy
$$ \sum_{y \le x} f(y) = \sum_{\mathcal{B} \subseteq \mathcal{A}_x} (-1)^{\lvert \mathcal{B} \rvert} = (1 - 1)^{\lvert \mathcal{A}_x \rvert} . $$
Tổng này bằng $1$ nếu $\mathcal{A}_x = \emptyset$ và bằng $0$ trong trường hợp còn lại. Không có siêu phẳng nào chứa $\mathbb{K}^n$, nên $\mathcal{A}_{\hat{0}} = \emptyset$. Nếu $x \neq \hat{0}$, thì $x = \bigcap \mathcal{B}$ với $\mathcal{B} \neq \emptyset$, và $\mathcal{B} \subseteq \mathcal{A}_x$. Do đó $f(\hat{0}) = 1$ và $f(x) = -\sum_{y < x} f(y)$ với $x > \hat{0}$. Đây là hệ thức truy hồi @eq:mob-recursion cho $\mu(\hat{0}, x)$, nên $f(x) = \mu(x)$, theo quy nạp theo số phần tử của $[\hat{0}, x]$.
:::

::: example ex:har-general-lines (Các đường thẳng ở vị trí tổng quát)
Cho $\mathcal{A}$ gồm $m$ đường thẳng ở vị trí tổng quát trong $\mathbb{K}^2$. Các tập con tâm là các tập có nhiều nhất hai đường thẳng, và một tập $\mathcal{B}$ với $\lvert \mathcal{B} \rvert \le 2$ có hạng $\lvert \mathcal{B} \rvert$. Theo @eq:har-whitney, ta có
$$ \chi(\mathcal{A}, t) = t^2 - m t + \binom{m}{2} . $$
Với $m = 3$, đa thức này là $t^2 - 3t + 3$, như trong trường hợp 1 của @sec:har-opening.
:::

## Xóa và hạn chế

Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$ với $n \ge 1$, và cho $H \in \mathcal{A}$. *Phép xóa* cho $\mathcal{A}' = \mathcal{A} \setminus \{H\}$, một sắp xếp trong $\mathbb{K}^n$. Để biến các siêu phẳng nằm trong $H$ thành một sắp xếp trong $\mathbb{K}^{n-1}$, chọn $p \in H$ và một cơ sở $w_1, \dots, w_{n-1}$ của không gian null $D$ của $a_H$, rồi đặt $\psi(y) = p + y_1 w_1 + \dots + y_{n-1} w_{n-1}$. Theo @thm:solution-structure, $\psi$ là một song ánh từ $\mathbb{K}^{n-1}$ lên $H$. Vì $y \mapsto \sum y_i w_i$ là một song ánh tuyến tính lên $D$, ánh xạ $\psi$ biến các không gian con afin của $\mathbb{K}^{n-1}$ thành các không gian con afin của $\mathbb{K}^n$ nằm trong $H$, và giữ nguyên số chiều.

Cho $K \in \mathcal{A}'$ với $K \cap H \neq \emptyset$. Khi đó
$$ \psi^{-1}(K \cap H) = \{ y \in \mathbb{K}^{n-1} : c_K \cdot y = b_K - a_K \cdot p \}, \qquad c_K = (a_K \cdot w_1, \dots, a_K \cdot w_{n-1}) . $$
Theo @lem:har-same-hyperplane, $K \cap H$ có số chiều $n - 2$, nên $c_K \neq 0$, và $\psi^{-1}(K \cap H)$ là một siêu phẳng của $\mathbb{K}^{n-1}$.

::: definition def:har-deletion-restriction (Xóa và hạn chế) {lean="none: Mathlib has `AffineSubspace` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Phép **xóa và hạn chế** của $\mathcal{A}$ tại $H \in \mathcal{A}$ cho hai sắp xếp: sắp xếp $\mathcal{A}' = \mathcal{A} \setminus \{H\}$ trong $\mathbb{K}^n$, và sắp xếp trong $\mathbb{K}^{n-1}$ sau đây:
$$ \mathcal{A}'' = \{ \psi^{-1}(K \cap H) : K \in \mathcal{A}', \ K \cap H \neq \emptyset \} . $$
Ta gọi $(\mathcal{A}, \mathcal{A}', \mathcal{A}'')$ là *bộ ba* của $\mathcal{A}$ tại $H$.
:::

Sắp xếp hạn chế $\mathcal{A}''$ là một tập hợp. Các siêu phẳng $K$ song song với $H$ không cho gì, và các siêu phẳng $K$ khác nhau có thể cho cùng một phần tử của $\mathcal{A}''$. Nếu chọn $p$ và cơ sở theo cách khác, thì $\psi$ thay đổi bởi một song ánh afin của $\mathbb{K}^{n-1}$. Khi đó $L(\mathcal{A}'')$ được thay bằng một tập sắp thứ tự đẳng cấu với nó và có cùng các số chiều, nên $\chi(\mathcal{A}'', t)$ không đổi. Với một sắp xếp tâm, $L(\mathcal{A}')$ và $L(\mathcal{A}'')$ đẳng cấu với các dàn các phẳng của hai matroid thu được khi xóa và khi co $H$ trong matroid của các vectơ pháp tuyến; Chương 10 định nghĩa hai phép này.

::: theorem thm:har-recursion (Xóa và hạn chế) {lean="none: Mathlib has `Finset.sum_powerset_insert` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$ với $n \ge 1$, và cho $H \in \mathcal{A}$. Khi đó
$$ \chi(\mathcal{A}, t) = \chi(\mathcal{A}', t) - \chi(\mathcal{A}'', t) . $$ {#eq:har-recursion}
:::

::: proof
Chia tổng @eq:har-whitney của $\mathcal{A}$ thành hai phần, tùy theo $H \in \mathcal{B}$ hay không. Các tập con tâm $\mathcal{B}$ với $H \notin \mathcal{B}$ là các tập con tâm của $\mathcal{A}'$, và chúng cho $\chi(\mathcal{A}', t)$.

Bây giờ cho $\mathcal{B} = \{H\} \cup \mathcal{B}_0$ với $\mathcal{B}_0 \subseteq \mathcal{A}'$. Khi đó $\bigcap \mathcal{B} = \bigcap_{K \in \mathcal{B}_0} (K \cap H)$, và giao này là $H$ khi $\mathcal{B}_0 = \emptyset$. Gọi $\mathcal{A}'_H$ là tập các $K \in \mathcal{A}'$ có $K \cap H \neq \emptyset$, và đặt $\pi(K) = \psi^{-1}(K \cap H)$ với $K \in \mathcal{A}'_H$. Khi đó $\mathcal{B}$ là tập con tâm khi và chỉ khi $\mathcal{B}_0 \subseteq \mathcal{A}'_H$ và $\pi(\mathcal{B}_0) = \{ \pi(K) : K \in \mathcal{B}_0 \}$ là tập con tâm của $\mathcal{A}''$. Trong trường hợp đó $\psi^{-1}(\bigcap \mathcal{B}) = \bigcap \pi(\mathcal{B}_0)$, và hai giao này có cùng số chiều. Vậy các tập $\mathcal{B}$ này cho
$$ \sum_{\mathcal{C} \subseteq \mathcal{A}'', \ \mathcal{C} \text{ tâm}} \Bigl( \sum_{\mathcal{B}_0 \subseteq \mathcal{A}'_H, \ \pi(\mathcal{B}_0) = \mathcal{C}} (-1)^{1 + \lvert \mathcal{B}_0 \rvert} \Bigr) \, t^{\dim \bigcap \mathcal{C}} . $$
Cố định $\mathcal{C}$. Một tập $\mathcal{B}_0$ với $\pi(\mathcal{B}_0) = \mathcal{C}$ là hợp của các tập khác rỗng $S_c \subseteq \pi^{-1}(c)$, mỗi $c \in \mathcal{C}$ ứng với một tập, và mỗi hợp như vậy xuất hiện một lần. Với một tập khác rỗng $T$, ta có $\sum_{\emptyset \neq S \subseteq T} (-1)^{\lvert S \rvert} = (1 - 1)^{\lvert T \rvert} - 1 = -1$. Vậy tổng bên trong là
$$ -\prod_{c \in \mathcal{C}} \Bigl( \sum_{\emptyset \neq S \subseteq \pi^{-1}(c)} (-1)^{\lvert S \rvert} \Bigr) = -(-1)^{\lvert \mathcal{C} \rvert} . $$
Theo @eq:har-whitney cho $\mathcal{A}''$ trong $\mathbb{K}^{n-1}$, các tập $\mathcal{B}$ chứa $H$ cho $-\chi(\mathcal{A}'', t)$.
:::

Phép thử nhỏ nhất là $\mathcal{A} = \{H\}$. Khi đó $\mathcal{A}'$ và $\mathcal{A}''$ rỗng, và @eq:har-recursion cho $\chi(\mathcal{A}, t) = t^n - t^{n-1}$. Kết quả này khớp với $L(\mathcal{A}) = \{\mathbb{K}^n, H\}$ và $\mu(H) = -1$.

Trong trường hợp 1 của @sec:har-opening, lấy $H = c$ như trong @fig:har-triple. Khi đó $\chi(\mathcal{A}', t) = (t - 1)^2$ theo @eq:har-whitney, và $\chi(\mathcal{A}'', t) = t - 2$, nên $\chi(\mathcal{A}, t) = t^2 - 3t + 3$. Trong trường hợp 2, hai đường thẳng $a$ và $b$ cắt $c$ tại cùng một điểm, nên $\mathcal{A}''$ có một điểm, và $\chi = (t - 1)^2 - (t - 1) = t^2 - 3t + 2$. Trong trường hợp 3, lấy $H = a$. Đường thẳng song song $b$ không cho gì, $\mathcal{A}''$ là điểm $a \cap c$, và ta lại có $\chi = (t - 1)^2 - (t - 1)$.

::: figure fig:har-triple {fig=d13-har-triple width=0.95}
Bộ ba tại đường thẳng $c$ của ba đường thẳng $a$, $b$, $c$ ở vị trí tổng quát trong $\mathbb{R}^2$. Bên trái: $\mathcal{A}$. Ở giữa: phép xóa cho $\mathcal{A}' = \{a, b\}$. Bên phải: phép hạn chế cho $\mathcal{A}''$, tức là hai điểm $a \cap c$ và $b \cap c$ trên đường thẳng $c$.
:::

## Nón

Một sắp xếp trong $\mathbb{K}^n$ là một thiết diện của một sắp xếp tâm trong $\mathbb{K}^{n+1}$. Viết các điểm của $\mathbb{K}^{n+1}$ dưới dạng $(x, x_{n+1})$ với $x \in \mathbb{K}^n$.

::: definition def:har-cone (Nón) {lean="none: Mathlib has `Submodule.span` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$. *Nón* $c\mathcal{A}$ trên nó là sắp xếp trong $\mathbb{K}^{n+1}$ gồm các siêu phẳng $cH = \{ a_H \cdot x - b_H x_{n+1} = 0 \}$ với $H \in \mathcal{A}$, cùng với $H_0 = \{ x_{n+1} = 0 \}$.
:::

Theo @lem:har-same-hyperplane, $cH$ xác định $(a_H, b_H)$ sai khác một nhân tử, nên $H \mapsto cH$ là đơn ánh. Ngoài ra $cH \neq H_0$, vì $a_H \neq 0$. Vậy $c\mathcal{A}$ có $\lvert \mathcal{A} \rvert + 1$ siêu phẳng. Nó là sắp xếp tâm, vì $0$ nằm trên từng siêu phẳng của nó, và $H = \{ x : (x, 1) \in cH \}$.

::: proposition prop:har-cone (Nhân tử của nón) {lean="none: Mathlib has `Polynomial` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Với mỗi sắp xếp $\mathcal{A}$ trong $\mathbb{K}^n$, ta có
$$ \chi(c\mathcal{A}, t) = (t - 1) \, \chi(\mathcal{A}, t) . $$ {#eq:har-cone}
:::

::: proof
Mọi tập con của $c\mathcal{A}$ đều là tập con tâm. Với $\mathcal{B} \subseteq \mathcal{A}$, đặt $c\mathcal{B} = \{ cH : H \in \mathcal{B} \}$. Các tập con của $c\mathcal{A}$ là các tập $c\mathcal{B}$ và $c\mathcal{B} \cup \{H_0\}$, nên theo @eq:har-whitney, ta có
$$ \chi(c\mathcal{A}, t) = \sum_{\mathcal{B} \subseteq \mathcal{A}} (-1)^{\lvert \mathcal{B} \rvert} \bigl( t^{d_1(\mathcal{B})} - t^{d_2(\mathcal{B})} \bigr) , $$
với $d_1(\mathcal{B}) = \dim \bigcap c\mathcal{B}$ và $d_2(\mathcal{B}) = \dim (\bigcap c\mathcal{B} \cap H_0)$. Tập $\bigcap c\mathcal{B}$ là không gian null của $[A_{\mathcal{B}} \mid -b_{\mathcal{B}}]$, còn $\bigcap c\mathcal{B} \cap H_0$ là tập các điểm $(x, 0)$ có $A_{\mathcal{B}} x = 0$. Theo @thm:rank-nullity, ta có
$$ d_1(\mathcal{B}) = n + 1 - \operatorname{rank} [A_{\mathcal{B}} \mid b_{\mathcal{B}}] , \qquad d_2(\mathcal{B}) = n - \operatorname{rank} A_{\mathcal{B}} . $$
Không gian cột của $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ là tổng của không gian cột của $A_{\mathcal{B}}$ và bao tuyến tính của $b_{\mathcal{B}}$. Vậy theo @thm:row-rank-column-rank, hạng của nó là $\operatorname{rank} A_{\mathcal{B}}$ hoặc $\operatorname{rank} A_{\mathcal{B}} + 1$. Theo @cor:consistency, trường hợp thứ nhất xảy ra khi và chỉ khi $\mathcal{B}$ là tập con tâm.

Nếu $\mathcal{B}$ là tập con tâm, đặt $d = \dim \bigcap \mathcal{B} = n - \operatorname{rank} A_{\mathcal{B}}$. Khi đó $d_1 = d + 1$ và $d_2 = d$, và hạng tử là $(-1)^{\lvert \mathcal{B} \rvert} (t - 1) \, t^{d}$. Nếu $\mathcal{B}$ không phải là tập con tâm, thì $d_1 = d_2$, và hạng tử là $0$. Vậy tổng này bằng $(t - 1)$ nhân với tổng @eq:har-whitney của $\mathcal{A}$.
:::

@fig:har-cone cho thấy nón trên hai điểm $-1$ và $1$ của $\mathbb{R}$. Hai điểm cho $\chi = t - 2$, và nón có ba đường thẳng đi qua $0$, với $\chi = t^2 - 3t + 2 = (t - 1)(t - 2)$.

::: figure fig:har-cone {fig=d13-har-cone width=0.6}
Nón trên sắp xếp gồm hai điểm $-1$ và $1$ của $\mathbb{R}$. Hai điểm nằm trên đường thẳng nét đứt $x_2 = 1$. Nón gồm hai đường thẳng $x_1 + x_2 = 0$ và $x_1 - x_2 = 0$, mỗi đường thẳng đi qua một trong hai điểm này và qua $0$, cùng với đường thẳng $H_0 = \{ x_2 = 0 \}$.
:::

::: check chk:har-recursion

1. Tính $\chi$ cho trường hợp 4 của @sec:har-opening bằng @eq:har-whitney.
2. Áp dụng @eq:har-recursion cho các đường thẳng $x_1 = 0$ và $x_2 = 0$ trong $\mathbb{K}^2$, với $H = \{ x_1 = 0 \}$.
3. Tìm nón trên sắp xếp rỗng trong $\mathbb{K}^0$, và kiểm tra @eq:har-cone cho nó.
:::
