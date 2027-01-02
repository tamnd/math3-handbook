---
title: Các ma trận gần nhất
source: content/A17-matrix-analysis/05-invariant-norms/06-uinv-nearest.md
source_hash: "f7105d54"
translator: agent
reviewed_by: ""
---

Một số phức $z = e^{i\theta}r$ với $r \ge 0$ gần $e^{i\theta}$ nhất trong các số có giá trị tuyệt đối bằng $1$, và xa $-e^{i\theta}$ nhất. Phân tích cực $A = UP$ của @thm:spec-polar là dạng ma trận của $z = e^{i\theta}r$, với $U$ unita và $P = (A^*A)^{1/2}$ nửa xác định dương. Trong mục này, nhân tử $U$ đóng vai trò của $e^{i\theta}$, trong mọi chuẩn bất biến unita. Ta viết $\mathbf{1} = (1, \dots, 1) \in \mathbb{R}^n$.

::: theorem thm:uinv-nearest-unitary (Ma trận unita gần nhất) {lean="none: Mathlib không có phân tích cực của một ma trận"}
Cho $A \in M_n$, và cho $A = UP$ với $U$ unita và $P = (A^*A)^{1/2}$. Với mọi ma trận unita $W \in M_n$ và mọi hàm cỡ đối xứng $\Phi$,
$$ \lVert A - U \rVert_\Phi \le \lVert A - W \rVert_\Phi \le \lVert A + U \rVert_\Phi . $$
:::

::: proof
Ma trận $P$ nửa xác định dương với $P^2 = A^*A$, nên các trị riêng của nó là $\sigma_1(A), \dots, \sigma_n(A)$. Bây giờ $A - U = U(P - I)$, nên $\sigma(A - U) = \sigma(P - I)$. Ma trận Hermite $P - I$ có các trị riêng $\sigma_i(A) - 1$, và như trong chứng minh của @thm:uinv-hermitian, các giá trị kỳ dị của nó là các số $|\sigma_i(A) - 1|$ theo thứ tự giảm dần. Vậy $\lVert A - U \rVert_\Phi = \Phi(\sigma(A) - \mathbf{1})$. Vì $W^*W = I$, ta có $\sigma(W) = \mathbf{1}$, và @thm:uinv-mirsky cho
$$ \lVert A - U \rVert_\Phi = \Phi(\sigma(A) - \sigma(W)) \le \lVert A - W \rVert_\Phi . $$

Với cận trên, $A + U = U(P + I)$, và $P + I$ có các trị riêng $\sigma_i(A) + 1 > 0$. Vậy $\sigma(A + U) = \sigma(A) + \mathbf{1}$. Như trong chứng minh của @thm:uinv-von-neumann, $\sigma(A - W) \prec_w \sigma(A) + \sigma(-W) = \sigma(A) + \mathbf{1}$. Theo phần 2 của @lem:uinv-gauge-monotone, $\lVert A - W \rVert_\Phi \le \Phi(\sigma(A) + \mathbf{1}) = \lVert A + U \rVert_\Phi$.
:::

Nếu $A$ khả nghịch, thì $U = AP^{-1}$ là duy nhất. Nếu $A$ suy biến, thì có nhiều phân tích cực, và mỗi phân tích cho một ma trận unita gần nhất.

::: example ex:uinv-nearest-singular (Nhiều ma trận unita gần nhất)
Cho $A = \begin{pmatrix} 2 & 0 \\ 0 & 0 \end{pmatrix}$. Khi đó $P = A$, và $A = U_\theta P$ với mỗi $U_\theta = \operatorname{diag}(1, e^{i\theta})$ với $\theta$ thực. Hiệu $A - U_\theta = \operatorname{diag}(1, -e^{i\theta})$ có các giá trị kỳ dị $1, 1$. Vậy mọi ma trận $U_\theta$ ở cùng một khoảng cách đến $A$, và theo định lý, chúng đều là các ma trận unita gần nhất trong mọi chuẩn bất biến unita. Các ma trận xa nhất là các ma trận $-U_\theta$, với $\sigma(A + U_\theta) = (3, 1)$.
:::

