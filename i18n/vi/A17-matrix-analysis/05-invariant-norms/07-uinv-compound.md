---
title: Ma trận phức hợp và tích
source: content/A17-matrix-analysis/05-invariant-norms/07-uinv-compound.md
source_hash: "df23ea95"
translator: agent
reviewed_by: ""
---

Các trị riêng của một ma trận và các giá trị kỳ dị của nó là hai danh sách khác nhau. Với $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, các trị riêng là $0, 0$ và các giá trị kỳ dị là $1, 0$. Tuy vậy hai danh sách có liên hệ với nhau. Định thức cho một liên hệ: $|\det A|^2 = \det A^*A$, nên $|\lambda_1 \cdots \lambda_n| = \sigma_1 \cdots \sigma_n$. Chuẩn toán tử cho một liên hệ khác: một vectơ riêng $x$ với $\lVert x \rVert = 1$ cho $|\lambda| = \lVert Ax \rVert \le \sigma_1$, theo @eq:wmin-sigma-bounds. Trong mục này ta lấp khoảng trống giữa hai liên hệ đó bằng các ma trận gồm các định thức con. Không chứng minh nào trong mục này dùng các Mục 5.1 đến 5.6. Chỉ nhận xét sau @thm:uinv-horn-product dùng Mục 5.3.

Cho $A$ là một ma trận cỡ $m \times n$ và $1 \le k \le \min(m, n)$. Với các tập $S \subseteq \{1, \dots, m\}$ và $T \subseteq \{1, \dots, n\}$ có $k$ phần tử, $A[S, T]$ là ma trận cỡ $k \times k$ gồm các phần tử của $A$ ở các hàng $S$ và các cột $T$. Ta liệt kê các tập có $k$ phần tử theo thứ tự từ điển. Một tập $S = \{s_1 < \dots < s_k\}$ đứng trước $T = \{t_1 < \dots < t_k\}$ khi $s_r < t_r$ tại vị trí $r$ đầu tiên mà hai danh sách khác nhau. Với $k = 2$ và $n = 3$, thứ tự là $\{1, 2\}, \{1, 3\}, \{2, 3\}$.

Ta gọi ma trận $C_k(A)$ cỡ $\binom{m}{k} \times \binom{n}{k}$ có phần tử $\det A[S, T]$ ở hàng $S$ và cột $T$ là **ma trận phức hợp** thứ $k$ của $A$. Theo @prop:wedge-compound, nó là ma trận của ánh xạ $\Lambda^kA$ trên các lũy thừa ngoài, trong các cơ sở $e_S$ được liệt kê theo thứ tự này. Vậy $C_1(A) = A$, và $C_n(A) = (\det A)$ với một ma trận vuông $A$ cỡ $n$.

::: proposition prop:uinv-compound (Các ma trận phức hợp) {lean="none: Mathlib có cơ sở của một lũy thừa ngoài, nhưng không có ma trận phức hợp của một ma trận"}
Cho $1 \le k$, với $k$ không vượt quá mỗi cỡ ở dưới.

1. $C_k(AB) = C_k(A)C_k(B)$ với một ma trận $A$ cỡ $m \times n$ và một ma trận $B$ cỡ $n \times q$.
2. $C_k(A^*) = C_k(A)^*$, và $C_k(I_n)$ là ma trận đơn vị.
3. Nếu $U \in M_n$ là unita, thì $C_k(U)$ là unita.
4. Nếu $T \in M_n$ là tam giác trên, thì $C_k(T)$ là tam giác trên, và phần tử chéo của nó ở hàng $S = \{s_1 < \dots < s_k\}$ là $t_{s_1s_1} \cdots t_{s_ks_k}$. Nếu $T$ là ma trận chéo, thì $C_k(T)$ là ma trận chéo.
5. Nếu $A \in M_n$ có các trị riêng $\lambda_1, \dots, \lambda_n$, tính cả bội, thì các trị riêng của $C_k(A)$, tính cả bội, là $\binom{n}{k}$ tích $\lambda_{s_1} \cdots \lambda_{s_k}$ với $s_1 < \dots < s_k$.
6. Các giá trị kỳ dị của $C_k(A)$ với $A \in M_n$ là các tích $\sigma_{s_1}(A) \cdots \sigma_{s_k}(A)$ với $s_1 < \dots < s_k$. Nói riêng $\sigma_1(C_k(A)) = \sigma_1(A) \cdots \sigma_k(A)$.
7. Cho $A \in M_n$ và $Av_j = \lambda_jv_j$ với $j = 1, \dots, k$, và cho $X$ là ma trận cỡ $n \times k$ có các cột $v_1, \dots, v_k$. Khi đó cột $C_k(X)$ thỏa mãn $C_k(A)C_k(X) = \lambda_1 \cdots \lambda_k \, C_k(X)$, và $C_k(X) \ne 0$ khi và chỉ khi $\operatorname{rank} X = k$.
:::

