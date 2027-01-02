---
title: Một xấp xỉ tốt nhất cho nhiều chuẩn
source: content/A17-matrix-analysis/05-invariant-norms/01-uinv-opening.md
source_hash: "33658101"
translator: agent
reviewed_by: ""
---

Cho $A = \operatorname{diag}(3, 1)$. Ta tìm một ma trận $B$ có hạng không quá $1$ và gần $A$ nhất có thể. Khoảng cách là $\lVert A - B \rVert$ với một chuẩn trên $M_2$, và ta thử ba chuẩn. Chuẩn toán tử là $\lVert X \rVert = \sigma_1(X)$, theo @eq:wmin-sigma-bounds. Chuẩn Frobenius là $\lVert X \rVert_F = (\sum_{i, j} |x_{ij}|^2)^{1/2}$, và $\lVert X \rVert_F^2 = \operatorname{tr} X^*X = \sigma_1(X)^2 + \sigma_2(X)^2$. Chuẩn vết là $\sigma_1(X) + \sigma_2(X)$. Cả ba đều là hàm của các giá trị kỳ dị.

Trước hết là một cận dưới. Nếu $B$ có hạng không quá $1$, thì $\sigma_2(B) = 0$. Phần 1 của @thm:wmin-singular với $i = 2$ và $j = 1$ cho
$$ 1 = \sigma_2(A) = \sigma_2(B + (A - B)) \le \sigma_2(B) + \sigma_1(A - B) = \sigma_1(A - B) . $$
Vậy khoảng cách ít nhất bằng $1$ trong mỗi chuẩn của ba chuẩn, vì mỗi chuẩn ấy ít nhất bằng $\sigma_1(X)$. Ma trận $B_0 = \operatorname{diag}(3, 0)$ có hạng $1$, và $A - B_0 = \operatorname{diag}(0, 1)$ có các giá trị kỳ dị $1$ và $0$. Chuẩn của nó bằng $1$ trong cả ba chuẩn. Vậy $B_0$ là một ma trận gần nhất có hạng không quá $1$ trong cả ba chuẩn, và khoảng cách bằng $1$ trong mỗi chuẩn.

Theo chuẩn toán tử, $B_0$ không phải là ma trận gần nhất duy nhất. Với $B_t = \operatorname{diag}(t, 0)$ ta được $\lVert A - B_t \rVert = \max(|3 - t|, 1)$. Số này bằng $1$ với mỗi $t$ thỏa mãn $2 \le t \le 4$. Theo chuẩn Frobenius, khoảng cách đến $B_t$ là $\sqrt{(3 - t)^2 + 1}$, và theo chuẩn vết nó là $|3 - t| + 1$. Hai khoảng cách này chỉ bằng $1$ tại $t = 3$. @fig:uinv-lowrank cho thấy ba đường cong.

Ba chuẩn không phải lúc nào cũng thống nhất với nhau. So sánh $X = \operatorname{diag}(3, 0)$ và $Y = \operatorname{diag}(2.5, 2.5)$:

| Chuẩn | $X$ | $Y$ |
| --- | --- | --- |
| toán tử | $3$ | $2.5$ |
| Frobenius | $3$ | $\sqrt{12.5} \approx 3.536$ |
| vết | $3$ | $5$ |

Theo chuẩn toán tử, $X$ là ma trận lớn hơn, còn theo hai chuẩn kia $Y$ là ma trận lớn hơn. Mục 5.3 chỉ ra khi nào một ma trận nhỏ hơn một ma trận khác trong mọi chuẩn như vậy cùng một lúc.

Ba chuẩn có điểm chung gì? Cho $U$ và $V$ là unita. Khi đó $(UAV)^*(UAV) = V^*A^*AV = V^{-1}(A^*A)V$ đồng dạng với $A^*A$, nên nó có cùng các trị riêng. Do đó $\sigma(UAV) = \sigma(A)$, trong đó $\sigma(A) = (\sigma_1(A), \dots, \sigma_n(A))$ là danh sách các giá trị kỳ dị. Một chuẩn chỉ phụ thuộc vào $\sigma(A)$ thỏa mãn $N(UAV) = N(A)$ với mọi ma trận unita $U$ và $V$. Một chuẩn như vậy được gọi là một chuẩn bất biến unita. Điều ngược lại cũng đúng: nếu $N(UAV) = N(A)$ với mọi ma trận unita $U$ và $V$, thì phân tích giá trị kỳ dị $A = U\operatorname{diag}(\sigma(A))V$ cho $N(A) = N(\operatorname{diag}(\sigma(A)))$. Vậy một chuẩn bất biến unita chỉ phụ thuộc vào các giá trị kỳ dị. Mục 5.2 tìm mọi hàm của $\sigma(A)$ là chuẩn. Các Mục 5.3 và 5.4 so sánh các chuẩn này và tìm các chuẩn đối ngẫu của chúng. Các Mục 5.5 và 5.6 dùng chúng để tìm các ma trận gần nhất, và các Mục 5.7 và 5.8 chuyển sang các tích.

Không phải mọi chuẩn thông dụng đều bất biến unita. Chuẩn $N(A) = \max_{i, j} |a_{ij}|$ cho $N(I) = 1$. Ma trận trực giao thực
$$ Q = \frac{1}{\sqrt 2} \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix} $$
thỏa mãn $N(Q) = 1/\sqrt 2$, mặc dù $Q = QI$ được tạo từ $I$ bằng một nhân tử unita.

::: check chk:uinv-opening
1. Tìm khoảng cách từ $\operatorname{diag}(3, 1)$ đến $\operatorname{diag}(2, 0)$ theo ba chuẩn.
2. Tìm $\sigma(X)$ với $X = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$, và ba chuẩn của nó.
3. Hàm $N(A) = |a_{11}| + |a_{22}|$ có phải là một chuẩn bất biến unita trên $M_2$ không?
:::
