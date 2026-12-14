---
title: Bài tập
source: content/A1-linear-algebra/07-determinants/exercises.md
source_hash: "ea854831"
translator: agent
reviewed_by: ""
---

::: exercise exr:det-two-by-two {level=1}
Tính các định thức sau.

1. $\begin{vmatrix} 3 & 5 \\ 1 & 2 \end{vmatrix}$
2. $\begin{vmatrix} 4 & 6 \\ 6 & 9 \end{vmatrix}$
3. $\begin{vmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{vmatrix}$
4. $\begin{vmatrix} a & b \\ ka & kb \end{vmatrix}$

Ma trận nào trong bốn ma trận này khả nghịch? Ma trận thứ ba làm gì với mặt phẳng, và vì sao định thức của nó là số bạn vừa tìm được?
:::

::: exercise exr:det-three-by-three {level=1}
Tính định thức của $A = \begin{bmatrix} 1 & 2 & 0 \\ 3 & 1 & 4 \\ 0 & 2 & 1 \end{bmatrix}$ và $B = \begin{bmatrix} 2 & 0 & 1 \\ 1 & 3 & 2 \\ 1 & 1 & 1 \end{bmatrix}$ theo hai cách: bằng @eq:det-three và bằng phép khử. Tìm một tổ hợp của các hàng của $B$ bằng vectơ không.
:::

::: exercise exr:triangle-area {level=1}
1. Tìm diện tích tam giác có các đỉnh $(0, 0)$, $(4, 1)$ và $(1, 3)$.
2. Tìm diện tích tam giác có các đỉnh $(1, 2)$, $(3, 5)$ và $(5, 8)$. Kết quả cho biết điều gì về ba điểm này?
3. Tìm thể tích tứ diện có các đỉnh $(0, 0, 0)$, $(1, 0, 0)$, $(0, 2, 0)$ và $(1, 1, 3)$. Dùng @pit:triangle-half.
:::

::: exercise exr:row-operations-effect {level=1}
Một ma trận $A$ cỡ $3 \times 3$ có các hàng $\mathbf{r}_1$, $\mathbf{r}_2$, $\mathbf{r}_3$ và $\det A = 4$. Tìm định thức của ma trận có các hàng

1. $\mathbf{r}_2$, $\mathbf{r}_1$, $\mathbf{r}_3$;
2. $\mathbf{r}_1$, $3\mathbf{r}_2$, $\mathbf{r}_3$;
3. $\mathbf{r}_1$, $\mathbf{r}_2 + 5\mathbf{r}_1$, $\mathbf{r}_3$;
4. $2\mathbf{r}_3$, $\mathbf{r}_1$, $\mathbf{r}_2$.
:::

::: exercise exr:det-from-pivots {level=1}
Tính bằng phép khử, và chỉ ra các phần tử trụ và các phép đổi chỗ hàng.

1. $\begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 2 & 2 \\ 1 & 2 & 3 & 3 \\ 1 & 2 & 3 & 4 \end{bmatrix}$
2. $\begin{bmatrix} 0 & 1 & 2 \\ 3 & 4 & 5 \\ 6 & 7 & 9 \end{bmatrix}$
:::

::: exercise exr:singular-parameter {level=1}
Với những số $t$ nào thì $\begin{bmatrix} 1 & t & 0 \\ t & 1 & t \\ 0 & t & 1 \end{bmatrix}$ suy biến?
:::

::: exercise exr:block-triangular {level=2 lean=true}
Cho $A$ cỡ $p \times p$, $D$ cỡ $q \times q$ và $B$ cỡ $p \times q$. Chứng minh rằng
$$ \det \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} = \det A \det D . $$
Viết ma trận khối thành $\begin{bmatrix} I & 0 \\ 0 & D \end{bmatrix} \begin{bmatrix} A & B \\ 0 & I \end{bmatrix}$, và tìm định thức của mỗi thừa số.
:::

::: exercise exr:tridiagonal {level=2}
1. Khai triển $\det K_n$ theo hàng đầu hai lần để chứng minh $\det K_n = 2\det K_{n-1} - \det K_{n-2}$. Với $\det K_1 = 2$ và $\det K_2 = 3$, hãy tìm lại $\det K_n$.
2. Gọi $F_n$ là ma trận cỡ $n \times n$ có số 1 trên đường chéo, số 1 ngay phía trên đường chéo, $-1$ ngay phía dưới đường chéo, và 0 ở các chỗ khác. Chứng minh rằng $\det F_n = \det F_{n-1} + \det F_{n-2}$, và tìm $\det F_1, \dots, \det F_7$. Đây là những số nào?
:::

