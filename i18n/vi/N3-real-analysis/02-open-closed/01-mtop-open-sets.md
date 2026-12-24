---
title: Tập mở
source: content/N3-real-analysis/02-open-closed/01-mtop-open-sets.md
source_hash: "591b2819"
translator: agent
reviewed_by: ""
---

Trong chương này $(X, d)$ là một không gian mêtric, và các hình cầu là các hình cầu mở $B(x, r) = \{ y \in X : d(x, y) < r \}$ của @def:ms-ball.

::: definition def:mtop-open-set (Tập mở)
Một tập $U \subseteq X$ là một **tập mở** của $X$ khi với mỗi $x \in U$ có một bán kính $r > 0$ với $B(x, r) \subseteq U$. Khi đó ta cũng nói rằng $U$ là **mở** trong $X$.
:::

::: lean def:mtop-open-set
:::

Bán kính có thể phụ thuộc vào điểm. Trong $\mathbb{R}$, khoảng $(0, 1)$ là mở: với $x \in (0, 1)$, bán kính $r = \min(x, 1 - x)$ thỏa mãn. Khoảng $[0, 1)$ không mở, vì mỗi hình cầu $(-r, r)$ quanh $0$ chứa các số âm. Cụm từ “với mỗi $x \in U$” cũng làm cho tập rỗng là mở, vì nó không có điểm nào cần kiểm tra.

::: proposition prop:mtop-ball-open (Hình cầu mở là tập mở)
Với mỗi $x \in X$ và $r > 0$, hình cầu $B(x, r)$ là một tập mở.
:::

::: proof
Cho $y \in B(x, r)$, và đặt $s = r - d(x, y)$, là một số dương. Với $z \in B(y, s)$, bất đẳng thức tam giác cho
$$ d(x, z) \le d(x, y) + d(y, z) < d(x, y) + s = r , $$
nên $z \in B(x, r)$. Vậy $B(y, s) \subseteq B(x, r)$ (@fig:mtop-ball-is-open).
:::

::: lean prop:mtop-ball-open
:::

::: figure fig:mtop-ball-is-open {fig=n3-mtop-ball-is-open width=0.5}
Hình cầu $B(y, s)$ với $s = r - d(x, y)$ nằm trong hình cầu $B(x, r)$. Một điểm $z$ của hình cầu nhỏ có khoảng cách tới $x$ nhỏ hơn $d(x, y) + s = r$.
:::

Chứng minh chỉ dùng bất đẳng thức tam giác và không gì khác, nên nó đúng trong mỗi không gian mêtric. Hình vẽ là hình vẽ của mặt phẳng, nhưng chứng minh không cần đến hình vẽ.

## Hợp và giao

::: theorem thm:mtop-open-set-algebra (Hợp và giao của các tập mở)
1. Tập rỗng và $X$ là mở.
2. Hợp của một họ bất kỳ các tập mở là mở.
3. Giao của hữu hạn tập mở là mở.
:::

::: proof
Với phần 1, tập rỗng không có điểm nào, và mỗi hình cầu của $X$ nằm trong $X$. Với phần 2, cho $x$ thuộc hợp của một họ các tập mở $U_i$. Khi đó $x \in U_i$ với một $i$ nào đó, và một hình cầu $B(x, r)$ nào đó nằm trong $U_i$, nên nó nằm trong hợp. Với phần 3, cho $x$ thuộc $U_1 \cap \dots \cap U_n$. Với mỗi $k$ có một $r_k > 0$ với $B(x, r_k) \subseteq U_k$. Bán kính $r = \min(r_1, \dots, r_n)$ là dương, và $B(x, r)$ nằm trong mỗi $U_k$.
:::

::: lean thm:mtop-open-set-algebra
:::

Chữ “hữu hạn” là quan trọng, vì giá trị nhỏ nhất của vô hạn bán kính có thể bằng 0. Trong $\mathbb{R}$, các khoảng mở $(-1/n, 1/n)$ có giao là $\{0\}$, không phải tập mở. Theo phần 2, mỗi hợp các hình cầu mở là mở. Ngược lại, mỗi tập mở $U$ là một hợp các hình cầu: với mỗi $x \in U$ chọn một hình cầu $B(x, r_x) \subseteq U$, và $U$ là hợp của các hình cầu này.

::: example ex:mtop-open-sets (Tập mở trong một vài mêtric)
1. Trong $\mathbb{R}^2$ với $d_2$, nửa mặt phẳng $\{ x \in \mathbb{R}^2 : x_1 > 0 \}$ là mở: hình cầu quanh $x$ bán kính $x_1$ nằm trong nó. Điều tương tự đúng với $d_1$ và $d_\infty$, vì các hình cầu bán kính $x_1$ quanh $x$ của chúng cũng nằm trong nửa mặt phẳng.
2. Trong mêtric rời rạc, $B(x, 1) = \{x\}$. Vậy mỗi tập có một điểm là mở, và mỗi tập là mở vì nó là hợp các điểm của nó.
3. Với khoảng cách 3-adic trên $\mathbb{Z}$, các bội của 3 tạo thành hình cầu $B(0, 1)$ của @ex:ms-ball-gallery. Vậy chúng tạo thành một tập mở. Tương tự, mỗi lớp $a + 3^k\mathbb{Z}$ là mở.
4. Trong $\ell^\infty$, cho $U$ là tập các dãy với $|x_k| < 1$ với mỗi $k$. Mỗi điều kiện riêng lẻ $|x_k| < 1$ cho một tập mở, nhưng $U$ không mở. Dãy $x$ với $x_k = 1 - 1/k$ thuộc $U$. Với mỗi $r > 0$, dãy $y = x + \tfrac{r}{2} (1, 1, 1, \dots)$ thuộc $B(x, r)$, và $y_k > 1$ với mọi $k$ đủ lớn, nên $y \notin U$. Tập $U$ là giao của vô hạn tập mở.
:::

::: check chk:mtop-open-sets
1. Chứng minh rằng tập $\{ (x_1, x_2) : x_1 x_2 > 0 \}$ là mở trong mặt phẳng, còn $\{ (x_1, x_2) : x_1 x_2 \ge 0 \}$ thì không.
2. Tập $\mathbb{Q}$ các số hữu tỉ có mở trong $\mathbb{R}$ không? Nó có mở trong $\mathbb{R}$ với mêtric rời rạc không?
3. Trong $\ell^\infty$, chứng minh rằng tập các dãy với $\sup_k |x_k| < 1$ là mở.
:::
