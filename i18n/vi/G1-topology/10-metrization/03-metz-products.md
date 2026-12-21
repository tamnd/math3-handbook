---
title: Tích của các không gian khả mêtric
source: content/G1-topology/10-metrization/03-metz-products.md
source_hash: "9824e403"
translator: agent
reviewed_by: ""
---

Tích của hai không gian mêtric có mêtric $d_1(x_1, y_1) + d_2(x_2, y_2)$, và cách làm này cũng dùng được cho hữu hạn nhân tử. Với đếm được nhân tử thì tổng có thể phân kỳ. Trước hết ta làm cho mỗi mêtric bị chặn bởi $1$, rồi gán cho các nhân tử những trọng số có tổng hữu hạn.

::: theorem thm:metz-countable-product (Tích đếm được)
Cho $(X_n, d_n)$ là các không gian mêtric với $n \ge 0$. Trên $X = \prod_n X_n$ đặt
$$ D(x, y) = \sum_{n \ge 0} 2^{-n} \min(d_n(x_n, y_n), 1). $$
Khi đó $D$ là một mêtric trên $X$, và nó tương thích với tôpô tích. Vậy một tích đếm được các không gian khả mêtric là khả mêtric.
:::

::: proof
Chuỗi hội tụ, vì các số hạng của nó không vượt quá $2^{-n}$, và $D(x, y) \le 2$. Hàm $\min(d_n, 1)$ là một mêtric trên $X_n$: bất đẳng thức tam giác đúng vì $\min(a + b, 1) \le \min(a, 1) + \min(b, 1)$ với $a, b \ge 0$. Một tổng các số hạng như vậy với trọng số dương thì đối xứng và thỏa bất đẳng thức tam giác, và $D(x, y) = 0$ buộc $x_n = y_n$ với mọi $n$. Vậy $D$ là một mêtric.

Mỗi quả cầu của $D$ chứa một tập mở cơ sở quanh tâm của nó. Cho $r > 0$, và chọn $N$ với $2^{1 - N} < r/2$. Cho $y$ thỏa $d_n(x_n, y_n) < r/4$ với mỗi $n < N$. Các số hạng với $n < N$ có tổng nhỏ hơn $(r/4) \sum_n 2^{-n} = r/2$, và các số hạng với $n \ge N$ có tổng không vượt quá $\sum_{n \ge N} 2^{-n} = 2^{1 - N} < r/2$. Vậy $D(x, y) < r$. Tập các $y$ như vậy là một tập mở cơ sở chứa $x$. Mỗi quả cầu mở của $D$ là một hợp các quả cầu quanh các điểm của nó, nên mỗi tập mở của $D$ mở trong tôpô tích.

Mỗi tập mở cơ sở chứa một quả cầu của $D$ quanh mỗi điểm của nó. Cho $x \in \prod_n U_n$, với $U_n$ mở và $U_n = X_n$ khi $n$ nằm ngoài một tập hữu hạn $F$. Với $n \in F$ chọn $0 < \varepsilon_n < 1$ với $B_{d_n}(x_n, \varepsilon_n) \subseteq U_n$, và cho $r$ là số nhỏ nhất trong các số $2^{-n} \varepsilon_n$ với $n \in F$. Nếu $D(x, y) < r$ thì với $n \in F$ ta có $2^{-n} \min(d_n(x_n, y_n), 1) < 2^{-n} \varepsilon_n$. Vì $\varepsilon_n < 1$, điều này cho $d_n(x_n, y_n) < \varepsilon_n$, nên $y_n \in U_n$. Vậy $B_D(x, r) \subseteq \prod_n U_n$.
:::

::: lean thm:metz-countable-product
:::

@fig:metz-weights cho thấy các trọng số. Các điểm trùng nhau ở nhiều tọa độ đầu thì gần nhau theo $D$, bất kể các tọa độ sau của chúng ra sao. Đây là tôpô tích nhìn qua một mêtric: một tập mở cơ sở chỉ ràng buộc hữu hạn tọa độ.

::: figure fig:metz-weights {fig=g1-metz-weights width=0.85}
Các số hạng của $D(x, y)$ với hai điểm của một tích. Cột của tọa độ $n$ có chiều cao $2^{-n} \min(d_n(x_n, y_n), 1)$, nằm dưới cận nét đứt $2^{-n}$. Các tọa độ sau $N$ đóng góp vào tổng không quá $2^{1 - N}$.
:::

::: example ex:metz-products (Các tích khả mêtric)
Các không gian $\mathbb{R}^{\mathbb{N}}$, $[0, 1]^{\mathbb{N}}$, $\{ 0, 1 \}^{\mathbb{N}}$ và $\mathbb{N}^{\mathbb{N}}$ là khả mêtric. Trên $\{ 0, 1 \}^{\mathbb{N}}$ mêtric là $D(x, y) = \sum_n 2^{-n} |x_n - y_n|$. Hai điểm khác nhau lần đầu ở tọa độ $k$ thì có $2^{-k} \le D(x, y) \le 2^{1-k}$.
:::

## Tích không đếm được

Mỗi tính chất trong @prop:metz-necessary là một phép thử, và một tích không đếm được không qua được phép thử về tiên đề đếm được thứ nhất.

::: proposition prop:metz-uncountable-product (Tích không đếm được)
Cho $X = \prod_{i \in I} X_i$ với $I$ không đếm được, và cho mỗi $X_i$ là một không gian Hausdorff có ít nhất hai điểm. Khi đó $X$ không thỏa tiên đề đếm được thứ nhất tại điểm nào, và do đó $X$ không khả mêtric.
:::

::: proof
Cố định $x \in X$. Với mỗi $i$ chọn $y_i \in X_i$ với $y_i \ne x_i$, và một tập mở $U_i \ni x_i$ với $y_i \notin U_i$; tính Hausdorff cho ta tập này. Cho $W_1, W_2, \dots$ là các lân cận của $x$. Mỗi $W_k$ chứa một tập mở cơ sở quanh $x$ ràng buộc các tọa độ trong một tập hữu hạn $F_k$. Hợp của các tập $F_k$ là đếm được, nên có một $j \in I$ nằm ngoài tất cả chúng. Tập $V = \{ z : z_j \in U_j \}$ là một lân cận của $x$. Cho $z$ trùng với $x$ ở mọi tọa độ trừ $j$, với $z_j = y_j$. Khi đó $z$ nằm trong tập cơ sở bên trong mỗi $W_k$, và $z \notin V$. Vậy không $W_k$ nào nằm trong $V$, và các tập $W_k$ không phải là một cơ sở lân cận tại $x$.
:::

Vậy $\{ 0, 1 \}^{\mathbb{R}}$ và $[0, 1]^{\mathbb{R}}$ là các không gian Hausdorff compact không khả mêtric. Cùng với @thm:metz-countable-product, mệnh đề trả lời câu hỏi cho các tích: một tích các không gian khả mêtric khác rỗng là khả mêtric đúng khi mọi nhân tử, trừ đếm được nhân tử, chỉ có một điểm.

::: check chk:metz-products
1. Trong $\{ 0, 1 \}^{\mathbb{N}}$, cho $x = (0, 0, 0, \dots)$ và $y = (0, 1, 0, 0, \dots)$. Tìm $D(x, y)$.
2. Tại sao chứng minh của @thm:metz-countable-product thay $d_n$ bằng $\min(d_n, 1)$?
3. Tích của $\aleph_1$ bản sao của một không gian một điểm có khả mêtric không?
:::
