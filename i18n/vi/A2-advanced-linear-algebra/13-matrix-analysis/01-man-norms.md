---
title: Chuẩn của ma trận
source: content/A2-advanced-linear-algebra/13-matrix-analysis/01-man-norms.md
source_hash: "65b62864"
translator: agent
reviewed_by: ""
---

A1 đo một ma trận bằng chuẩn phổ và chuẩn Frobenius của nó. Mục này đặt cả hai vào một khung chung, các chuẩn toán tử, và bổ sung hai chuẩn dễ tính hơn. N2, Chương 1 trình bày các chuẩn trên $\mathbb{R}^n$ chi tiết hơn. Ở đây $F$ là $\mathbb{R}$ hoặc $\mathbb{C}$, và các vectơ của $F^n$ là các cột.

::: definition def:man-norm (Chuẩn)
Một chuẩn trên một không gian vectơ $V$ trên $F$ là một hàm $x \mapsto \lVert x \rVert$ từ $V$ vào $[0, \infty)$ sao cho với mọi $x, y \in V$ và $c \in F$:

1. $\lVert x \rVert = 0$ chỉ khi $x = 0$;
2. $\lVert c x \rVert = |c| \, \lVert x \rVert$;
3. $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$.
:::

::: lean def:man-norm
:::

Trên $F^n$, ta dùng ba chuẩn:
$$ \lVert x \rVert_1 = \sum_{i=1}^n |x_i| , \qquad \lVert x \rVert_2 = \Big( \sum_{i=1}^n |x_i|^2 \Big)^{1/2} , \qquad \lVert x \rVert_\infty = \max_i |x_i| . $$ {#eq:man-p-norms}
Chuẩn 2 là độ dài của A1 và của Chương 8. Các quy tắc đúng ngay cho chuẩn 1 và chuẩn max, và với chuẩn 2, quy tắc 3 là bất đẳng thức tam giác của Chương 8. @fig:man-unit-balls cho thấy các quả cầu đơn vị trong $\mathbb{R}^2$.

::: figure fig:man-unit-balls {fig=a2-man-unit-balls width=0.5}
Các quả cầu đơn vị $\lVert x \rVert \le 1$ của ba chuẩn trong $\mathbb{R}^2$: hình thoi của chuẩn 1, hình tròn của chuẩn 2 và hình vuông của chuẩn max. Chúng lồng vào nhau vì $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1$.
:::

Ba chuẩn này gần nhau:
$$ \lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1 \le n \lVert x \rVert_\infty . $$ {#eq:man-norm-compare}
Bất đẳng thức thứ nhất đúng vì một số hạng của một tổng các bình phương không vượt quá tổng đó. Bất đẳng thức thứ hai đúng vì $(\sum |x_i|)^2$ chứa tất cả các $|x_i|^2$, và bất đẳng thức thứ ba đúng vì mỗi $|x_i|$ không vượt quá số lớn nhất. Còn có điều mạnh hơn. Hai chuẩn bất kỳ trên một không gian hữu hạn chiều là tương đương: có các hằng số $c, C > 0$ với $c \lVert x \rVert \le \lVert x \rVert' \le C \lVert x \rVert$ với mọi $x$. N2, Chương 1 chứng minh điều này bằng tính compact, và ta dùng nó mà không chứng minh. Hệ quả chính của nó là một dãy vectơ hội tụ theo một chuẩn khi và chỉ khi nó hội tụ theo mọi chuẩn, tức là hội tụ theo từng phần tử. Điều tương tự đúng với ma trận, vì các ma trận $m \times n$ lập thành một không gian có số chiều $mn$.

## Chuẩn toán tử

::: definition def:man-operator-norm (Chuẩn toán tử)
Cho $\lVert \cdot \rVert$ là một chuẩn trên $F^n$. Chuẩn toán tử của một ma trận $n \times n$ $A$ là
$$ \lVert A \rVert = \max_{x \ne 0} \frac{\lVert A x \rVert}{\lVert x \rVert} = \max_{\lVert x \rVert = 1} \lVert A x \rVert . $$ {#eq:man-operator-norm}
Ta viết $\lVert A \rVert_1$, $\lVert A \rVert_2$ và $\lVert A \rVert_\infty$ cho các chuẩn toán tử của ba chuẩn trong @eq:man-p-norms.
:::

::: lean def:man-operator-norm
:::

Giá trị lớn nhất tồn tại vì $x \mapsto \lVert Ax \rVert$ liên tục và mặt cầu đơn vị đóng và bị chặn. Chuẩn toán tử là hệ số lớn nhất mà $A$ kéo giãn một vectơ, và @fig:man-operator-norm cho thấy nó với chuẩn 2 và chuẩn max. Với chuẩn 2, nó là chuẩn phổ của A1.

::: figure fig:man-operator-norm {fig=a2-man-operator-norm width=0.95}
Độ kéo giãn của $A = \begin{bmatrix} 1.5 & 0.5 \\ 0.3 & 1 \end{bmatrix}$. (a) $A$ biến đường tròn đơn vị thành một elip, có bán kính dài nhất là $\lVert A \rVert_2 = \sigma_1 = 1.73$. (b) $A$ biến hình vuông đơn vị của chuẩn max thành một hình bình hành, hình này chạm tới hình vuông có nửa cạnh $\lVert A \rVert_\infty = 2$ tại đỉnh $A(1, 1) = (2, 1.3)$.
:::

::: proposition prop:man-operator-norm-rules (Các quy tắc của chuẩn toán tử)
Một chuẩn toán tử là một chuẩn trên các ma trận $n \times n$, và với mọi $A$, $B$ và $x$
$$ \lVert A x \rVert \le \lVert A \rVert \, \lVert x \rVert , \qquad \lVert A B \rVert \le \lVert A \rVert \, \lVert B \rVert , \qquad \lVert I \rVert = 1 . $$
:::

::: proof
Ba quy tắc của một chuẩn cho $\lVert A \rVert$ suy ra từ các quy tắc cho $\lVert A x \rVert$ bằng cách lấy giá trị lớn nhất. Bất đẳng thức thứ nhất là định nghĩa. Với bất đẳng thức thứ hai, $\lVert ABx \rVert \le \lVert A \rVert \, \lVert Bx \rVert \le \lVert A \rVert \, \lVert B \rVert \, \lVert x \rVert$. Quy tắc cuối đúng vì $Ix = x$.
:::

::: lean prop:man-operator-norm-rules
:::

Một chuẩn trên các ma trận với $\lVert AB \rVert \le \lVert A \rVert \, \lVert B \rVert$ được gọi là chuẩn nhân tính dưới. Chuẩn Frobenius là một chuẩn như vậy, nhưng nó không phải là một chuẩn toán tử, vì $\lVert I \rVert_F = \sqrt n$. Ba chuẩn toán tử của @eq:man-p-norms có công thức.

::: proposition prop:man-norm-formulas (Ba chuẩn toán tử)
Với một ma trận $n \times n$ $A$,
$$ \lVert A \rVert_1 = \max_j \sum_{i=1}^n |a_{ij}| , \qquad \lVert A \rVert_\infty = \max_i \sum_{j=1}^n |a_{ij}| , \qquad \lVert A \rVert_2 = \sigma_1(A) . $$ {#eq:man-norm-formulas}
Vậy $\lVert A \rVert_1$ là tổng cột lớn nhất của các $|a_{ij}|$, và $\lVert A \rVert_\infty$ là tổng hàng lớn nhất.
:::

::: proof
Cho $\lVert x \rVert_\infty = 1$. Khi đó $|(Ax)_i| \le \sum_j |a_{ij}| \, |x_j| \le \sum_j |a_{ij}|$, nên $\lVert A \rVert_\infty$ không vượt quá tổng hàng lớn nhất. Giả sử hàng $i$ có tổng lớn nhất, và đặt $x_j = \overline{a_{ij}} / |a_{ij}|$, hoặc $x_j = 1$ khi $a_{ij} = 0$. Khi đó $\lVert x \rVert_\infty = 1$ và $(Ax)_i = \sum_j |a_{ij}|$, nên chặn này đạt được. Công thức cho $\lVert A \rVert_1$ là @exr:man-one-norm. Với chuẩn 2, viết $A = U \Sigma V^*$ theo @cor:spec-svd. Vì $U$ và $V$ là unita, $\lVert A x \rVert_2 = \lVert \Sigma V^* x \rVert_2$ và $\lVert V^* x \rVert_2 = \lVert x \rVert_2$, và độ kéo giãn lớn nhất của $\Sigma$ là $\sigma_1$, như trong @thm:norm-sigma.
:::

::: lean prop:man-norm-formulas
:::

Với ma trận của @fig:man-operator-norm, các tổng cột là 1.8 và 1.5, và các tổng hàng là 2 và 1.3. Vậy $\lVert A \rVert_1 = 1.8$ và $\lVert A \rVert_\infty = 2$, còn $\lVert A \rVert_2 = 1.73$ cần đến giá trị kỳ dị lớn nhất. Chuẩn 1 và chuẩn max chỉ tốn một lượt duyệt qua các phần tử, và gói `examples/A2/cond` tính chúng theo cách này.

::: check chk:man-norms
1. Tìm $\lVert x \rVert_1$, $\lVert x \rVert_2$ và $\lVert x \rVert_\infty$ với $x = (3, -4, 0)$.
2. Tìm $\lVert A \rVert_1$, $\lVert A \rVert_\infty$ và $\lVert A \rVert_F$ với $A = \begin{bmatrix} 1 & -2 \\ 3 & 4 \end{bmatrix}$.
3. Cho $A^2 = A \ne 0$. Chứng minh rằng $\lVert A \rVert \ge 1$ với mọi chuẩn toán tử.
:::
