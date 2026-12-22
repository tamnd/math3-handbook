---
title: Bài tập
source: content/A2-advanced-linear-algebra/09-spectral/exercises.md
source_hash: "3e56256b"
translator: agent
reviewed_by: ""
---

::: exercise exr:spec-normal-check {level=1}
Ma trận nào trong các ma trận sau là chuẩn tắc? Ma trận nào tự liên hợp, và ma trận nào unita?

1. $\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$
2. $\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$
3. $\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$
4. $\begin{pmatrix} 2 & 1 + i \\ 1 - i & 3 \end{pmatrix}$
:::

::: exercise exr:spec-schur-2 {level=1}
Cho $A = \begin{pmatrix} 1 & 2 \\ -2 & 5 \end{pmatrix}$. Tìm một ma trận unita $Q$ và một ma trận tam giác trên $T$ với $A = QTQ^*$. Sau đó kiểm tra @eq:spec-schur-norm, và giải thích vì sao $A$ không chuẩn tắc.
:::

::: exercise exr:spec-diagonalize {level=1}
Cho $A = \begin{pmatrix} 1 & i \\ -i & 1 \end{pmatrix}$. Tìm một ma trận unita $U$ và một ma trận chéo $D$ với $A = UDU^*$. Viết $A$ dưới dạng @eq:spec-decomposition, và cho hai phép chiếu trực giao.
:::

::: exercise exr:spec-sqrt-2 {level=1}
Tìm căn bậc hai dương của $P = \begin{pmatrix} 10 & 6 \\ 6 & 10 \end{pmatrix}$. $P$ có bao nhiêu căn bậc hai tự liên hợp?
:::

::: exercise exr:spec-polar-2 {level=1}
Tìm phân tích cực $T = UP$ của $T = \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix}$, và mô tả $U$ và $P$ bằng lời. Cho các giá trị kỳ dị của $T$.
:::

::: exercise exr:spec-normal-parts {level=2}
Cho $T = A + iB$ với $A$ và $B$ tự liên hợp.

1. Chứng minh rằng $T^*T - TT^* = 2i(AB - BA)$.
2. Kết luận rằng $T$ chuẩn tắc khi và chỉ khi $AB = BA$.
3. Cho $T$ chuẩn tắc. Chứng minh rằng các trị riêng của $T$ là các số $a_k + ib_k$, trong đó $a_k$ và $b_k$ là các trị riêng của $A$ và $B$ trên một vectơ riêng chung.
:::

::: exercise exr:spec-circulant {level=2 compute=true}
Cho $C = c_0I + c_1S + \dots + c_{N-1}S^{N-1}$ là một ma trận tuần hoàn cấp $N$, với $(Sx)_j = x_{j+1}$ và các chỉ số lấy theo môđun $N$.

1. Chứng minh rằng mỗi vectơ Fourier $f_k(j) = \omega^{jk}/\sqrt N$ là một vectơ riêng của $S$ ứng với trị riêng $\omega^k$.
2. Kết luận rằng $Cf_k = \hat c_kf_k$ với $\hat c_k = \sum_j c_j\omega^{jk}$.
3. Với $N = 4$ và $c = (1, 2, 0, 0)$, tìm bốn trị riêng. Kiểm tra chúng bằng một chương trình lập $U^*CU$ với ma trận Fourier $U$.
:::

::: exercise exr:spec-positive-tests {level=2}
Cho $P$ và $Q$ là các toán tử dương.

1. Chứng minh rằng $P + Q$ dương.
2. Chứng minh rằng nếu $\langle v, Pv \rangle = 0$ thì $Pv = 0$. Gợi ý: dùng $\sqrt P$.
3. Chứng minh rằng nếu $PQ = QP$ thì $PQ$ dương.
4. Chứng minh rằng $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ không tự liên hợp. Vậy phần 3 cần $PQ = QP$.
:::

::: exercise exr:spec-rotation-axis {level=2}
Cho $Q$ là một ma trận trực giao thực cỡ $3 \times 3$ với $\det Q = 1$.

1. Dùng @cor:spec-real-normal-form để chứng minh rằng $Q$ có trị riêng 1. Vậy $Q$ là một phép quay một góc $\theta$ quanh một trục.
2. Chứng minh rằng $\operatorname{tr} Q = 1 + 2\cos\theta$.
3. Với $Q = \frac13\begin{pmatrix} 2 & -1 & 2 \\ 2 & 2 & -1 \\ -1 & 2 & 2 \end{pmatrix}$, tìm trục và góc quay.
:::

::: exercise exr:spec-skew {level=2}
Một toán tử $T$ là phản liên hợp khi $T^* = -T$.

1. Chứng minh rằng $T$ chuẩn tắc và các trị riêng của nó nằm trên trục ảo.
2. Cho $T$ là một ma trận phản đối xứng thực cỡ $n \times n$ với $n$ lẻ. Dùng @cor:spec-real-normal-form để chứng minh rằng $\det T = 0$.
3. Chứng minh rằng $I - T$ khả nghịch và $(I + T)(I - T)^{-1}$ là unita.
:::

