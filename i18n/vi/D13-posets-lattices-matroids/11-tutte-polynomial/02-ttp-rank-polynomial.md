---
title: "Đa thức sinh theo hạng"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/02-ttp-rank-polynomial.md
source_hash: "927cf2d5"
translator: agent
reviewed_by: ""
---

Lượt đi của @sec:ttp-opening phụ thuộc vào một thứ tự của các cạnh. Trước hết ta định nghĩa một đa thức không cần thứ tự nào: một tổng theo mọi tập con, trong đó mỗi tập con cho biết nó còn cách một tập sinh bao xa và cách một tập độc lập bao xa.

::: definition def:ttp-tutte (Đa thức Tutte) {lean="none: Mathlib has `Matroid.eRk` and `MvPolynomial` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $M$ là một matroid trên một tập hữu hạn $E$ với hàm hạng $r$. **Đa thức sinh theo hạng** của nó là
$$ R(M; u, v) = \sum_{A \subseteq E} u^{r(E) - r(A)} \, v^{\lvert A \rvert - r(A)} , $$
và **đa thức Tutte** của nó là
$$ T(M; x, y) = R(M; x - 1, y - 1) = \sum_{A \subseteq E} (x - 1)^{r(E) - r(A)} \, (y - 1)^{\lvert A \rvert - r(A)} . $$ {#eq:ttp-tutte}
Với một đa đồ thị $G$, ta viết $T(G; x, y)$ thay cho $T(M(G); x, y)$.
:::

Cả hai số mũ đều là số nguyên $\ge 0$: $r(A) \le r(E)$ theo (R2) và $r(A) \le \lvert A \rvert$ theo (R1) của @thm:mtd-rank. Vậy $T$ là một đa thức theo $x$ và $y$ với hệ số nguyên, và hai đa thức mang cùng một thông tin, vì $R(M; u, v) = T(M; u + 1, v + 1)$. Số mũ thứ nhất bằng $0$ khi và chỉ khi $A$ sinh ra $E$, và số mũ thứ hai bằng $0$ khi và chỉ khi $A$ độc lập.

Ta tính giá trị của $T$ như một đa thức. Vậy tại $x = 1$, thừa số của một hạng tử với $r(A) = r(E)$ là $(x - 1)^0 = 1$, và ta đọc $0^0$ là $1$ trong @eq:ttp-tutte. Các hạng tử với $r(A) < r(E)$ chứa một lũy thừa dương của $x - 1$ và triệt tiêu tại $x = 1$. Điều tương tự đúng với $y = 1$. Chẳng hạn, tại điểm $(1, 1)$ chỉ còn lại các tập có $r(A) = r(E) = \lvert A \rvert$, và đó là các cơ sở. @sec:ttp-values thu thập nhiều giá trị như vậy.

## Các trường hợp nhỏ

Matroid rỗng có một tập con, $\emptyset$, với cả hai số mũ bằng $0$. Vậy $T = 1$.

Matroid $U_{1,1}$, gồm một phần tử đối khuyên $e$, có các hạng tử $(x - 1)^1$ cho $\emptyset$ và $1$ cho $\{e\}$. Vậy $T(U_{1,1}) = x$. Matroid $U_{0,1}$, gồm một phần tử khuyên $e$, có các hạng tử $1$ cho $\emptyset$ và $(y - 1)^1$ cho $\{e\}$, nên $T(U_{0,1}) = y$. Ở đây và về sau, $U_{r,n}$ là matroid đều hạng $r$ trên $n$ phần tử của @def:mtd-uniform.

Hai phần tử song song tạo thành $U_{1,2}$. Tập rỗng cho $x - 1$, hai tập một phần tử, mỗi tập cho $1$, và toàn bộ tập, có hạng $1$ và kích thước $2$, cho $y - 1$. Vậy $T(U_{1,2}) = x + y$.

::: example ex:ttp-diamond (Đồ thị của @sec:ttp-opening)
Xếp $32$ tập con $A$ của tập cạnh của $G$ thành nhóm theo cặp số mũ. Các rừng là các tập có $\lvert A \rvert = r(A)$. Bảng sau đếm các tập.

| $r(E) - r(A)$ | $\lvert A \rvert - r(A)$ | các tập $A$ | số lượng |
|---|---|---|---|
| $3$ | $0$ | $\emptyset$ | $1$ |
| $2$ | $0$ | một cạnh | $5$ |
| $1$ | $0$ | hai cạnh | $10$ |
| $1$ | $1$ | các tam giác $abc$, $cde$ | $2$ |
| $0$ | $0$ | các cây khung | $8$ |
| $0$ | $1$ | bốn cạnh | $5$ |
| $0$ | $2$ | cả năm cạnh | $1$ |

Vậy
$$ \begin{aligned} T(G; x, y) &= (x-1)^3 + 5(x-1)^2 + 10(x-1) + 2(x-1)(y-1) \\ &\quad + 8 + 5(y-1) + (y-1)^2 \\ &= x^3 + 2x^2 + x + 2xy + y + y^2 . \end{aligned} $$ {#eq:ttp-diamond}
Tại $(1, 1)$, đa thức này cho $1 + 2 + 1 + 2 + 1 + 1 = 8$, lại là số cây khung.
:::

## Tính đối ngẫu và tổng trực tiếp

::: proposition prop:ttp-duality (Tính đối ngẫu) {lean="none: Mathlib has `Matroid.dual` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Với mỗi matroid $M$, ta có $T(M^{*}; x, y) = T(M; y, x)$.
:::

::: proof
Cho $M$ là matroid trên $E$ với hàm hạng $r$, và cho $r^{*}$ là hàm hạng của $M^{*}$ cho bởi @eq:mdm-dual-rank. Khi đó $r^{*}(E) = \lvert E \rvert - r(E)$, và với $A \subseteq E$, phần bù $A' = E \setminus A$ có $r^{*}(A') = \lvert A' \rvert - r(E) + r(A)$. Vậy
$$ r^{*}(E) - r^{*}(A') = \lvert A \rvert - r(A) , \qquad \lvert A' \rvert - r^{*}(A') = r(E) - r(A) . $$
Do đó hạng tử của $A'$ trong tổng @eq:ttp-tutte cho $T(M^{*}; x, y)$ là $(x - 1)^{\lvert A \rvert - r(A)} (y - 1)^{r(E) - r(A)}$. Đây là hạng tử của $A$ trong tổng cho $T(M; y, x)$. Ánh xạ $A \mapsto E \setminus A$ là một song ánh trên tập các tập con của $E$, nên hai tổng bằng nhau.
:::

Chẳng hạn, một phần tử khuyên và một phần tử đối khuyên là đối ngẫu của nhau, và $T(U_{0,1}) = y$, $T(U_{1,1}) = x$. Đồ thị phẳng đã vẽ $G$ của @sec:ttp-opening có một đồ thị đối ngẫu $G^{*}$, và theo @prop:mdm-plane-dual và @eq:ttp-diamond, ta có $T(G^{*}; x, y) = y^3 + 2y^2 + y + 2xy + x + x^2$.

::: proposition prop:ttp-sum (Tổng trực tiếp) {lean="none: Mathlib has `Matroid.disjointSum` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Với các matroid $M_1$ và $M_2$ trên hai tập rời nhau, ta có $T(M_1 \oplus M_2; x, y) = T(M_1; x, y) \, T(M_2; x, y)$.
:::

::: proof
Cho $M_j$ là matroid trên $E_j$ với hàm hạng $r_j$. Mỗi $A \subseteq E_1 \cup E_2$ bằng $A_1 \cup A_2$ với $A_j = A \cap E_j$, và cách ghép cặp này là một song ánh. Theo @def:mdm-direct-sum, ta có $r(A) = r_1(A_1) + r_2(A_2)$, và ngoài ra $\lvert A \rvert = \lvert A_1 \rvert + \lvert A_2 \rvert$. Vậy cả hai số mũ trong hạng tử của $A$ đều là tổng của các số mũ cho $A_1$ và cho $A_2$. Do đó hạng tử của $A$ là tích của hạng tử của $A_1$ trong $T(M_1)$ và hạng tử của $A_2$ trong $T(M_2)$. Tổng của các tích này theo mọi cặp $(A_1, A_2)$ là tích của hai tổng.
:::

Vậy $T$ có tính nhân theo các thành phần của @prop:mdm-components. Với một đa đồ thị $G$, matroid chu trình là tổng trực tiếp của các matroid chu trình của các thành phần liên thông của $G$. Hai đồ thị có chung một đỉnh cũng cho một tổng trực tiếp, vì không có chu trình nào đi qua cả hai. Đồ thị $G / c$ của @fig:ttp-tree thuộc loại này: hai cặp cạnh song song có một đỉnh chung, và $T(G / c) = (x + y)^2$.

::: check chk:ttp-rank-polynomial

1. Tính $T(U_{2,2})$ và $T(U_{0,2})$ từ @eq:ttp-tutte. Còn lại những matroid hai phần tử nào?
2. Dùng @prop:ttp-duality để chỉ ra rằng các hệ số của $T(U_{2,4})$ đối xứng theo $x$ và $y$.
3. Một matroid $M$ có $T(M; x, y) = x^2 + x + y$. Nó có bao nhiêu phần tử và có hạng bao nhiêu? (Dùng bậc theo $x$ và giá trị tại $(2, 2)$; @sec:ttp-values chứng minh rằng $T(2, 2) = 2^{\lvert E \rvert}$.)
:::