::: proof
Phần 1 là quy tắc tích của @prop:wedge-compound.

Phần 2. Ma trận $A^*[S, T]$ là $(A[T, S])^*$, và $\det Y^* = \overline{\det Y}$. Vậy phần tử $(S, T)$ của $C_k(A^*)$ là liên hợp của phần tử $(T, S)$ của $C_k(A)$. Với ma trận đơn vị, $I[S, S] = I_k$ có định thức $1$. Nếu $S \ne T$, chọn $s \in S$ với $s \notin T$. Hàng của $I[S, T]$ đến từ $s$ là $0$, nên $\det I[S, T] = 0$.

Phần 3. Theo phần 1 và phần 2, $C_k(U)^*C_k(U) = C_k(U^*U) = C_k(I_n) = I$.

Phần 4. Cho $S = \{s_1 < \dots < s_k\}$ đứng sau $R = \{r_1 < \dots < r_k\}$, và cho $p$ là vị trí đầu tiên mà $s_p \ne r_p$, nên $s_p > r_p$. Trong $T[S, R]$, lấy một hàng $i \ge p$ và một cột $j \le p$. Khi đó $s_i \ge s_p > r_p \ge r_j$, nên phần tử $t_{s_ir_j}$ bằng $0$. Do đó $p$ cột đầu của $T[S, R]$ chỉ có các phần tử khác $0$ ở $p - 1$ hàng đầu. Các $p$ cột này nằm trong một không gian có số chiều $p - 1$, nên chúng phụ thuộc tuyến tính, và $\det T[S, R] = 0$. Vậy các phần tử của $C_k(T)$ ở dưới đường chéo bằng $0$. Ma trận $T[S, S]$ là tam giác trên với đường chéo $t_{s_1s_1}, \dots, t_{s_ks_k}$, và điều này cho các phần tử chéo. Nếu $T$ là ma trận chéo, thì $T$ và $T^*$ là tam giác trên, nên theo phần 2, cả $C_k(T)$ và $C_k(T)^*$ đều là tam giác trên.

Phần 5. Theo @thm:spec-schur, $A = QTQ^*$ với $Q$ unita và $T$ tam giác trên. Đa thức đặc trưng của $T$ là $\prod_i (t - t_{ii})$, nên đường chéo của $T$ là $\lambda_1, \dots, \lambda_n$ theo một thứ tự nào đó. Theo các phần 1 đến 3, $C_k(A) = C_k(Q)C_k(T)C_k(Q)^{-1}$. Vậy $C_k(A)$ có cùng các trị riêng như ma trận tam giác trên $C_k(T)$, tức là các phần tử chéo của nó, và phần 4 cho các phần tử này.

Phần 6. Theo @cor:spec-svd, $A = U\Sigma V^*$ với $U, V$ unita và $\Sigma = \operatorname{diag}(\sigma_1(A), \dots, \sigma_n(A))$. Theo các phần 1 đến 4, $C_k(A) = C_k(U)C_k(\Sigma)C_k(V)^*$, trong đó $C_k(U)$ và $C_k(V)$ là unita và $D = C_k(\Sigma)$ là ma trận chéo với các phần tử $\sigma_{s_1}(A) \cdots \sigma_{s_k}(A) \ge 0$. Khi đó $C_k(A)^*C_k(A) = C_k(V)D^2C_k(V)^*$ có các trị riêng $(\sigma_{s_1}(A) \cdots \sigma_{s_k}(A))^2$. Các căn bậc hai của chúng là các giá trị kỳ dị. Vì $s_r \ge r$ và các $\sigma_i(A)$ giảm, mỗi tích nhiều nhất bằng $\sigma_1(A) \cdots \sigma_k(A)$, và đó là tích với $S = \{1, \dots, k\}$.