::: exercise exr:spec-newton-2 {level=2 compute=true}
Cho $T = \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix}$, như trong @exr:spec-polar-2.

1. Tính $X_1$ và $X_2$ của phép lặp Newton @eq:spec-newton bằng tay.
2. Chứng minh rằng $X_k = \begin{pmatrix} 0 & -s_k \\ 1 & 0 \end{pmatrix}$ với $s_0 = 2$ và $s_{k+1} = \frac12(s_k + 1/s_k)$.
3. Chạy `polar.Decompose` trên $T$ với dung sai $10^{-12}$. Nó cần bao nhiêu bước?
:::

::: exercise exr:spec-normal-poly {level=3 lean=true}
Cho $T$ là một toán tử chuẩn tắc trên một không gian tích trong phức hữu hạn chiều.

1. Chứng minh rằng $p(T)$ chuẩn tắc với mỗi đa thức $p$ có hệ số phức.
2. Chứng minh rằng $T^* = q(T)$ với một đa thức $q$ nào đó. Gợi ý: dùng @eq:spec-decomposition và một đa thức với $q(\lambda_j) = \overline{\lambda_j}$ với mỗi trị riêng.
3. Kết luận rằng mỗi toán tử giao hoán với $T$ cũng giao hoán với $T^*$.
:::

::: lean exr:spec-normal-poly
:::

::: exercise exr:spec-schur-inequality {level=3 lean=true}
Cho $A$ là một ma trận phức cỡ $n \times n$ với các trị riêng $\lambda_1, \dots, \lambda_n$, tính cả bội. Chứng minh bất đẳng thức Schur
$$ |\lambda_1|^2 + \dots + |\lambda_n|^2 \le \lVert A \rVert_F^2 , $$
và chứng minh rằng dấu bằng xảy ra khi và chỉ khi $A$ chuẩn tắc.
:::

::: exercise exr:spec-polar-unique {level=3}
1. Cho $T = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$. Tìm hai ma trận unita khác nhau $U$ với $T = U\sqrt{T^*T}$.
2. Chứng minh rằng mọi toán tử cũng có một phân tích cực trái $T = P'U'$ với $P' = \sqrt{TT^*}$ và $U'$ unita.
3. Cho $T$ khả nghịch với $T = UP$. Chứng minh rằng $T$ chuẩn tắc khi và chỉ khi $UP = PU$.
:::

::: exercise exr:spec-go-normal {level=3 compute=true}
Hàm `normal.Diagonalize` dùng $H = A + cB$ với $c = 0.618\dots$.

1. Cho $T = \operatorname{diag}(1 + i, 2)$. Với $c$ nào thì $H$ có một trị riêng lặp?
2. Cho $Q$ là một ma trận unita không chéo, và đặt $T' = QTQ^*$. Đổi hằng số thành giá trị $c$ đó, chạy `Diagonalize` trên $T'$, và chỉ ra rằng kết quả có thể sai. Giải thích lỗi đó.
3. Giải thích vì sao mỗi giá trị $c$ cố định đều thất bại với một ma trận chuẩn tắc nào đó, và vì sao một ma trận chuẩn tắc ngẫu nhiên hầu như không bao giờ làm phương pháp thất bại.
:::

::: exercise exr:spec-numerical-range-normal {level=4 source=toeplitz1918}
Cho $T$ là một toán tử trên $\mathbb{C}^2$ với các trị riêng $\lambda_1$ và $\lambda_2$. Theo @exr:cip-numerical-range, $W(T)$ là một hình elip đặc với tiêu điểm $\lambda_1$ và $\lambda_2$ và trục nhỏ $|c|$, trong đó $c$ là phần tử phía trên đường chéo trong một dạng Schur của $T$.

1. Dùng @eq:spec-schur-norm để chứng minh rằng $|c|^2 = \lVert T \rVert_F^2 - |\lambda_1|^2 - |\lambda_2|^2$.
2. Kết luận rằng $W(T)$ là đoạn thẳng từ $\lambda_1$ đến $\lambda_2$ khi và chỉ khi $T$ chuẩn tắc.
3. Tìm $W(T)$ với $T = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.
:::

::: exercise exr:spec-newton-converges {level=4 source=higham1986}
Cho $T$ khả nghịch với phân tích cực $T = UP$, và cho $X_k$ theo @eq:spec-newton.

1. Chứng minh rằng $s_{k+1} - 1 = (s_k - 1)^2/(2s_k)$ với quy tắc $s_{k+1} = \frac12(s_k + 1/s_k)$, và $s_k \ge 1$ với $k \ge 1$.
2. Dùng phân tích giá trị kỳ dị để chứng minh rằng $\lVert X_{k+1} - U \rVert_2 \le \frac12\lVert X_k^{-1} \rVert_2\lVert X_k - U \rVert_2^2$.
3. Giải thích vì sao sai số lúc đầu không giảm nhanh khi $\sigma_n$ nhỏ, và vì sao bước có chuẩn hóa $X_{k+1} = \frac12(\mu_kX_k + \mu_k^{-1}X_k^{-*})$ với $\mu_k = (\sigma_1\sigma_n)^{-1/2}$ giúp ích.
:::
