---
title: Định lý Schur
source: content/A17-matrix-analysis/04-schur-horn/02-shor-schur.md
source_hash: "d1a06c9f"
translator: agent
reviewed_by: ""
---

Theo định lý phổ (@thm:spec-complex), viết $A = U \Lambda U^*$ với $U$ unita và $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Khi đó mỗi phần tử chéo của $A$ là một trung bình của các trị riêng với các trọng số $|u_{ij}|^2$. Các trọng số trong một hàng có tổng $1$, và các trọng số trong một cột cũng vậy. Chương 3 biến nhận xét này thành tính trội.

::: theorem thm:shor-schur (Schur) {lean="none: Mathlib có các trị riêng của một ma trận Hermite, nhưng không có tính trội"}
Cho $A \in H_n$ có đường chéo $d = (a_{11}, \dots, a_{nn})$. Cho $A = U \Lambda U^*$ với $U$ unita và $\Lambda = \operatorname{diag}(\lambda(A))$. Khi đó ma trận $D$ có các phần tử $d_{ij} = |u_{ij}|^2$ là ngẫu nhiên kép, $d = D\lambda(A)$, và do đó
$$ d \prec \lambda(A) . $$
:::

::: proof
Phần tử $(i, i)$ của $U \Lambda U^*$ là
$$ a_{ii} = \sum_{j = 1}^n u_{ij} \lambda_j \overline{u_{ij}} = \sum_{j = 1}^n |u_{ij}|^2 \lambda_j , $$
nên $d = D\lambda(A)$. Các phần tử của $D$ đều $\ge 0$. Tổng của hàng $i$ của $D$ là bình phương độ dài của hàng $i$ của $U$, và tổng này bằng $1$ vì $UU^* = I$. Tổng của cột $j$ là bình phương độ dài của cột $j$ của $U$, và tổng này bằng $1$ vì $U^*U = I$. Vậy $D$ là ngẫu nhiên kép, và @thm:majz-doubly-stochastic cho $d \prec \lambda(A)$.
:::

Các ma trận $D$ của chứng minh có một tên riêng. Một ma trận có dạng $(|u_{ij}|^2)$ với $U$ unita là một **ma trận ngẫu nhiên unita**. Chứng minh cho thấy mỗi ma trận ngẫu nhiên unita là ngẫu nhiên kép. Với $n = 2$, chiều đảo đúng: mỗi ma trận ngẫu nhiên kép cỡ $2 \times 2$ có dạng $\begin{pmatrix} t & 1 - t \\ 1 - t & t \end{pmatrix}$ với $0 \le t \le 1$, và nó đến từ phép quay với $\cos^2 \theta = t$. Với $n = 3$, chiều đảo sai, như @sec:shor-pinching chỉ ra.

Định lý cho $a_{11} + \dots + a_{kk} \le \lambda_1(A) + \dots + \lambda_k(A)$, và cùng cận đó cho $k$ phần tử chéo bất kỳ. Với $k = 1$, đây là cận $a_{ii} \le \lambda_1(A)$ của @sec:shor-opening. Với $n \ge 4$, các cận với $k = 2$ nói nhiều hơn. Lấy các trị riêng $(2, 1, 1, 0)$ và danh sách $d = (2, 2, 0, 0)$. Mỗi phần tử của $d$ nằm trong $[0, 2]$, và tổng toàn bộ là $4$. Nhưng $d_1 + d_2 = 4 > 3 = \lambda_1 + \lambda_2$, nên không có ma trận Hermite nào với các trị riêng này có đường chéo $d$.

Các tổng riêng của đường chéo cũng suy ra từ nguyên lý cực đại Ky Fan. Với $E = (e_1, \dots, e_k)$, ta có $a_{11} + \dots + a_{kk} = \operatorname{tr}(E^*AE)$, và @eq:wmin-ky-fan chặn vết này. Chứng minh ở trên cho nhiều hơn: nó viết đường chéo thành $D\lambda(A)$ với một ma trận $D$ thuộc một loại đặc biệt.

Với một ma trận không Hermite, ta so sánh độ lớn của các phần tử chéo với các giá trị kỳ dị. Nhắc lại từ @sec:majz-weak rằng $x \prec_w y$ nghĩa là $S_k(x) \le S_k(y)$ với $k = 1, \dots, n$, không có điều kiện nào về các tổng toàn bộ.

::: proposition prop:shor-singular-diagonal (Đường chéo và các giá trị kỳ dị) {lean="none: Mathlib chỉ có phân tích giá trị kỳ dị ở các dạng đặc biệt, và không có tính trội"}
Cho $A$ là một ma trận phức cỡ $n \times n$. Khi đó
$$ (|a_{11}|, \dots, |a_{nn}|) \prec_w (\sigma_1(A), \dots, \sigma_n(A)) . $$
:::

::: proof
Theo @cor:spec-svd, $A = U \Sigma V^*$ với $U$ và $V$ unita và $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_n)$, trong đó $\sigma_j = \sigma_j(A)$. Khi đó $a_{ii} = \sum_j u_{ij} \sigma_j \overline{v_{ij}}$, và bất đẳng thức tam giác cho
$$ |a_{ii}| \le \sum_{j = 1}^n |u_{ij}| \, |v_{ij}| \, \sigma_j . $$
Cho $S$ là ma trận có các phần tử $s_{ij} = |u_{ij}| \, |v_{ij}|$. Theo bất đẳng thức $pq \le (p^2 + q^2)/2$ với $p, q$ thực, tổng của hàng $i$ của $S$ nhiều nhất bằng
$$ \frac12 \sum_{j = 1}^n \big( |u_{ij}|^2 + |v_{ij}|^2 \big) = \frac12 (1 + 1) = 1 , $$
vì các hàng của $U$ và của $V$ là các vectơ đơn vị. Tương tự, mỗi tổng cột nhiều nhất bằng $1$. Vậy $S$ là dưới ngẫu nhiên kép. Danh sách $\sigma = (\sigma_1, \dots, \sigma_n)$ có các phần tử $\ge 0$, nên $S\sigma \prec_w \sigma$ theo @thm:majz-weak.

Đặt $x = (|a_{11}|, \dots, |a_{nn}|)$ và $u = S\sigma$, sao cho $x_i \le u_i$ với mỗi $i$. Tổng của $k$ phần tử lớn nhất của $x$ là tổng của các $x_i$ trên một tập $K$ nào đó gồm $k$ chỉ số. Nó nhiều nhất bằng tổng của các $u_i$ trên $K$, và tổng này nhiều nhất bằng $S_k(u)$. Vậy $S_k(x) \le S_k(u) \le S_k(\sigma)$ với mỗi $k$.
:::

Ma trận $S$ không nhất thiết là ngẫu nhiên kép, và thứ tự $\prec_w$ không thể trở thành $\prec$. Với $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, đường chéo là $(0, 0)$ và các giá trị kỳ dị là $1$ và $0$. Ở đây ta có thể lấy $U = I$ và $V = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, và khi đó $S = 0$.

::: check chk:shor-schur
1. $(5/2, 1, 1/2)$ có phải là đường chéo của một ma trận Hermite có các trị riêng $3, 1, 0$ không? Còn $(5/2, 3/2, 0)$? Còn $(7/2, 1/2, 0)$?
2. Tìm ma trận ngẫu nhiên unita của $U = \frac{1}{\sqrt 2}\begin{pmatrix} 1 & 1 \\ i & -i \end{pmatrix}$.
3. Kiểm tra mệnh đề với $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, có các giá trị kỳ dị là $\sqrt 2 + 1$ và $\sqrt 2 - 1$.
:::
