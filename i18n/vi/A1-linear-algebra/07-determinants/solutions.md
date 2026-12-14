---
title: Lời giải
source: content/A1-linear-algebra/07-determinants/solutions.md
source_hash: "792fe4a2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:volume
1. $2 \cdot 3 - 5 \cdot 1 = 1$ với $(2, 5)$, $(1, 3)$, và $1 \cdot 5 - 3 \cdot 2 = -1$ với thứ tự ngược lại.
2. Với $\mathbf{u} = (a, b)$, $D(\mathbf{u}, 3\mathbf{u}) = a \cdot 3b - b \cdot 3a = 0$. Hình bình hành bị dẹt: nó là một đoạn thẳng nằm trên đường thẳng chứa $\mathbf{u}$.
3. $(0, 2, 0) \times (1, 1, 3) = (6, 0, -2)$, và tích hỗn tạp là $(1, 0, 0) \cdot (6, 0, -2) = 6$. Thể tích bằng 6.
:::

::: answer chk:three-rules
1. Các hàng là $3\mathbf{e}_2$ và $2\mathbf{e}_1$. Theo quy tắc 1, định thức bằng $6\, D(\mathbf{e}_2, \mathbf{e}_1)$, và $D(\mathbf{e}_2, \mathbf{e}_1) = -D(\mathbf{e}_1, \mathbf{e}_2) = -1$. Vậy định thức bằng $-6$, khớp với $ad - bc = 0 - 6$.
2. $\det(2A) = 2^3 \cdot 5 = 40$, $\det(-A) = (-1)^3 \cdot 5 = -5$, và phép đổi chỗ cho $-5$.
3. Trừ hàng 1 và hàng 2 khỏi hàng 3. Việc này không làm thay đổi định thức, và làm hàng 3 thành hàng không. Vậy $\det A = 0$.
:::

::: answer chk:det-elimination
1. $R_2 \to R_2 - 2R_1$ và $R_3 \to R_3 - R_1$ cho $(0, 1, 1)$ và $(0, 2, 6)$, và $R_3 \to R_3 - 2R_2$ cho $(0, 0, 4)$. Định thức bằng $1 \cdot 1 \cdot 4 = 4$.
2. $(-1)^2 \cdot 3 \cdot (-1) \cdot 2 = -6$.
3. Theo @prop:triangular-det, định thức bằng tích các phần tử trên đường chéo, và một thừa số bằng 0. Về mặt hình ảnh, hình hộp dựng trên các hàng bị dẹt.
:::

::: answer chk:permutations
1. Các nghịch thế là $2 > 1$, $4 > 1$ và $4 > 3$. Có ba nghịch thế, nên dấu là $-1$.
2. Hoán vị $3, 1, 2$, với hai nghịch thế $3 > 1$ và $3 > 2$. Số hạng đó là $+a_{13}a_{21}a_{32}$.
3. $1 \cdot 1 \cdot 1 + 0 \cdot 0 \cdot 0 + 2 \cdot 3 \cdot 2 - 1 \cdot 0 \cdot 2 - 0 \cdot 3 \cdot 1 - 2 \cdot 1 \cdot 0 = 13$.
:::

::: answer chk:cofactors
1. $M_{23} = \begin{vmatrix} 1 & 2 \\ 7 & 8 \end{vmatrix} = -6$, và $C_{23} = (-1)^5 (-6) = 6$.
2. Theo hàng 1: $5 \cdot \begin{vmatrix} 2 & 3 \\ 0 & 1 \end{vmatrix} = 10$.
3. $C_{11} = d$ và $C_{12} = -c$, nên $aC_{11} + bC_{12} = ad - bc$.
:::

::: answer chk:product-rule
1. $\det(AB) = -6$, $\det(A^{-1}B) = -\tfrac23$, $\det(A^{\mathsf T}B^2) = 3 \cdot 4 = 12$, và $\det(2A) = 2^4 \cdot 3 = 48$.
2. $\det(A^{\mathsf T}A) = \det A^{\mathsf T} \det A = (\det A)^2 \ge 0$.
3. Không. Nếu có thì $(\det A)^2 = \det(-I) = (-1)^3 = -1$, mà không số thực nào thỏa mãn điều đó.
:::

::: answer chk:cramer
1. $\det A = 1$, $\operatorname{adj} A = \begin{bmatrix} 1 & -3 \\ -1 & 4 \end{bmatrix}$, và $A^{-1} = \operatorname{adj} A$.
2. $\det A = -1 - 6 = -7$, $x = \begin{vmatrix} 4 & 2 \\ 5 & -1 \end{vmatrix} / (-7) = 2$ và $y = \begin{vmatrix} 1 & 4 \\ 3 & 5 \end{vmatrix} / (-7) = 1$.
3. $\det A \det(\operatorname{adj} A) = \det(2I) = 2^3$, nên $\det(\operatorname{adj} A) = 4$.
:::

