---
title: Một dạng ma trận của bất đẳng thức giữa trung bình cộng và trung bình nhân
source: content/A17-matrix-analysis/05-invariant-norms/08-uinv-agm.md
source_hash: "854a1be7"
translator: agent
reviewed_by: ""
---

Với các số phức $a$ và $b$ ta có $2|\bar ab| \le |a|^2 + |b|^2$, vì $(|a| - |b|)^2 \ge 0$. Với ma trận, tích $A^*B$ thay cho $\bar ab$, và $AA^* + BB^*$ thay cho $|a|^2 + |b|^2$. Khi đó bất đẳng thức đúng cho từng giá trị kỳ dị. Chứng minh dùng một ma trận khối và một phép đổi dấu.

::: theorem thm:uinv-agm (Bất đẳng thức giữa trung bình cộng và trung bình nhân cho ma trận) {lean="none: Mathlib không có giá trị kỳ dị của một ma trận phức và không có định lý về các trị riêng đơn điệu"}
Cho $A, B \in M_n$. Khi đó
$$ 2\sigma_j(A^*B) \le \lambda_j(AA^* + BB^*) \qquad (j = 1, \dots, n) . $$
:::

::: proof
Cho $X = (A \ B)$ là ma trận cỡ $n \times 2n$ với các khối $A$ và $B$, và cho $S = \operatorname{diag}(I_n, -I_n)$. Khi đó
$$ X^*X = \begin{pmatrix} A^*A & A^*B \\ B^*A & B^*B \end{pmatrix} , \qquad SX^*XS = \begin{pmatrix} A^*A & -A^*B \\ -B^*A & B^*B \end{pmatrix} . $$
Vậy $X^*X - SX^*XS = 2J(A^*B)$, với $J(A^*B) = \begin{pmatrix} 0 & A^*B \\ B^*A & 0 \end{pmatrix}$ như ở Chương 2. Ma trận $SX^*XS = (XS)^*(XS)$ nửa xác định dương. Do đó $2J(A^*B) \preceq X^*X$, và @prop:wmin-monotone cho $\lambda_j(2J(A^*B)) \le \lambda_j(X^*X)$ với mỗi $j$.

Cho $j \le n$. Theo @lem:wmin-jordan-wielandt, $\lambda_j(J(A^*B)) = \sigma_j(A^*B)$, nên vế trái là $2\sigma_j(A^*B)$. Ở vế phải, $\lambda_j(X^*X) = \sigma_j(X)^2$ theo định nghĩa của các giá trị kỳ dị. Cùng bổ đề đó cho $\sigma_j(X) = \sigma_j(X^*)$, và $\sigma_j(X^*)^2 = \lambda_j(XX^*)$, vì $X^*$ có $n$ cột. Cuối cùng $XX^* = AA^* + BB^*$.
:::

Ma trận $AA^* + BB^*$ nửa xác định dương, nên các trị riêng của nó là các giá trị kỳ dị của nó. Khi đó phần 1 của @lem:uinv-gauge-monotone cho dạng theo chuẩn.

::: corollary cor:uinv-agm-norms (Bất đẳng thức theo chuẩn) {lean="none: Mathlib không có chuẩn bất biến unita"}
Với $A, B \in M_n$ và mọi hàm cỡ đối xứng $\Phi$,
$$ 2\lVert A^*B \rVert_\Phi \le \lVert AA^* + BB^* \rVert_\Phi . $$
:::

::: proof
Theo @thm:uinv-agm, $2\sigma_j(A^*B) \le \sigma_j(AA^* + BB^*)$ với mỗi $j$. Phần 1 của @lem:uinv-gauge-monotone cho $\Phi(2\sigma(A^*B)) \le \Phi(\sigma(AA^* + BB^*))$.
:::

Với chuẩn toán tử, hệ quả cho $2\lVert A^*B \rVert \le \lVert AA^* + BB^* \rVert$. Vế phải có thể nhỏ hơn nhiều so với $\lVert A \rVert^2 + \lVert B \rVert^2 = \lVert AA^* \rVert + \lVert BB^* \rVert$, là cận mà bất đẳng thức tam giác cho. Với $A = \operatorname{diag}(1, 0)$ và $B = \operatorname{diag}(0, 1)$ ta có $A^*B = 0$ và $AA^* + BB^* = I$, với chuẩn bằng $1$, trong khi $\lVert A \rVert^2 + \lVert B \rVert^2 = 2$.

::: check chk:uinv-agm
1. Kiểm tra @thm:uinv-agm với $A = \operatorname{diag}(1, 2)$ và $B = \operatorname{diag}(3, 1)$.
2. Định lý nói gì khi $n = 1$?
3. Vì sao $(XS)^*(XS) = SX^*XS$?
:::