::: exercise exr:cramer-two {level=2}
1. Giải hệ $3x - 2y = 1$, $4x + y = 6$ bằng quy tắc Cramer.
2. Giải hệ $ax + by = e$, $cx + dy = f$ bằng quy tắc Cramer, khi $ad - bc \neq 0$.
3. Giải hệ $x + y + z = 6$, $x - y + 2z = 5$, $2x + y - z = 1$ bằng quy tắc Cramer.
:::

::: exercise exr:scalar-multiple {level=2 lean=true}
Từ ba quy tắc, chứng minh rằng $\det(cA) = c^n \det A$ với ma trận $A$ cỡ $n \times n$. Suy ra $\det(-A) = -\det A$ khi $n$ lẻ. Với $n = 2$, tìm một ma trận có $\det(-A) = \det A \neq 0$.
:::

::: exercise exr:inverse-adjugate {level=2}
1. Tìm $\operatorname{adj} A$ và $A^{-1}$ với $A = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{bmatrix}$, và kiểm tra $A A^{-1} = I$.
2. Chứng minh rằng $\det(\operatorname{adj} A) = (\det A)^{n-1}$ với mọi ma trận khả nghịch cỡ $n \times n$.
:::

::: exercise exr:sign-of-permutation {level=2}
1. Tìm dấu của $3, 1, 4, 2$ và của $2, 3, 4, 5, 1$.
2. Đếm số nghịch thế của $n, n - 1, \dots, 2, 1$. Với những $n$ nào thì số này chẵn?
3. Gọi $P_\sigma$ là ma trận hoán vị có các hàng $\mathbf{e}_{\sigma(1)}^{\mathsf T}, \dots, \mathbf{e}_{\sigma(n)}^{\mathsf T}$. Giải thích vì sao $\det P_\sigma = \operatorname{sgn} \sigma$. Chứng minh rằng $P_\sigma P_\tau = P_\rho$ với $\rho(i) = \tau(\sigma(i))$, và suy ra $\operatorname{sgn} \rho = \operatorname{sgn} \sigma \operatorname{sgn} \tau$.
:::

::: exercise exr:vandermonde {level=3 lean=true}
[Ma trận Vandermonde]{.idx} của các số $x_1, \dots, x_n$ có các hàng $(1, x_i, x_i^2, \dots, x_i^{n-1})$. Chứng minh rằng định thức của nó bằng
$$ \prod_{1 \le i < j \le n} (x_j - x_i) . $$
Suy ra rằng với $n$ số $x_i$ đôi một khác nhau và các giá trị $y_i$ bất kỳ, có đúng một đa thức bậc không quá $n - 1$ thỏa mãn $p(x_i) = y_i$ với mọi $i$.
:::

::: exercise exr:skew-symmetric-odd {level=3 lean=true}
Một ma trận vuông thực là phản đối xứng nếu $A^{\mathsf T} = -A$. Chứng minh rằng một ma trận phản đối xứng cấp lẻ có $\det A = 0$. Chỉ ra bằng một ví dụ rằng điều này sai với cấp 2.
:::

::: exercise exr:det-not-linear {level=3}
1. Chứng minh rằng với các ma trận $2 \times 2$
$$ \det(A + B) = \det A + \det B + a_{11}b_{22} + a_{22}b_{11} - a_{12}b_{21} - a_{21}b_{12} . $$
2. Tìm hai ma trận suy biến $2 \times 2$ có tổng khả nghịch. Vậy tập các ma trận suy biến không đóng với phép cộng, dù mọi bội của một ma trận suy biến đều suy biến.
3. Chứng minh rằng không có quy tắc $f$ nào trên các ma trận $2 \times 2$ thỏa mãn $f(A + B) = f(A) + f(B)$ với mọi $A$ và $B$ mà lại trùng với $\det$ trên mọi ma trận.
:::

::: exercise exr:integer-inverse {level=3}
Cho $A$ là một ma trận vuông có các phần tử nguyên. Chứng minh rằng $A^{-1}$ tồn tại và có các phần tử nguyên khi và chỉ khi $\det A = 1$ hoặc $\det A = -1$.
:::

