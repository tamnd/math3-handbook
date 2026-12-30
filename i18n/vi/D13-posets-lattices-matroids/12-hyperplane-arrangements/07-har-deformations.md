---
title: "Các siêu phẳng tịnh tiến"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/07-har-deformations.md
source_hash: "169210fc"
translator: agent
reviewed_by: ""
---

Hãy dời một số siêu phẳng của sắp xếp bện đến các vị trí song song, hoặc thêm các bản song song. Sắp xếp mới nói chung không còn là sắp xếp tâm, và khó nhìn ra tập sắp thứ tự các giao của nó. Phương pháp trường hữu hạn của @sec:har-finite-field vẫn tìm được đa thức đặc trưng của nó, bằng cách đếm các cách xếp chỗ quanh một bàn tròn. Trong mục này $n \ge 1$, và $p$ là một số nguyên tố.

::: definition def:har-shi (Sắp xếp Shi và sắp xếp Catalan) {lean="none: Mathlib has `AffineSubspace` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
**Sắp xếp Shi** $\mathcal{S}_n$ trong $\mathbb{Q}^n$ gồm $n(n-1)$ siêu phẳng $x_i - x_j = 0$ và $x_i - x_j = 1$ với $1 \le i < j \le n$. **Sắp xếp Catalan** $\mathcal{C}_n$ trong $\mathbb{Q}^n$ gồm $3 \binom{n}{2}$ siêu phẳng $x_i - x_j = -1$, $x_i - x_j = 0$ và $x_i - x_j = 1$ với $1 \le i < j \le n$.
:::

Cũng các phương trình này định nghĩa các sắp xếp trong $\mathbb{R}^n$. Theo @lem:har-minors, một ma trận có các phần tử hữu tỉ có cùng một hạng trên $\mathbb{Q}$ và trên $\mathbb{R}$. Cùng với @cor:consistency và @eq:har-whitney, điều này cho thấy sắp xếp trên $\mathbb{Q}$ và sắp xếp trên $\mathbb{R}$ có cùng các phương trình thì có cùng đa thức đặc trưng.

## Sắp xếp Shi

Coi $p$ phần tử $0, 1, \dots, p - 1$ của $\mathbb{F}_p$ là $p$ ghế quanh một bàn tròn, xếp theo thứ tự này theo chiều kim đồng hồ. Ghế ngay sau $p - 1$ là $0$, nên ghế ngay sau ghế $s$ luôn là $s + 1$ trong $\mathbb{F}_p$. Một điểm $x \in \mathbb{F}_p^n$ đặt người $i$ vào ghế $x_i$, với $i = 1, \dots, n$.

::: theorem thm:har-shi (Sắp xếp Shi) {lean="none: Mathlib has `ZMod` and `Finset.card` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Với mỗi $n \ge 1$, ta có
$$ \chi(\mathcal{S}_n, t) = t \, (t - n)^{n - 1} . $$ {#eq:har-shi}
:::

::: proof
Cho $p > n$. Cho $X$ là tập các điểm của $\mathbb{F}_p^n$ không nằm trên siêu phẳng nào của sắp xếp rút gọn. Một điểm $x$ thuộc $X$ khi và chỉ khi hai điều kiện sau đúng. Thứ nhất, không có hai người nào ngồi chung một ghế. Thứ hai, nếu $i < j$, thì người $i$ không ngồi ngay sau người $j$, vì $x_i \neq x_j + 1$. Vậy trong mỗi dãy ghế có người ngồi liền nhau, không có ghế trống xen giữa, số thứ tự của những người ngồi tăng dần theo chiều kim đồng hồ.

Cho $x \in X$ và $\alpha = x_1$. Ghế $\alpha - 1$ trống, vì nếu có một người $j$ ngồi ở đó thì $j > 1$ và $x_1 = x_j + 1$. Có $p - n \ge 1$ ghế trống. Gọi chúng là $s_1 = \alpha - 1, s_2, \dots, s_{p - n}$ theo chiều kim đồng hồ kể từ $s_1$. Cho $B_k$ là tập những người ngồi ở các ghế nằm sau $s_k$ và trước ghế trống tiếp theo. Khi đó $B_1, \dots, B_{p-n}$ là các tập rời nhau có hợp là $[n]$, một số tập có thể rỗng, và $1 \in B_1$.

Ngược lại, cho $\alpha \in \mathbb{F}_p$, và cho $B_1, \dots, B_{p-n}$ là các tập rời nhau có hợp là $[n]$ và $1 \in B_1$. Bắt đầu ở ghế $\alpha - 1$ và đi theo chiều kim đồng hồ. Để trống một ghế, xếp những người của $B_1$ theo thứ tự tăng dần, để trống một ghế, xếp $B_2$ theo thứ tự tăng dần, và cứ thế cho đến $B_{p-n}$. Cách này dùng $(p - n) + n = p$ ghế, nên nó đi hết bàn vừa trọn một vòng. Trong mỗi dãy ghế, số thứ tự của những người ngồi tăng dần, nên điểm này thuộc $X$. Người $1$ có số thứ tự nhỏ nhất trong $B_1$, nên $x_1 = \alpha$.

Hai ánh xạ này là ngược của nhau. Vậy $\lvert X \rvert$ là số các cặp: có $p$ cách chọn $\alpha$, và có $p - n$ cách chọn khối cho mỗi người trong các người $2, \dots, n$. Điều này cho $\lvert X \rvert = p \, (p - n)^{n - 1}$. Theo @thm:har-finite-field, $\lvert X \rvert = \chi(\mathcal{S}_n, p)$ với mọi số nguyên tố $p$ đủ lớn. Hai đa thức có giá trị bằng nhau tại vô hạn số nguyên tố thì bằng nhau.
:::

Trong @fig:har-seats, điểm là $x = (0, 4, 1)$, và các khối là $B_1 = \{1, 3\}$, $B_2 = \emptyset$, $B_3 = \{2\}$ và $B_4 = \emptyset$. Với $n = 2$, công thức cho $t (t - 2)$. Điều này đúng: $\mathcal{S}_2$ gồm hai đường thẳng song song $x_1 - x_2 = 0$ và $x_1 - x_2 = 1$. Với $n = 3$, các số đếm cho $p = 5, 7, 11$ là $5 \cdot 2^2 = 20$, $7 \cdot 4^2 = 112$ và $11 \cdot 8^2 = 704$.

::: figure fig:har-seats {fig=d13-har-seats width=0.45}
Một điểm của $X$ trong chứng minh của @thm:har-shi, với $p = 7$, $n = 3$ và $\alpha = 0$. Bảy ghế $0, \dots, 6$ được xếp quanh bàn theo chiều kim đồng hồ. Người $1$ và người $3$ ngồi ở các ghế $0$ và $1$, còn người $2$ ngồi ở ghế $4$. Các ghế $6, 2, 3, 5$ lần lượt là các ghế trống $s_1, s_2, s_3, s_4$.
:::

Tại $t = -1$, công thức cho $(-1)^n \chi(\mathcal{S}_n, -1) = (n + 1)^{n - 1}$. Theo @thm:cayley-formula, số này cũng là số cây có tập đỉnh $\{1, \dots, n + 1\}$. Với $n = 3$, số này là $16$, và @fig:har-shi cho thấy $16$ phần.

## Sắp xếp Catalan

::: proposition prop:har-catalan (Sắp xếp Catalan) {lean="none: Mathlib has `ZMod` and `Finset.card` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Với mỗi $n \ge 1$, ta có
$$ \chi(\mathcal{C}_n, t) = t \, (t - n - 1)(t - n - 2) \cdots (t - 2n + 1) , $$ {#eq:har-catalan}
với $n - 1$ nhân tử sau nhân tử $t$.
:::

::: proof
Cho $p > 2n$, và cho $X$ là tập các điểm của $\mathbb{F}_p^n$ không nằm trên siêu phẳng nào của sắp xếp rút gọn. Khi đó $x \in X$ khi và chỉ khi không có hai người nào ngồi chung một ghế và không có hai người nào ngồi ở hai ghế kề nhau. Cho $x \in X$. Đi theo chiều kim đồng hồ từ người $1$. Ta gặp những người còn lại theo một thứ tự $j_2, \dots, j_n$ nào đó, và sau mỗi người trong $n$ người có một khoảng trống gồm $g_k \ge 1$ ghế trống. Tổng của các khoảng trống là $p - n$.

Ngược lại, một ghế $\alpha$ cho người $1$, một thứ tự của $2, \dots, n$ và các khoảng trống $g_1, \dots, g_n \ge 1$ có tổng $p - n$ cho một điểm duy nhất của $X$. Có $p$ ghế $\alpha$ và $(n - 1)!$ thứ tự. Vì $n \le p - n$, @cor:sel-positive cho $\binom{p - n - 1}{n - 1}$ cách chọn các khoảng trống. Vậy
$$ \lvert X \rvert = p \, (n - 1)! \binom{p - n - 1}{n - 1} = p \, (p - n - 1)(p - n - 2) \cdots (p - 2n + 1) . $$
Như trong chứng minh của @thm:har-shi, @thm:har-finite-field cho @eq:har-catalan.
:::

Tại $t = -1$, @eq:har-catalan cho $(-1)^n \chi(\mathcal{C}_n, -1) = (n + 2)(n + 3) \cdots (2n) = (2n)! / (n + 1)!$. Theo @thm:catalan-formula, số này là $n! \, C_n$, trong đó $C_n$ là số Catalan, và điều này giải thích tên gọi. Với $n = 3$, số này là $30$.

::: figure fig:har-shi {fig=d13-har-shi width=0.95}
Các sắp xếp $\mathcal{S}_3$ (bên trái) và $\mathcal{C}_3$ (bên phải), được vẽ trong mặt phẳng $x_1 + x_2 + x_3 = 0$ của $\mathbb{R}^3$. Các đường thẳng $x_i = x_j$ của sắp xếp bện được vẽ bằng nét đậm. Các đường thẳng của sắp xếp Shi chia mặt phẳng thành $16$ phần, còn các đường thẳng của sắp xếp Catalan chia mặt phẳng thành $30$ phần.
:::

::: check chk:har-deformations

1. Tìm $\chi(\mathcal{C}_2, t)$ trực tiếp từ ba đường thẳng của $\mathcal{C}_2$, và so sánh nó với @eq:har-catalan.
2. Cho $n \ge 2$ là một số nguyên tố, và cho $p = n$. Chỉ ra rằng mọi điểm của $\mathbb{F}_p^n$ đều nằm trên ít nhất một siêu phẳng của sắp xếp Shi rút gọn, và so sánh với @eq:har-shi tại $t = n$.
3. Trong @fig:har-seats, cho người $2$ và người $3$ đổi chỗ. Điểm mới có thuộc $X$ không? Nếu có, tìm các khối của nó.
:::