Phần 7. Cột $j$ của $AX$ là $\lambda_jv_j$, nên $AX = X\Lambda$ với $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_k)$. Theo phần 1, $C_k(A)C_k(X) = C_k(AX) = C_k(X)C_k(\Lambda)$, và $C_k(\Lambda)$ là ma trận cỡ $1 \times 1$ $(\det \Lambda) = (\lambda_1 \cdots \lambda_k)$. Các phần tử của $C_k(X)$ là các số $\det X[S, \{1, \dots, k\}]$. Nếu $\operatorname{rank} X = k$, thì $X$ có $k$ hàng độc lập tuyến tính, và định thức con của các hàng này khác $0$. Nếu $\operatorname{rank} X < k$, thì mỗi $k$ hàng của $X$ đều phụ thuộc tuyến tính, và mỗi định thức con bằng $0$.
:::

Phần 7 nói rằng các định thức con của $k$ vectơ riêng tạo thành một vectơ riêng của $C_k(A)$ khi các vectơ riêng này độc lập tuyến tính. Chương 9 dùng điều này cho các ma trận dương toàn phần.

::: example ex:uinv-compound-three (Một ma trận phức hợp thứ hai)
Cho
$$ M = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix} . $$
Với các tập $\{1, 2\}, \{1, 3\}, \{2, 3\}$ theo thứ tự này, chín định thức con cho
$$ C_2(M) = \begin{pmatrix} 3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3 \end{pmatrix} . $$
Ví dụ, phần tử ở hàng $\{1, 3\}$ và cột $\{1, 2\}$ là $\det \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix} = 2$. Các trị riêng của $M$ là $2 + \sqrt 2$, $2$ và $2 - \sqrt 2$. Các tích từng cặp của chúng là $4 + 2\sqrt 2$, $4 - 2\sqrt 2$ và $(2 + \sqrt 2)(2 - \sqrt 2) = 2$. Đây là các trị riêng của $C_2(M)$, như phần 5 nói: tổng của chúng là $10 = \operatorname{tr} C_2(M)$, và tích của chúng là $16 = \det C_2(M)$. Ở đây $M$ và $C_2(M)$ xác định dương, nên các giá trị kỳ dị của chúng là các trị riêng của chúng, và $\sigma_1(C_2(M)) = 4 + 2\sqrt 2 = \sigma_1(M)\sigma_2(M)$, như phần 6 nói.
:::

Bây giờ ta lấp khoảng trống. Ta sắp các trị riêng của $A \in M_n$ theo giá trị tuyệt đối của chúng, $|\lambda_1(A)| \ge \dots \ge |\lambda_n(A)|$, và viết $|\lambda(A)|$ cho danh sách các số $|\lambda_i(A)|$.

::: theorem thm:uinv-weyl-majorant (Weyl) {lean="none: Mathlib không có ma trận phức hợp và không có giá trị kỳ dị của một ma trận phức"}
Cho $A \in M_n$. Khi đó $|\lambda(A)| \prec_{\log} \sigma(A)$, nghĩa là
$$ |\lambda_1(A) \cdots \lambda_k(A)| \le \sigma_1(A) \cdots \sigma_k(A) \qquad (k = 1, \dots, n) , $$
với dấu bằng khi $k = n$.
:::

::: proof
Cho $1 \le k \le n$. Theo phần 5 của @prop:uinv-compound, $\mu = \lambda_1(A) \cdots \lambda_k(A)$ là một trị riêng của $C_k(A)$. Cho $y$ là một vectơ riêng với $\lVert y \rVert = 1$. Theo @eq:wmin-sigma-bounds và phần 6,
$$ |\mu| = \lVert C_k(A)y \rVert \le \sigma_1(C_k(A)) = \sigma_1(A) \cdots \sigma_k(A) . $$
Với $k = n$ ta có $|\lambda_1 \cdots \lambda_n| = |\det A|$, và $|\det A|^2 = \det A^*A = \sigma_1(A)^2 \cdots \sigma_n(A)^2$.
:::

Ta gọi @thm:uinv-weyl-majorant là **định lý trội Weyl**. Cả hai danh sách đều giảm, nên đây là quan hệ trội theo lôgarit của @def:majz-log. Cùng với @prop:majz-log cho $f(t) = t^p$, nó cho các bất đẳng thức về tổng.

::: corollary cor:uinv-weyl-sums (Tổng các lũy thừa) {lean="none: Mathlib không có giá trị kỳ dị của một ma trận phức"}
Cho $A \in M_n$ và $p > 0$. Khi đó
$$ \sum_{i = 1}^k |\lambda_i(A)|^p \le \sum_{i = 1}^k \sigma_i(A)^p \qquad (k = 1, \dots, n) . $$
:::

::: proof
Hàm $f(t) = t^p$ tăng trên $[0, \infty)$, và $f(e^t) = e^{pt}$ lồi. Theo @thm:uinv-weyl-majorant và @prop:majz-log, $|\lambda(A)|^p \prec_w \sigma(A)^p$. Cả hai danh sách đều giảm, nên các tổng riêng là các tổng của $k$ phần tử đầu.
:::