::: answer chk:volume-scaling
1. Diện tích là $|-3| \cdot 2 = 6$. Dấu âm, nên $A$ đảo ngược định hướng.
2. Hình elip là ảnh của hình tròn đơn vị qua $\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$, nên diện tích của nó là $6\pi$.
3. Ma trận có các hàng này là $P_{23}$, có định thức $-1$. Danh sách này không thuận tay phải.
:::

## Bài tập

::: solution exr:det-two-by-two
1. $6 - 5 = 1$.
2. $36 - 36 = 0$.
3. $\cos^2 t + \sin^2 t = 1$.
4. $akb - bka = 0$.

Ma trận thứ nhất và thứ ba khả nghịch. Ma trận thứ ba quay mặt phẳng một góc $t$. Phép quay giữ nguyên diện tích và thứ tự các cạnh, nên định thức bằng $+1$.
:::

::: solution exr:det-three-by-three
Theo @eq:det-three, $\det A = 1 + 0 + 0 - 8 - 6 - 0 = -13$. Bằng phép khử, $R_2 \to R_2 - 3R_1$ cho $(0, -5, 4)$, và $R_3 \to R_3 + \tfrac25 R_2$ cho $(0, 0, \tfrac{13}{5})$. Tích các phần tử trụ là $1 \cdot (-5) \cdot \tfrac{13}{5} = -13$.

Theo @eq:det-three, $\det B = 6 + 0 + 1 - 4 - 0 - 3 = 0$. Bằng phép khử, $R_2 \to R_2 - \tfrac12 R_1$ và $R_3 \to R_3 - \tfrac12 R_1$ cho $(0, 3, \tfrac32)$ và $(0, 1, \tfrac12)$, và $R_3 \to R_3 - \tfrac13 R_2$ cho một hàng không. Lần ngược các bước, $\mathbf{r}_3 - \tfrac12\mathbf{r}_1 - \tfrac13(\mathbf{r}_2 - \tfrac12\mathbf{r}_1) = \mathbf{0}$, tức là $\mathbf{r}_1 + \mathbf{r}_2 - 3\mathbf{r}_3 = \mathbf{0}$. Kiểm tra: $(2 + 1 - 3, 0 + 3 - 3, 1 + 2 - 3) = (0, 0, 0)$.
:::

::: solution exr:triangle-area
1. $\tfrac12 |4 \cdot 3 - 1 \cdot 1| = \tfrac{11}{2}$.
2. Các cạnh xuất phát từ $(1, 2)$ là $(2, 3)$ và $(4, 6)$, và $2 \cdot 6 - 3 \cdot 4 = 0$. Diện tích bằng 0: ba điểm nằm trên một đường thẳng.
3. Hình hộp dựng trên $(1, 0, 0)$, $(0, 2, 0)$, $(1, 1, 3)$ có thể tích 6 (@chk:volume), và tứ diện có thể tích bằng một phần sáu số đó: thể tích bằng 1.
:::

::: solution exr:row-operations-effect
1. Một phép đổi chỗ: $-4$.
2. Quy tắc 1: $3 \cdot 4 = 12$.
3. Một phép cộng bội của một hàng: $4$.
4. Thừa số 2 cho $2\det(\mathbf{r}_3, \mathbf{r}_1, \mathbf{r}_2)$. Hai phép đổi chỗ biến $\mathbf{r}_3, \mathbf{r}_1, \mathbf{r}_2$ thành $\mathbf{r}_1, \mathbf{r}_2, \mathbf{r}_3$, nên dấu không đổi, và đáp số là $8$.
:::

::: solution exr:det-from-pivots
1. Trừ hàng 1 khỏi các hàng 2, 3 và 4, rồi trừ hàng 2 khỏi các hàng 3 và 4, rồi trừ hàng 3 khỏi hàng 4. Kết quả là ma trận tam giác trên với các phần tử trụ $1, 1, 1, 1$, và không có phép đổi chỗ nào. Định thức bằng 1.
2. Đổi chỗ hàng 1 và hàng 2. Sau đó $R_3 \to R_3 - 2R_1$ cho $(0, -1, -1)$, và $R_3 \to R_3 + R_2$ cho $(0, 0, 1)$. Các phần tử trụ là $3, 1, 1$ với một phép đổi chỗ, nên định thức bằng $-3$.
:::

