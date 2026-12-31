---
title: Phép tương đẳng và giá trị kỳ dị
source: content/A17-matrix-analysis/02-weyl-inequalities/07-wmin-congruence.md
source_hash: "b08c269c"
translator: agent
reviewed_by: ""
---

Với $A \in H_n$ và một ma trận khả nghịch $S$, ma trận $S^*AS$ [[congruent-matrices|tương đẳng]] với $A$. Luật quán tính Sylvester (@thm:form-hermitian-inertia) nói rằng $S^*AS$ và $A$ có cùng số trị riêng dương, cùng số trị riêng âm và cùng số trị riêng bằng không. Một định lý của A. Ostrowski từ năm 1959 đo xem mỗi trị riêng có thể dịch đi bao xa [@ostrowski1959]. Phần thứ hai đưa các định lý ở trên từ trị riêng sang [[singular-value|giá trị kỳ dị]].

Với một ma trận phức $A$ cỡ $m \times n$, đặt $p = \min(m, n)$. Ma trận $A^*A$ [[positive-semidefinite|nửa xác định dương]], và với $i \le p$ ta đặt $\sigma_i(A) = \sqrt{\lambda_i(A^*A)}$, như trong @def:singular-value. Với $i > p$ ta đặt $\sigma_i(A) = 0$. Vì $\lambda_i(A^*A) = 0$ với $p < i \le n$, ta có $\sigma_i(A) = \sqrt{\lambda_i(A^*A)}$ với mọi $i \le n$. Theo @lem:wmin-rayleigh với $k = 1$ và $k = n$,
$$ \sigma_n(A) \lVert x \rVert \le \lVert Ax \rVert \le \sigma_1(A) \lVert x \rVert \quad \text{với } x \in \mathbb{C}^n , $$ {#eq:wmin-sigma-bounds}
vì $\lVert Ax \rVert^2 = x^*A^*Ax$. Đẳng thức ở vế phải xảy ra với một vectơ riêng của $A^*A$ ứng với $\lambda_1$. Vậy chuẩn toán tử $\lVert A \rVert = \max_{\lVert x \rVert = 1} \lVert Ax \rVert$, mà @def:man-operator-norm định nghĩa cho ma trận vuông, bằng $\sigma_1(A)$.

## Định lý Ostrowski

::: theorem thm:wmin-ostrowski (Ostrowski) {lean="none: Mathlib không có định lý nào về các trị riêng của một phép tương đẳng"}
Cho $A \in H_n$, cho $S$ là một ma trận phức $n \times n$, có thể suy biến, và cho $1 \le k \le n$. Khi đó $\lambda_k(S^*AS)$ nằm giữa $\sigma_n(S)^2 \lambda_k(A)$ và $\sigma_1(S)^2 \lambda_k(A)$. Vậy $\lambda_k(S^*AS) = \theta_k \lambda_k(A)$ với một số $\theta_k$ thỏa $\sigma_n(S)^2 \le \theta_k \le \sigma_1(S)^2$.
:::

::: proof
Đặt $\lambda = \lambda_k(A)$, $a = \min(\sigma_n(S)^2 \lambda, \sigma_1(S)^2 \lambda)$ và $b = \max(\sigma_n(S)^2 \lambda, \sigma_1(S)^2 \lambda)$. Với một không gian con $U$ của $\mathbb{C}^n$, cho $S^{-1}(U)$ là không gian con gồm các $y$ với $Sy \in U$. Cho $r$ là hạng của $S$. Theo @lem:wmin-meet, giao của $U$ với ảnh của $S$ có số chiều ít nhất là $\dim U + r - n$. Hạt nhân của $S$ có số chiều $n - r$ theo @thm:rank-nullity-maps, và $S$ biến $S^{-1}(U)$ lên toàn bộ giao của $U$ với ảnh. Vậy $\dim S^{-1}(U) \ge \dim U$.

Cho $U = \operatorname{span}(u_1, \dots, u_k)$ với một cơ sở riêng $u_1, \dots, u_n$ của $A$, và cho $T$ là một không gian con của $S^{-1}(U)$ có số chiều $k$. Với $y \in T$ ta có $Sy \in U$, nên $(Sy)^*A(Sy) \ge \lambda \lVert Sy \rVert^2$ theo @lem:wmin-rayleigh. Theo @eq:wmin-sigma-bounds, $\lVert Sy \rVert^2$ nằm giữa $\sigma_n(S)^2 \lVert y \rVert^2$ và $\sigma_1(S)^2 \lVert y \rVert^2$. Vậy $y^*(S^*AS)y \ge a \lVert y \rVert^2$ trên $T$, dù $\lambda$ mang dấu nào, và @eq:wmin-courant-fischer cho $\lambda_k(S^*AS) \ge a$.

Bây giờ cho $W = \operatorname{span}(u_k, \dots, u_n)$, và cho $T$ là một không gian con bất kỳ có số chiều $k$. Khi đó $\dim S^{-1}(W) \ge n - k + 1$, nên theo @lem:wmin-meet, $T \cap S^{-1}(W)$ có một vectơ đơn vị $y$. Như trên, $y^*(S^*AS)y \le \lambda \lVert Sy \rVert^2 \le b$. Vậy giá trị nhỏ nhất trên $T$ không quá $b$, và $\lambda_k(S^*AS) \le b$. Nếu $\lambda \ne 0$, đặt $\theta_k = \lambda_k(S^*AS)/\lambda$. Nếu $\lambda = 0$, thì $a = b = 0$, nên $\lambda_k(S^*AS) = 0$, và $\theta_k = \sigma_1(S)^2$ thỏa yêu cầu.
:::

Nếu $S$ khả nghịch, thì $\sigma_n(S) > 0$, nên mỗi $\theta_k$ đều dương. Vậy $\lambda_k(S^*AS)$ và $\lambda_k(A)$ cùng dấu, và đây lại là luật Sylvester.

::: example
Cho $A = \operatorname{diag}(1, -1)$ và $S = \operatorname{diag}(2, 1/2)$. Khi đó $\sigma_1(S) = 2$, $\sigma_2(S) = 1/2$ và $S^*AS = \operatorname{diag}(4, -1/4)$. Vậy $\theta_1 = 4 = \sigma_1(S)^2$ và $\theta_2 = 1/4 = \sigma_2(S)^2$, và cả hai đầu mút của khoảng đều xảy ra.
:::

## Giá trị kỳ dị như các trị riêng

Với một ma trận phức $A$ cỡ $m \times n$, ma trận Jordan-Wielandt là ma trận Hermite
$$ J(A) = \begin{pmatrix} 0 & A \\ A^* & 0 \end{pmatrix} \in H_{m + n} . $$

::: lemma lem:wmin-jordan-wielandt (Giá trị kỳ dị như các trị riêng) {lean="none: Mathlib không có định lý nào về phổ của ma trận khối này"}
Cho $A$ là một ma trận phức $m \times n$ có hạng $r$. Có các vectơ trực chuẩn $f_1, \dots, f_r$ trong $\mathbb{C}^m$ và $v_1, \dots, v_r$ trong $\mathbb{C}^n$ với $A = \sum_{i = 1}^r \sigma_i(A) f_iv_i^*$. Các trị riêng của $J(A)$ là $\pm\sigma_1(A), \dots, \pm\sigma_r(A)$ và $0$ với bội $m + n - 2r$. Nói riêng, $\lambda_i(J(A)) = \sigma_i(A)$ với $i \le \min(m, n)$, và $\sigma_i(A^*) = \sigma_i(A)$ với mọi $i$.
:::

::: proof
Vì $x^*A^*Ax = \lVert Ax \rVert^2$, hai ma trận $A^*A$ và $A$ có cùng hạt nhân. Vậy $A^*A$ có hạng $r$, và $\sigma_i = \sigma_i(A) > 0$ khi và chỉ khi $i \le r$. Cho $v_1, \dots, v_n$ là một cơ sở riêng trực chuẩn của $A^*A$ với $A^*Av_i = \sigma_i^2 v_i$, và đặt $f_i = Av_i/\sigma_i$ với $i \le r$. Khi đó $f_i^*f_l = v_i^*A^*Av_l/(\sigma_i\sigma_l) = \delta_{il}$, và $A^*f_i = \sigma_i v_i$. Ma trận $\sum_{i \le r} \sigma_i f_iv_i^*$ biến $v_i$ thành $\sigma_if_i = Av_i$ với $i \le r$ và thành $0 = Av_i$ với $i > r$, nên nó bằng $A$. Tiếp theo,
$$ J(A) \begin{pmatrix} f_i \\ \pm v_i \end{pmatrix} = \begin{pmatrix} \pm A v_i \\ A^*f_i \end{pmatrix} = \pm\sigma_i \begin{pmatrix} f_i \\ \pm v_i \end{pmatrix} . $$
Các $2r$ vectơ này trực giao với nhau, vì $f_i^*f_l \pm v_i^*v_l$ bằng $0$ với $i \ne l$, và bằng $1 - 1 = 0$ với hai dấu khác nhau khi $i = l$. Hạt nhân của $J(A)$ là tập các $(y, x)$ với $Ax = 0$ và $A^*y = 0$. Nó có số chiều $(n - r) + (m - r)$, vì $A^*$ cũng có hạng $r$. Các số đếm này cộng lại thành $m + n$. Với $i \le \min(m, n)$ ta có $i \le m + n - r$, nên dãy trị riêng theo thứ tự giảm dần cho $\lambda_i(J(A)) = \sigma_i(A)$, với cả hai vế bằng $0$ khi $i > r$. Cuối cùng, $J(A^*)$ là $J(A)$ sau khi đổi chỗ hai khối hàng và hai khối cột, nên nó có cùng các trị riêng.
:::

Công thức cho $A$ là phân tích giá trị kỳ dị của một ma trận phức $m \times n$. @cor:spec-svd là trường hợp $m = n$.

::: lemma lem:wmin-low-rank (Một ma trận hạng thấp thì ở xa) {lean="none: Mathlib không có định lý nào về giá trị kỳ dị và hạng"}
Cho $M$ và $F$ là các ma trận phức $m \times n$, và cho $F$ có hạng không quá $r$. Khi đó $\sigma_{r + 1}(M) \le \lVert M - F \rVert$.
:::

::: proof
Nếu $r \ge n$, thì $\sigma_{r + 1}(M) = 0$. Trường hợp còn lại, hạt nhân của $F$ có số chiều ít nhất là $n - r$ theo @thm:rank-nullity-maps, nên nó chứa một không gian con $T$ có số chiều $n - r$. Với một vectơ đơn vị $x \in T$, ta có $\lVert Mx \rVert = \lVert (M - F)x \rVert \le \lVert M - F \rVert$. Dạng thứ hai của @eq:wmin-courant-fischer cho $M^*M$ cho $\lambda_{r + 1}(M^*M) \le \max_{x \in T, \, \lVert x \rVert = 1} x^*M^*Mx \le \lVert M - F \rVert^2$.
:::

::: theorem thm:wmin-singular (Các bất đẳng thức Weyl cho giá trị kỳ dị) {lean="none: Mathlib không có định lý nào về thứ tự của các giá trị kỳ dị"}
Cho $A$ và $B$ là các ma trận phức, và cho $i, j \ge 1$.

1. Nếu $A$ và $B$ có cỡ $m \times n$, thì $\sigma_{i + j - 1}(A + B) \le \sigma_i(A) + \sigma_j(B)$.
2. Nếu $A$ có cỡ $m \times n$ và $B$ có cỡ $n \times q$, thì $\sigma_{i + j - 1}(AB) \le \sigma_i(A)\sigma_j(B)$.
3. Nếu $B$ nhận được từ ma trận $A$ cỡ $m \times n$ khi xóa tổng cộng $r$ hàng và cột, thì $\sigma_i(A) \ge \sigma_i(B) \ge \sigma_{i + r}(A)$.
:::

::: proof
Phần 1. Đặt $p = \min(m, n)$. Nếu $i + j - 1 > p$, vế trái bằng $0$. Trường hợp còn lại, $J(A + B) = J(A) + J(B)$, và @thm:wmin-weyl cùng với @lem:wmin-jordan-wielandt cho bất đẳng thức, vì $i$ và $j$ cũng không quá $p$.

Phần 2. Hạng của $AB$ không quá $n$ và không quá $q$. Vậy nếu $i > n$ hoặc $j > q$, cả hai vế bằng $0$. Cho $i \le n$ và $j \le q$. Cho $v_1, \dots, v_n$ là một cơ sở riêng trực chuẩn của $A^*A$ như trong chứng minh vừa rồi, cho $P$ là [[orthogonal-projection|phép chiếu trực giao]] lên bao tuyến tính của $v_1, \dots, v_{i - 1}$, và đặt $A' = AP$. Khi đó $A'$ có hạng không quá $i - 1$. Với mỗi $x$, vectơ $y = (I - P)x$ nằm trong bao tuyến tính của $v_i, \dots, v_n$ và có $\lVert y \rVert \le \lVert x \rVert$. Vậy $\lVert (A - A')x \rVert^2 = y^*A^*Ay \le \sigma_i(A)^2 \lVert x \rVert^2$ theo @lem:wmin-rayleigh, và $\lVert A - A' \rVert \le \sigma_i(A)$. Tương tự, $B$ có một ma trận $B'$ có hạng không quá $j - 1$ với $\lVert B - B' \rVert \le \sigma_j(B)$. Ma trận
$$ F = AB - (A - A')(B - B') = A'B + (A - A')B' $$
có hạng không quá $i + j - 2$. Theo @lem:wmin-low-rank, $\sigma_{i + j - 1}(AB) \le \lVert (A - A')(B - B') \rVert \le \sigma_i(A)\sigma_j(B)$, vì $\lVert XY \rVert \le \lVert X \rVert \lVert Y \rVert$ với chuẩn toán tử.

Phần 3. Cho $B$ là $A$ đã bỏ cột $c$. Khi đó $B^*B$ là $A^*A$ đã bỏ hàng $c$ và cột $c$, tức là một ma trận nén của $A^*A$. Theo @thm:wmin-interlacing, $\lambda_i(A^*A) \ge \lambda_i(B^*B) \ge \lambda_{i + 1}(A^*A)$ với $i \le n - 1$, nên $\sigma_i(A) \ge \sigma_i(B) \ge \sigma_{i + 1}(A)$. Với $i \ge n$, các số $\sigma_i(B)$ và $\sigma_{i + 1}(A)$ bằng $0$, và $\sigma_i(A) \ge 0$. Nếu $B$ là $A$ đã bỏ một hàng, thì $B^*$ là $A^*$ đã bỏ một cột, và $\sigma_i(A^*) = \sigma_i(A)$ theo @lem:wmin-jordan-wielandt. Với $r$ lần xóa, ta xóa mỗi lần một hàng hoặc một cột rồi cộng các bước lại.
:::

::: corollary cor:wmin-singular-sum (Tổng các giá trị kỳ dị) {lean="none: Mathlib không có định lý nào về thứ tự của các giá trị kỳ dị"}
Với các ma trận phức $A$ và $B$ cỡ $m \times n$ và với $k \le \min(m, n)$,
$$ \sum_{i = 1}^k \sigma_i(A + B) \le \sum_{i = 1}^k \sigma_i(A) + \sum_{i = 1}^k \sigma_i(B) . $$
:::

::: proof
Áp dụng @cor:wmin-fan-sum cho $J(A) + J(B) = J(A + B)$, và dùng @lem:wmin-jordan-wielandt.
:::

Đây là bất đẳng thức tam giác. Ngoài ra $\sigma_i(cA) = |c| \, \sigma_i(A)$ với một số $c$, và $\sigma_1(A) = \lVert A \rVert > 0$ với $A \ne 0$. Vậy tổng của $k$ giá trị kỳ dị lớn nhất là một chuẩn trên các ma trận, gọi là chuẩn Ky Fan. Chương 5 nghiên cứu các chuẩn này.

::: check chk:wmin-congruence
1. Cho $A = \operatorname{diag}(2, -3)$ và $S = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Hãy tìm các trị riêng của $S^*AS$ và so chúng với @thm:wmin-ostrowski.
2. Hãy tìm các trị riêng của $J(A)$ với $A = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.
3. Xóa hàng đầu của $A = \operatorname{diag}(3, 2, 1)$. Hãy kiểm tra phần 3 của @thm:wmin-singular cho ma trận $2 \times 3$ còn lại.
:::