Với $p = 1$ và $k = n$, điều này cho $|\operatorname{tr} A| \le \sum_i |\lambda_i| \le \sum_i \sigma_i$. Với $p = 2$ và $k = n$, nó cho $\sum_i |\lambda_i|^2 \le \operatorname{tr} A^*A$, và đó là bất đẳng thức Schur của Chương 1. @fig:uinv-weyl so sánh hai danh sách với một ma trận ngẫu nhiên.

::: figure fig:uinv-weyl {fig=a17-uinv-weyl width=0.95}
Với một ma trận thực ngẫu nhiên $A$ cỡ $8 \times 8$ với một hạt giống ngẫu nhiên cố định, các tổng $\sum_{i \le k} \log |\lambda_i(A)|$ (xanh dương, chấm tròn) và $\sum_{i \le k} \log \sigma_i(A)$ (cam, chấm rỗng) với $k = 1, \dots, 8$. Hãy để ý rằng đường xanh dương luôn nằm dưới đường cam, như @thm:uinv-weyl-majorant nói, và hai đường gặp nhau tại $k = 8$, nơi cả hai tổng đều bằng $\log |\det A|$.
:::

Cùng phương pháp đó so sánh các giá trị kỳ dị của một tích với các giá trị kỳ dị của các nhân tử. Ta viết $\sigma(A)\sigma(B)$ cho danh sách có các phần tử $\sigma_i(A)\sigma_i(B)$. Danh sách này giảm.

::: theorem thm:uinv-horn-product (Horn) {lean="none: Mathlib không có ma trận phức hợp và không có giá trị kỳ dị của một ma trận phức"}
Cho $A, B \in M_n$. Khi đó $\sigma(AB) \prec_{\log} \sigma(A)\sigma(B)$, nghĩa là
$$ \sigma_1(AB) \cdots \sigma_k(AB) \le \sigma_1(A) \cdots \sigma_k(A) \, \sigma_1(B) \cdots \sigma_k(B) \qquad (k = 1, \dots, n) , $$
với dấu bằng khi $k = n$.
:::

::: proof
Với các ma trận $X$ và $Y$ có cỡ phù hợp, @eq:wmin-sigma-bounds cho $\lVert XYx \rVert \le \sigma_1(X)\lVert Yx \rVert \le \sigma_1(X)\sigma_1(Y)\lVert x \rVert$, nên $\sigma_1(XY) \le \sigma_1(X)\sigma_1(Y)$. Theo phần 1 và phần 6 của @prop:uinv-compound,
$$ \sigma_1(AB) \cdots \sigma_k(AB) = \sigma_1(C_k(A)C_k(B)) \le \sigma_1(C_k(A))\,\sigma_1(C_k(B)) , $$
và vế phải là tích của hai tích. Với $k = n$, cả hai vế đều bằng $|\det AB| = |\det A||\det B|$, như trong chứng minh trước.
:::

Như trước, @prop:majz-log cho $\sum_{i \le k} \sigma_i(AB)^p \le \sum_{i \le k} \sigma_i(A)^p\sigma_i(B)^p$ với $p > 0$. Cùng với định lý so sánh chuẩn của Fan ở Mục 5.3, $\lVert AB \rVert_\Phi \le \Phi(\sigma(A)\sigma(B))$ với mọi hàm cỡ đối xứng $\Phi$.

Định lý so sánh các tích, không so sánh từng giá trị kỳ dị riêng lẻ. Cận $\sigma_j(AB) \le \sigma_j(A)\sigma_j(B)$ nói chung là sai. Với $A = \operatorname{diag}(1, 0.1)$ và $B = \operatorname{diag}(0.1, 1)$ ta được $\sigma(AB) = (0.1, 0.1)$ và $\sigma(A)\sigma(B) = (1, 0.01)$, nên $\sigma_2(AB) > \sigma_2(A)\sigma_2(B)$. Các tích ở cả hai vế đều bằng $0.01$.

::: check chk:uinv-compound
1. Tìm $C_2(\operatorname{diag}(a, b, c))$.
2. Kiểm tra @thm:uinv-weyl-majorant với $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$; ma trận $A$ có các giá trị kỳ dị là $(\sqrt 5 \pm 1)/2$.
3. Cho $A \in M_n$ khả nghịch. Vì sao $C_k(A)$ khả nghịch, và nghịch đảo của nó là gì?
:::