Với một ma trận thực $A$ cỡ $2 \times 2$ có $\det A > 0$, nhân tử cực $U$ là một phép quay. Thật vậy, $P$ là thực, vì nó là căn bậc hai dương của ma trận thực $A^TA$. Vậy $U = AP^{-1}$ là trực giao thực, và $\det U = \det A/\det P > 0$. @fig:uinv-nearest cho thấy khoảng cách từ một ma trận như vậy đến mọi phép quay.

::: figure fig:uinv-nearest {fig=a17-uinv-nearest width=0.95}
Khoảng cách từ $A = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$ đến phép quay $R(\theta)$ một góc $\theta$, theo chuẩn toán tử (xanh dương) và chuẩn Frobenius (cam). Đường thẳng đứng đánh dấu góc của nhân tử cực $U$, nơi cả hai đường cong có giá trị nhỏ nhất. Các đường nét đứt ở các độ cao $\lVert A - U \rVert = \sigma_1(A) - 1$ và $\lVert A + U \rVert = \sigma_1(A) + 1$. Hãy để ý rằng giá trị lớn nhất ở $-U$, cách nửa vòng, như @thm:uinv-nearest-unitary nói.
:::

Tìm ma trận Hermite gần nhất thì dễ hơn, và chứng minh chỉ dùng bất đẳng thức tam giác.

::: proposition prop:uinv-nearest-hermitian (Ma trận Hermite gần nhất) {lean="none: Mathlib không có chuẩn bất biến unita"}
Cho $A \in M_n$ và $H = (A + A^*)/2$. Với mọi $X \in H_n$ và mọi hàm cỡ đối xứng $\Phi$,
$$ \lVert A - H \rVert_\Phi \le \lVert A - X \rVert_\Phi . $$
:::

::: proof
Đặt $Y = A - X$. Vì $X^* = X$, ta có $Y - Y^* = A - A^*$, nên $A - H = (A - A^*)/2 = (Y - Y^*)/2$. Theo @lem:wmin-jordan-wielandt, $\sigma(Y^*) = \sigma(Y)$, nên $\lVert Y^* \rVert_\Phi = \lVert Y \rVert_\Phi$. Bất đẳng thức tam giác cho $\lVert A - H \rVert_\Phi \le (\lVert Y \rVert_\Phi + \lVert Y^* \rVert_\Phi)/2 = \lVert A - X \rVert_\Phi$.
:::

Phần Hermite $(X + X^*)/2$ là dạng ma trận của phần thực của một số. Các trị riêng của nó bị chặn bởi các giá trị kỳ dị của $X$, cũng như $\operatorname{Re} z \le |z|$. Bạn cần cận này trong @exr:uinv-p-less-one.

::: lemma lem:uinv-real-part (Phần Hermite) {lean="none: Mathlib không có định lý Courant-Fischer cho các ma trận phức"}
Cho $X \in M_n$. Khi đó $\lambda_j((X + X^*)/2) \le \sigma_j(X)$ với $j = 1, \dots, n$.
:::

::: proof
Đặt $R = (X + X^*)/2$. Với một vectơ đơn vị $x$, $x^*Rx = \operatorname{Re}(x^*Xx) \le |x^*Xx| \le \lVert Xx \rVert$, theo bất đẳng thức của Cauchy và Schwarz. Vậy với mỗi không gian con $S$ có số chiều $j$,
$$ \min_{x \in S, \, \lVert x \rVert = 1} x^*Rx \le \min_{x \in S, \, \lVert x \rVert = 1} \lVert Xx \rVert = \Big( \min_{x \in S, \, \lVert x \rVert = 1} x^*(X^*X)x \Big)^{1/2} . $$
Lấy giá trị lớn nhất trên $S$. Theo @eq:wmin-courant-fischer cho $R$ và cho $X^*X$, vế trái trở thành $\lambda_j(R)$ và vế phải trở thành $\lambda_j(X^*X)^{1/2} = \sigma_j(X)$.
:::

::: check chk:uinv-nearest
1. Tìm một ma trận unita gần nhất với $\operatorname{diag}(3, -2)$, và khoảng cách của nó theo chuẩn Frobenius.
2. Tìm ma trận Hermite gần nhất với $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ mà @prop:uinv-nearest-hermitian cho, và các giá trị kỳ dị của hiệu.
3. Cho $A = 2I_n$. Với $W$ unita, $\lVert A - W \rVert$ nằm giữa hai số nào?
:::