::: solution exr:singular-parameter
Khai triển theo hàng 1 cho $1 \cdot (1 - t^2) - t \cdot (t - 0) = 1 - 2t^2$. Ma trận suy biến khi và chỉ khi $t = \tfrac{1}{\sqrt 2}$ hoặc $t = -\tfrac{1}{\sqrt 2}$.
:::

::: solution exr:block-triangular
Theo @prop:block-product, tích $\begin{bmatrix} I & 0 \\ 0 & D \end{bmatrix} \begin{bmatrix} A & B \\ 0 & I \end{bmatrix}$ bằng $\begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$. Xem như một hàm của các hàng của $D$, định thức của $\begin{bmatrix} I & 0 \\ 0 & D \end{bmatrix}$ thỏa mãn ba quy tắc cho cấp $q$. Nó tuyến tính theo từng hàng của $D$, hai hàng bằng nhau của $D$ cho hai hàng bằng nhau của ma trận lớn, và $D = I$ cho $I$. Theo @thm:det-unique, nó bằng $\det D$. Trong $\begin{bmatrix} A & B \\ 0 & I \end{bmatrix}$, trừ các bội của $q$ hàng cuối khỏi $p$ hàng đầu để làm triệt tiêu $B$. Việc này không làm thay đổi định thức, và để lại $\begin{bmatrix} A & 0 \\ 0 & I \end{bmatrix}$, có định thức bằng $\det A$ theo cùng lập luận với các hàng của $A$. Quy tắc tích cho $\det D \det A$.
:::

::: solution exr:tridiagonal
1. Hàng 1 của $K_n$ là $(2, -1, 0, \dots, 0)$, nên $\det K_n = 2M_{11} + M_{12}$. Ở đây $M_{11} = \det K_{n-1}$. Ma trận của $M_{12}$ có cột đầu là $(-1, 0, \dots, 0)$, và khi bỏ đi hàng đầu và cột đầu thì nó là $K_{n-2}$. Khai triển theo cột đó cho $M_{12} = -\det K_{n-2}$. Vậy $\det K_n = 2\det K_{n-1} - \det K_{n-2}$. Nếu $\det K_{n-1} = n$ và $\det K_{n-2} = n - 1$ thì $\det K_n = 2n - (n - 1) = n + 1$, và theo quy nạp, $\det K_n = n + 1$ với mọi $n$.
2. Tương tự, $\det F_n = 1 \cdot \det F_{n-1} - 1 \cdot M_{12}$, và $M_{12} = -\det F_{n-2}$. Vậy $\det F_n = \det F_{n-1} + \det F_{n-2}$, với $\det F_1 = 1$ và $\det F_2 = 1 + 1 = 2$. Các giá trị là $1, 2, 3, 5, 8, 13, 21$: các số Fibonacci.
:::

::: solution exr:cramer-two
1. $\det A = 3 + 8 = 11$, $x = \begin{vmatrix} 1 & -2 \\ 6 & 1 \end{vmatrix} / 11 = \tfrac{13}{11}$ và $y = \begin{vmatrix} 3 & 1 \\ 4 & 6 \end{vmatrix} / 11 = \tfrac{14}{11}$. Kiểm tra: $3 \cdot 13 - 2 \cdot 14 = 11$ và $4 \cdot 13 + 14 = 66$.
2. $x = \dfrac{ed - bf}{ad - bc}$ và $y = \dfrac{af - ce}{ad - bc}$.
3. $\det A = 7$, và ba định thức $\det B_1, \det B_2, \det B_3$ là $7$, $14$ và $21$. Vậy $(x, y, z) = (1, 2, 3)$. Kiểm tra: $1 + 2 + 3 = 6$, $1 - 2 + 6 = 5$ và $2 + 2 - 3 = 1$.
:::

::: solution exr:scalar-multiple
Ma trận $cA$ có các hàng $c\mathbf{r}_1, \dots, c\mathbf{r}_n$. Quy tắc 1 đưa thừa số $c$ ra khỏi mỗi hàng trong $n$ hàng, nên $\det(cA) = c^n \det A$. Với $c = -1$ và $n$ lẻ, $(-1)^n = -1$. Với $n = 2$, $A = I$ cho $\det(-I) = 1 = \det I$.
:::

::: solution exr:inverse-adjugate
1. $\det A = 2 \cdot 3 - 1 \cdot 2 = 4$ và $\operatorname{adj} A = \begin{bmatrix} 3 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 3 \end{bmatrix}$, nên $A^{-1} = \tfrac14 \operatorname{adj} A$. Hàng 1 của $A$ nhân với ba cột cho $\tfrac14(6 - 2) = 1$, $\tfrac14(-4 + 4) = 0$ và $\tfrac14(2 - 2) = 0$, và các hàng khác kiểm tra tương tự.
2. Theo @prop:adjugate và quy tắc tích, $\det A \det(\operatorname{adj} A) = \det((\det A) I) = (\det A)^n$. Chia cho $\det A \neq 0$.
:::