::: exercise exr:dodgson-condensation {level=4 compute=true source=dodgson1867}
Năm 1866, Charles Dodgson đề xuất một cách tính định thức chỉ bằng các định thức $2 \times 2$. Từ ma trận $A$ cỡ $n \times n$, lập ma trận cỡ $(n - 1) \times (n - 1)$ gồm các định thức $2 \times 2$ của các phần tử kề nhau, $a_{ij}a_{i+1,j+1} - a_{i,j+1}a_{i+1,j}$. Từ đó trở đi, mỗi bước lập các định thức $2 \times 2$ của các phần tử kề nhau của ma trận vừa có, và chia mỗi định thức cho phần tử nằm ở giữa khối của nó trong ma trận của hai bước trước. Sau $n - 1$ bước chỉ còn lại một số, và số đó là $\det A$.

1. Thực hiện phương pháp này bằng tay với $\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$, và kiểm tra kết quả bằng phép khử.
2. Viết một chương trình cho phương pháp này, và so sánh kết quả của nó với phép khử trên các ma trận ngẫu nhiên cỡ $n \times n$ có phần tử nguyên với $n \le 8$.
3. Phương pháp thất bại khi phải chia cho 0. Tìm một ma trận khả nghịch $3 \times 3$ gặp phải trường hợp này, và chỉ ra cách thay đổi thứ tự các hàng để tránh nó.

Phương pháp dựa trên đẳng thức $\det A \cdot \det A_{\mathrm{c}} = \det A_{11} \det A_{nn} - \det A_{1n} \det A_{n1}$, trong đó $A_{\mathrm{c}}$ là $A$ bỏ đi hàng đầu, hàng cuối, cột đầu và cột cuối, còn $A_{ij}$ là $A$ bỏ đi hàng $i$ và cột $j$.
:::

::: exercise exr:lindstrom-gessel-viennot {level=4 source=gessel1985}
Một đường đi trên lưới đi từ một điểm có tọa độ nguyên đến một điểm khác bằng các bước $(1, 0)$ và $(0, 1)$. Gọi $e(P, Q)$ là số đường đi trên lưới từ $P$ đến $Q$.

1. Chứng minh rằng $e(P, Q) = \binom{a + b}{a}$ khi $Q - P = (a, b)$ với $a, b \ge 0$.
2. Cho $P_1 = (0, 1)$, $P_2 = (1, 0)$, $Q_1 = (2, 3)$ và $Q_2 = (3, 2)$. Tính $\det \begin{bmatrix} e(P_1, Q_1) & e(P_1, Q_2) \\ e(P_2, Q_1) & e(P_2, Q_2) \end{bmatrix}$.
3. Chứng minh rằng định thức này đếm số cặp đường đi, một từ $P_1$ đến $Q_1$ và một từ $P_2$ đến $Q_2$, không có điểm chung nào. Đổi chỗ phần sau điểm chung đầu tiên của hai đường đi. Cách này ghép các cặp gặp nhau, từ $P_1$ đến $Q_1$ và từ $P_2$ đến $Q_2$, với mọi cặp từ $P_1$ đến $Q_2$ và từ $P_2$ đến $Q_1$.

Điều tương tự đúng với $n$ điểm đầu và $n$ điểm cuối và một định thức $n \times n$, với một điều kiện về vị trí của chúng. Lindström tìm ra kết quả này năm 1973 [@lindstrom1973], và Gessel cùng Viennot dùng nó để đếm các họ đường đi.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một ánh xạ của mặt phẳng làm mọi diện tích thay đổi theo cùng một hệ số. Vẽ một lưới, một ma trận tùy bạn chọn, và ảnh của lưới, rồi đếm số ô vuông bên trong một hình tròn trước và sau.
- Thảo luận với một người cùng học về ba cách tính định thức $3 \times 3$: phép khử, sáu số hạng, và khai triển theo phần bù đại số. Khi tính bằng tay, bạn tin cách nào nhất, và bạn sẽ lập trình cách nào?
- Dùng một tấm gương để giải thích vì sao dấu của định thức hữu ích. Tấm gương làm gì với một chiếc đồng hồ, và một ánh xạ có định thức âm làm gì với thứ tự các cạnh của một tam giác?
- Một dự án nhỏ: đo thời gian chạy của phương pháp phần bù đại số ở @sec:cofactors trên máy tính của bạn với $n = 5, 6, \dots, 11$, và từ các thời gian đó dự đoán xem $n = 20$ sẽ mất bao lâu.