::: solution exr:sign-of-permutation
1. $3, 1, 4, 2$ có các nghịch thế $3 > 1$, $3 > 2$, $4 > 2$, nên dấu của nó là $-1$. $2, 3, 4, 5, 1$ có bốn nghịch thế với số 1 ở cuối, nên dấu của nó là $+1$.
2. Mỗi cặp trong $\binom n2 = n(n-1)/2$ cặp đều là một nghịch thế. Số này chẵn khi và chỉ khi $n$ chia cho 4 dư 0 hoặc dư 1.
3. Chứng minh của @thm:det-formula đã chỉ ra $D(\mathbf{e}_{\sigma(1)}, \dots, \mathbf{e}_{\sigma(n)}) = \operatorname{sgn} \sigma$. Hàng $i$ của $P_\sigma P_\tau$ là $\mathbf{e}_{\sigma(i)}^{\mathsf T} P_\tau$, tức là hàng $\sigma(i)$ của $P_\tau$, chính là $\mathbf{e}_{\tau(\sigma(i))}^{\mathsf T}$. Vậy $P_\sigma P_\tau = P_\rho$, và quy tắc tích cho $\operatorname{sgn} \rho = \operatorname{sgn} \sigma \operatorname{sgn} \tau$.
:::

::: hint exr:vandermonde
Với $k = n - 1, n - 2, \dots, 1$, trừ $x_1$ lần cột $k$ khỏi cột $k + 1$. Hàng $i$ trở thành $(1, x_i - x_1, x_i(x_i - x_1), \dots, x_i^{n-2}(x_i - x_1))$, còn hàng 1 trở thành $(1, 0, \dots, 0)$. Khai triển theo hàng 1, đưa thừa số $x_i - x_1$ ra khỏi mỗi hàng, và dùng quy nạp theo $n$. Với đa thức, các hệ số $c_0, \dots, c_{n-1}$ của $p$ là nghiệm của một hệ có ma trận là ma trận Vandermonde.
:::

::: hint exr:skew-symmetric-odd
Dùng $\det A = \det A^{\mathsf T} = \det(-A) = (-1)^n \det A$. Với cấp 2, thử $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$.
:::

::: hint exr:det-not-linear
1. Khai triển $(a_{11} + b_{11})(a_{22} + b_{22}) - (a_{12} + b_{12})(a_{21} + b_{21})$.
2. Thử $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ và $\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$.
3. Một quy tắc như vậy sẽ cho $\det(A + B) = \det A + \det B$ với hai ma trận bạn tìm được ở phần 2.
:::

::: hint exr:integer-inverse
Nếu $\det A = \pm 1$, dùng @eq:inverse-adjugate: các phần bù đại số là định thức của các ma trận nguyên, nên theo @eq:det-formula chúng là số nguyên. Nếu $A^{-1}$ có các phần tử nguyên thì $\det A$ và $\det A^{-1}$ là các số nguyên có tích bằng 1.
:::

::: hint exr:dodgson-condensation
1. Bước đầu cho $\begin{bmatrix} -3 & -3 \\ -3 & 2 \end{bmatrix}$. Bước thứ hai cho $(-6 - 9)/5 = -3$, trong đó 5 là phần tử ở giữa của $A$.
2. Với các phần tử nguyên, mọi phép chia đều chia hết, nên tính bằng số nguyên cho kết quả chính xác. So sánh với phép khử sau khi làm tròn.
3. Thử $\begin{bmatrix} 1 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$, có phần tử ở giữa bằng 0, và đổi chỗ hai hàng cuối của nó; phép đổi chỗ làm đổi dấu kết quả.
:::

::: hint exr:lindstrom-gessel-viennot
1. Một đường đi từ $P$ đến $Q$ là một từ gồm $a$ bước $(1, 0)$ và $b$ bước $(0, 1)$.
2. $e(P_1, Q_1) = e(P_2, Q_2) = \binom42 = 6$ và $e(P_1, Q_2) = e(P_2, Q_1) = \binom41 = 4$, nên định thức bằng $36 - 16 = 20$.
3. Một đường đi từ $P_1$ đến $Q_2$ và một đường đi từ $P_2$ đến $Q_1$ luôn gặp nhau. Đổi chỗ các phần sau điểm chung đầu tiên không làm dời điểm đó, nên làm hai lần thì trở về ban đầu.
:::
