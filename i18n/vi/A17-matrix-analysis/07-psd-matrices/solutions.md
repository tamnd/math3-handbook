---
title: Lời giải
source: content/A17-matrix-analysis/07-psd-matrices/solutions.md
source_hash: "d40caa88"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:psdm-opening
1. $(A/\sqrt 2)^2 = A^2/2 = 2A/2 = A$. Ma trận $A/\sqrt 2$ là nửa xác định dương, vì $x^*Ax = \lvert x_1 + x_2 \rvert^2$. Theo @thm:spec-square-root, căn bậc hai dương là duy nhất, nên $A^{1/2} = A/\sqrt 2$.
2. Ở đây $d = 9$ và $t = 10$, nên $t + 2\sqrt d = 16$ và căn là $(Y + 3I)/4 = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Bình phương của nó là $\begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$.
3. Phần tử đường chéo $a_{22}$ là $0$, nhưng $a_{23} = 1$. Phần 3 của @lem:psdm-basics sẽ cho $\lvert a_{23} \rvert^2 \le a_{22}a_{33} = 0$, và điều này sai.
:::

::: answer chk:psdm-blocks
1. Khối góc $1$ là dương, nên ma trận là nửa xác định dương khi và chỉ khi $4 \ge t^2/1$, tức là $\lvert t \rvert \le 2$.
2. Các khối góc là $a = 1$ và $c = 1$, và khối còn lại là $b = 1$. Vậy $K = a^{-1/2}bc^{-1/2} = 1$, và $\lvert K \rvert \le 1$. Vì $a$ và $c$ là dương, đây là lựa chọn duy nhất.
3. Ma trận $L$ có định thức $1$, nên $\det M = \det(4) \det S = 4 \cdot (8 - 4) = 16$. Tích của các phần tử trụ cũng là $4 \cdot 4 \cdot 1 = 16$.
:::

::: answer chk:psdm-order
1. Áp dụng phần 2 cho cặp $I \preceq B$. Ma trận $I$ là xác định dương, nên $B \succ 0$ và $B^{-1} \preceq I^{-1} = I$.
2. Phần 2 cần $A \succ 0$. Ma trận $A$ của @eq:psdm-pair có định thức $0$, nên nó không khả nghịch.
3. Số mũ là $u = (1/2 + 1)/2 = 3/4$.
:::

::: answer chk:psdm-schur-product
1. $A \circ A = \begin{pmatrix} 4 & 1 \\ 1 & 1 \end{pmatrix}$. Phần tử $4$ và định thức $3$ của nó là dương, nên nó là xác định dương. Điều này phù hợp với phần 2 của @thm:psdm-schur-product, vì $A \succ 0$ và đường chéo của $A$ là dương.
2. Lấy $A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$. Ma trận này là nửa xác định dương vì $x^*Ax = \lvert x_1 - x_2 \rvert^2$. Chuỗi của hàm mũ có các hệ số $1/k! \ge 0$ và $\rho = \infty$. Vậy $[e^{a_{ij}}]$, tức là ma trận đã cho, là nửa xác định dương.
3. Phần 2 cần thừa số thứ nhất là xác định dương, và $J$ suy biến. Với các thừa số theo thứ tự ngược lại, nó áp dụng được: $I \succ 0$, và $J$ có đường chéo dương. Vậy phần 2 cho một điều kiện đủ, và thứ tự của các thừa số quan trọng đối với phép thử, không quan trọng đối với tích.
:::

::: answer chk:psdm-determinants
1. Với $p = 1$, các khối góc là $A = (2)$ và $C = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, với $\det C = 3$. Các trị riêng của $M$ là $4$, $1$ và $1$, nên $\det M = 4 \le 2 \cdot 3 = 6$.
2. Cho $Ax = 0$ với $x \neq 0$. Theo @cor:psdm-block-cs, cũng có $B^*x = 0$. Vậy $M$ biến vectơ $(x, 0) \neq 0$ thành $(Ax, B^*x) = 0$, và $M$ suy biến.
3. $A + B = 5I$ có $\det(A + B)^{1/2} = 5$. Ngoài ra $(\det A)^{1/2} + (\det B)^{1/2} = 2 + 2 = 4 \le 5$.
:::

::: answer chk:psdm-kernels
1. Các hiệu $x_k - x_{k - 1}$ đều bằng $1$. Vậy $\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 2 \\ 1 & 2 & 3 \end{pmatrix} = f_1f_1^{\mathsf T} + f_2f_2^{\mathsf T} + f_3f_3^{\mathsf T}$ với $f_1 = (1, 1, 1)$, $f_2 = (0, 1, 1)$ và $f_3 = (0, 0, 1)$.
2. Các vectơ có tổng $0$ là $x = (a, -a)$. Với chúng, $x^*Dx = -\bar aa - \bar aa = -2\lvert a \rvert^2 \le 0$. Các điểm $0$ và $1$ trên đường thẳng có bình phương khoảng cách bằng $1$.
3. Các điểm $0$, $1$ và $2$ có các bình phương khoảng cách $1$, $4$ và $1$. Theo @cor:psdm-distances, ma trận là xác định âm có điều kiện.
:::

::: answer chk:psdm-means
1. Các ma trận giao hoán, nên phần 6 của @thm:psdm-geometric-mean cho $A \mathbin{\#} B = \operatorname{diag}(\sqrt 9, \sqrt 4) = \operatorname{diag}(3, 2)$.
2. $1 : 1 = (1 + 1)^{-1} = \tfrac12$. Hai điện trở $1$ ôm mắc song song có điện trở tương đương $\tfrac12$ ôm, vì dòng điện chia thành hai phần bằng nhau.
3. Với $B = A$, ma trận ở giữa là $A^{-1/2}AA^{-1/2} = I$, và $I^{1/2} = I$. Vậy $A \mathbin{\#} A = A^{1/2}IA^{1/2} = A$.
:::

::: answer chk:psdm-maps
1. Các khối là $E_{ij}$, nên $C_\Psi = [E_{ij}] = ee^*$ với $e = (1, 0, 0, 1)$, như trong chứng minh của @thm:psdm-choi. Đây là ma trận có các phần tử $1$ ở bốn góc và $0$ ở mọi chỗ khác. Hạng của nó là $1$.
2. $\operatorname{tr} X = \sum_{i = 1}^n e_i^*Xe_i$, nên $V_i = e_i \in M_{n, 1}$ với $i = 1, \dots, n$. Ta cần $n$ ma trận. Ít hơn thì không đủ. Ma trận Choi của vết là $I_n$. Theo phép tính trong chứng minh của @thm:psdm-choi, một tổng của $r$ số hạng $V_l^*XV_l$ có ma trận Choi với hạng không quá $r$.
3. Ma trận này đổi chỗ tọa độ thứ hai và tọa độ thứ ba. Vậy nó biến $(0, 1, -1, 0)$ thành $(0, -1, 1, 0)$, tức là $-1$ lần vectơ đó.
:::

## Bài tập

::: solution exr:psdm-inertia
Ở đây $B = (2 \;\; 0)$ và $C = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$. Vậy
$$ S = C - B^*A^{-1}B = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} - \begin{pmatrix} 4 & 0 \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} -3 & 1 \\ 1 & 2 \end{pmatrix} . $$
Khi đó $\det S = -7$ và $\det M = \det A \det S = -7$. Định thức của $S$ là âm, nên $S$ có một trị riêng dương và một trị riêng âm. Khối góc $A$ có một trị riêng dương. Theo luật quán tính Sylvester, như sau @eq:psdm-factor, $M$ có $2$ trị riêng dương và $1$ trị riêng âm.
:::

::: solution exr:psdm-four-pairs
1. $B - A = I \succeq 0$, nên $A \preceq B$. Các bình phương là $\operatorname{diag}(1, 4)$ và $\operatorname{diag}(4, 9)$, với hiệu $\operatorname{diag}(3, 5) \succeq 0$. Vậy $A^2 \preceq B^2$.
2. $B - A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ có định thức $-1$, nên nó không nửa xác định dương. Ma trận $A - B$ có phần tử đường chéo $-1$. Vậy cả $A \preceq B$ lẫn $B \preceq A$ đều không đúng.
3. $B - A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} \succeq 0$, nên $A \preceq B$. Ngoài ra $A^2 = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$ và $B^2 - A^2 = \begin{pmatrix} 4 & -4 \\ -4 & 4 \end{pmatrix} \succeq 0$. Vậy $A^2 \preceq B^2$.
4. $B - A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} \succeq 0$, nên $A \preceq B$. Ngoài ra $A^2 = 2A$ và $B^2 - A^2 = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix} \succeq 0$. Vậy $A^2 \preceq B^2$.

Trong các trường hợp 1, 3 và 4, các ma trận $A$ và $B$ giao hoán, và @exr:psdm-commuting-squares giải thích vì sao các bình phương giữ nguyên thứ tự.
:::

::: solution exr:psdm-product-numbers
$A \circ B = \begin{pmatrix} 2 & -1 \\ -1 & 4 \end{pmatrix}$, với $\det(A \circ B) = 7$. Bất đẳng thức Hadamard cho $7 \le 2 \cdot 4 = 8$. Ở đây $\det A = 3$, $b_{11}b_{22} = 2$ và $\det B = 1$. Bất đẳng thức Oppenheim cho $7 \ge 3 \cdot 2 = 6$, và @cor:psdm-oppenheim-det cho $7 \ge 3 \cdot 1 = 3$.
:::

::: solution exr:psdm-parallel-numbers
Mọi ma trận đều là ma trận đường chéo, nên ta tính từng phần tử. $A : B = \operatorname{diag}\bigl(\tfrac{2 \cdot 2}{4}, \tfrac{3 \cdot 6}{9}\bigr) = \operatorname{diag}(1, 2)$. Theo phần 6 của @thm:psdm-geometric-mean, $A \mathbin{\#} B = \operatorname{diag}(2, \sqrt{18}) = \operatorname{diag}(2, 3\sqrt 2)$. Ngoài ra $(A + B)/2 = \operatorname{diag}(2, \tfrac92)$.

Vậy $2(A : B) = \operatorname{diag}(2, 4)$, và ở phần tử thứ hai, @eq:psdm-means cho $4 \le 3\sqrt 2 \le \tfrac92$. Điều này đúng, vì $16 \le 18 \le \tfrac{81}{4}$. Ở phần tử thứ nhất, cả ba trung bình đều bằng $2$, vì hai số bằng nhau, và mỗi trung bình của $a$ và $a$ là $a$.
:::

::: solution exr:psdm-commuting-squares
Các ma trận $A$ và $B$ là ma trận Hermite và giao hoán. Theo @thm:spec-commuting, chúng có một cơ sở trực chuẩn chung gồm các vectơ riêng $u_1, \dots, u_n$. Viết $Au_i = a_iu_i$ và $Bu_i = b_iu_i$. Khi đó $0 \le a_i = u_i^*Au_i \le u_i^*Bu_i = b_i$. Hàm $t \mapsto t^r$ tăng trên $[0, \infty)$, nên $a_i^r \le b_i^r$. Theo @eq:psdm-power,
$$ B^r - A^r = \sum_{i = 1}^n (b_i^r - a_i^r)u_iu_i^* \succeq 0 . $$
Với cặp @eq:psdm-pair, ta có $0 \preceq A \preceq B$, nhưng $A^2 \preceq B^2$ sai. Nếu các ma trận này giao hoán, thì trường hợp $r = 2$ sẽ cho $A^2 \preceq B^2$. Vậy chúng không giao hoán.
:::

::: solution exr:psdm-log-det
Đặt $C = B^{-1/2}AB^{-1/2}$. Ma trận này là xác định dương, nên các trị riêng $\mu_i$ của nó là dương, và $\prod_i \mu_i = \det C = \det A/\det B$. Bây giờ
$$ tA + (1 - t)B = B^{1/2}\bigl(tC + (1 - t)I\bigr)B^{1/2} , $$
và các trị riêng của $tC + (1 - t)I$ là $t\mu_i + (1 - t)$. Vậy $\det(tA + (1 - t)B) = \det B \prod_i (t\mu_i + 1 - t)$. Hàm lôgarit là lõm, nên $\log(t\mu_i + (1 - t) \cdot 1) \ge t\log\mu_i + (1 - t)\log 1 = t\log\mu_i$. Cộng các bất đẳng thức này:
$$ \log\det\bigl(tA + (1 - t)B\bigr) \ge \log\det B + t(\log\det A - \log\det B) = t\log\det A + (1 - t)\log\det B . $$

Chứng minh thứ hai. Áp dụng @thm:psdm-minkowski cho $tA$ và $(1 - t)B$. Vì $\det(tA)^{1/n} = t(\det A)^{1/n}$, ta được
$$ \det\bigl(tA + (1 - t)B\bigr)^{1/n} \ge t(\det A)^{1/n} + (1 - t)(\det B)^{1/n} . $$
Hàm lôgarit tăng và lõm, nên lôgarit của vế phải lớn hơn hoặc bằng $t\log(\det A)^{1/n} + (1 - t)\log(\det B)^{1/n}$. Nhân với $n$.
:::

::: solution exr:psdm-block-inverse
1. Theo @lem:psdm-basics, khối góc $A$ là xác định dương, và theo phần 1 của @thm:psdm-block, $S \succ 0$. Vậy $A \oplus S$ khả nghịch, và @eq:psdm-factor cho $M^{-1} = L^{-1}(A^{-1} \oplus S^{-1})(L^{-1})^*$. Phép nhân cho thấy
$$ L^{-1} = \begin{pmatrix} I & -A^{-1}B \\ 0 & I \end{pmatrix} , \qquad (L^{-1})^* = \begin{pmatrix} I & 0 \\ -B^*A^{-1} & I \end{pmatrix} . $$
Hàng khối thứ hai của $L^{-1}$ là $(0 \;\; I)$, và cột khối thứ hai của $(L^{-1})^*$ có các khối $0$ và $I$. Vậy khối dưới bên phải của $M^{-1}$ là $S^{-1}$.
2. $S = C - B^*A^{-1}B \preceq C$, và $S \succ 0$. Phần 2 của @prop:psdm-order-rules cho $C^{-1} \preceq S^{-1}$.
3. Ở đây $S = \begin{pmatrix} 4 & 2 \\ 2 & 2 \end{pmatrix}$, nên $S^{-1} = \begin{pmatrix} 1/2 & -1/2 \\ -1/2 & 1 \end{pmatrix}$. Phép nhân với $M$ xác nhận
$$ M^{-1} = \begin{pmatrix} 7/8 & -1/2 & 3/4 \\ -1/2 & 1/2 & -1/2 \\ 3/4 & -1/2 & 1 \end{pmatrix} , $$
và khối dưới bên phải của nó là $S^{-1}$.
:::

::: solution exr:psdm-hilbert-four
Lấy $x_i = y_i = i - \tfrac12$ với $i = 1, 2, 3, 4$. Các số $x_j - x_i = j - i$ với $i < j$ là $1, 2, 3, 1, 2, 1$, với tích $12$. Tử số của @eq:psdm-cauchy-det là $12^2 = 144$. Mẫu số là tích của mọi $i + j - 1$. Bốn hàng cho $1 \cdot 2 \cdot 3 \cdot 4 = 24$, $2 \cdot 3 \cdot 4 \cdot 5 = 120$, $3 \cdot 4 \cdot 5 \cdot 6 = 360$ và $4 \cdot 5 \cdot 6 \cdot 7 = 840$. Tích của chúng là $870912000$, và $144/870912000 = 1/6048000$.
:::

::: solution exr:psdm-cp-rules
1. Cho $[X_{ij}] \in M_{kn}$ là nửa xác định dương. Khi đó $[(\Psi + \Phi)(X_{ij})] = [\Psi(X_{ij})] + [\Phi(X_{ij})]$ là tổng của hai ma trận nửa xác định dương. Với hợp thành, đặt $Y = [\Psi(X_{ij})] \succeq 0$. Khi đó $[\Phi(\Psi(X_{ij}))] = [\Phi(Y_{ij})] \succeq 0$, vì $\Phi$ là $k$-dương.
2. $\Psi_C(E_{ij}) = c_{ij}E_{ij}$. Vậy khối $(i, j)$ của ma trận Choi có một phần tử duy nhất $c_{ij}$ ở vị trí $(i, j)$. Trong $M_{n^2}$, đây là hàng $(i - 1)n + i$ và cột $(j - 1)n + j$. Vậy ma trận Choi chứa $C$ trong các hàng và các cột $(i - 1)n + i$, và các số 0 ở mọi chỗ khác. Sau một phép hoán vị các tọa độ, nó là $C \oplus 0$, nên nó là nửa xác định dương khi và chỉ khi $C$ là nửa xác định dương. Bây giờ, nếu $C \succeq 0$, thì @thm:psdm-choi cho thấy $\Psi_C$ là dương hoàn toàn, và khi đó nó là dương. Nếu $\Psi_C$ là dương, thì $\Psi_C(J) = C \circ J = C$ là nửa xác định dương, vì $J \succeq 0$.

Với $C = \sum_l w_lw_l^*$, @eq:psdm-rank-one-product cho $\Psi_C(X) = \sum_l D_{w_l}XD_{w_l}^*$. Đây là dạng của phần 4 của @thm:psdm-choi với các ma trận đường chéo $V_l = D_{w_l}^*$.
:::

::: solution exr:psdm-commuting-blocks
1. Ma trận $B$ giao hoán với $B^*$, nên nó chuẩn tắc. Tập $\{A, B, C\}$ là một tập các ma trận chuẩn tắc đôi một giao hoán. Theo @thm:spec-commuting, có một ma trận unita $U$ với $U^*AU = \operatorname{diag}(a_i)$, $U^*BU = \operatorname{diag}(b_i)$ và $U^*CU = \operatorname{diag}(c_i)$, trong đó $a_i$ và $c_i$ là số thực. Khi đó $U^*B^*U = \operatorname{diag}(\bar b_i)$. Phép tương đẳng với $U \oplus U$ biến ma trận khối thành ma trận có các khối $\operatorname{diag}(a_i)$, $\operatorname{diag}(b_i)$, $\operatorname{diag}(\bar b_i)$ và $\operatorname{diag}(c_i)$, mỗi khối là một ma trận đường chéo. Sắp xếp lại các tọa độ theo thứ tự $1, n + 1, 2, n + 2, \dots$. Ta được tổng trực tiếp của các ma trận $2 \times 2$ $M_i = \begin{pmatrix} a_i & b_i \\ \bar b_i & c_i \end{pmatrix}$. Một tổng trực tiếp là nửa xác định dương khi và chỉ khi mỗi hạng tử của nó là nửa xác định dương.

   Nếu $a_i > 0$, phần 1 của @thm:psdm-block cho biết $M_i \succeq 0$ khi và chỉ khi $c_i \ge \lvert b_i \rvert^2/a_i$. Nếu $a_i = 0$, phần 3 của @lem:psdm-basics cho biết $M_i \succeq 0$ khi và chỉ khi $b_i = 0$ và $c_i \ge 0$. Trong cả hai trường hợp, $M_i \succeq 0$ khi và chỉ khi $a_i \ge 0$, $c_i \ge 0$ và $a_ic_i - \lvert b_i \rvert^2 \ge 0$. Mặt khác, $A \succeq 0$ nghĩa là $a_i \ge 0$ với mọi $i$, và $C \succeq 0$ nghĩa là $c_i \ge 0$. Ngoài ra $AC - B^*B = U\operatorname{diag}(a_ic_i - \lvert b_i \rvert^2)U^*$. Vậy hai tập điều kiện trùng nhau.

2. $AC = \operatorname{diag}(4, 4)$ và $B^*B = B^2 = 4I$, nên $AC - B^*B = 0$. Ma trận khối là
$$ \begin{pmatrix} 1 & 0 & 0 & 2 \\ 0 & 4 & 2 & 0 \\ 0 & 2 & 4 & 0 \\ 2 & 0 & 0 & 1 \end{pmatrix} , $$
và $x = (1, 0, 0, -1)$ cho $x^*Mx = 1 - 4 + 1 = -2$. Giả thiết giao hoán không thỏa mãn: $AB = \begin{pmatrix} 0 & 2 \\ 8 & 0 \end{pmatrix}$ và $BA = \begin{pmatrix} 0 & 8 \\ 2 & 0 \end{pmatrix}$.
:::

::: solution exr:psdm-square-roots
Đặt $D = \operatorname{diag}(1, 4)$. Một nghiệm $X$ giao hoán với $X^2 = D$, vì $XX^2 = X^2X$. Phần tử $(1, 2)$ của $XD = DX$ cho $4x_{12} = x_{12}$, nên $x_{12} = 0$, và phần tử $(2, 1)$ cho $x_{21} = 0$. Vậy $X = \operatorname{diag}(x_1, x_2)$ với $x_1^2 = 1$ và $x_2^2 = 4$. Các nghiệm là bốn ma trận $\operatorname{diag}(\pm 1, \pm 2)$. Mọi ma trận này đều là ma trận Hermite, và chỉ có $\operatorname{diag}(1, 2)$ là nửa xác định dương. Điều này phù hợp với tính duy nhất của căn bậc hai dương trong @thm:spec-square-root.

Với $X^2 = I$, cho $u$ là một vectơ đơn vị và $X = I - 2uu^*$. Khi đó $X$ là ma trận Hermite và $X^2 = I - 4uu^* + 4u(u^*u)u^* = I$. Với $u = (\cos\theta, \sin\theta)$ và $0 \le \theta < \pi$, không gian riêng của $X$ ứng với trị riêng $-1$ là đường thẳng qua $u$. Các góc khác nhau cho các đường thẳng khác nhau, nên chúng cho vô số nghiệm.
:::

::: solution exr:psdm-lean-schur
Mathlib có toàn bộ phát biểu dưới tên `Matrix.PosSemidef.hadamard`. Chứng minh ở đây không dùng nó. Chứng minh bắt đầu từ `Matrix.PosSemidef.kronecker`, định lý nói rằng tích Kronecker của hai ma trận nửa xác định dương là nửa xác định dương. Mathlib cũng có `Matrix.PosSemidef.submatrix`, định lý nói rằng tính dương được giữ cho ma trận con theo một ánh xạ bất kỳ của các chỉ số. Ánh xạ $i \mapsto (i, i)$ chọn ra các phần tử $a_{ij}b_{ij}$, và đây là các phần tử của `A ⊙ B`.

```lean
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped Kronecker ComplexOrder

variable {n : Type*}

/-- The Schur product theorem: the entrywise product of two positive
semidefinite complex matrices is positive semidefinite. The matrix `A ⊙ B`
is the principal submatrix of `A ⊗ₖ B` on the pairs `(i, i)`. -/
theorem schur_product_posSemidef {A B : Matrix n n ℂ}
    (hA : A.PosSemidef) (hB : B.PosSemidef) : (A ⊙ B).PosSemidef := by
  have h : ((A ⊗ₖ B).submatrix (fun i => (i, i)) (fun i => (i, i))).PosSemidef :=
    (hA.kronecker hB).submatrix (fun i => (i, i))
  have e : (A ⊗ₖ B).submatrix (fun i => (i, i)) (fun i => (i, i)) = A ⊙ B := by
    ext i j
    simp [Matrix.kroneckerMap_apply, Matrix.hadamard_apply]
  rwa [e] at h
```

Chứng minh này đã được kiểm tra bằng Lean 4 và Mathlib trên máy thử của chúng tôi.
:::

::: solution exr:psdm-gcd
1. Cố định $m$. Với $k \in \{1, \dots, m\}$, đặt $g = \gcd(k, m)$ và $d = m/g$. Khi đó $k = gj$ với $1 \le j \le d$, và $\gcd(j, d) = 1$, vì $\gcd(gj, gd) = g\gcd(j, d)$. Ngược lại, một ước $d$ của $m$ và một số $j \le d$ nguyên tố cùng nhau với $d$ cho $k = (m/d)j$ với $\gcd(k, m) = m/d$. Vậy các số $1, \dots, m$ được chia thành các lớp, mỗi lớp ứng với một ước $d$ của $m$, và lớp của $d$ có $\varphi(d)$ phần tử. Đếm chúng: $\sum_{d \mid m} \varphi(d) = m$.
2. Phần tử $(i, j)$ của $E\,\operatorname{diag}(\varphi(d))\,E^{\mathsf T}$ là $\sum_d e_{id}\varphi(d)e_{jd}$. Đây là tổng của $\varphi(d)$ trên các ước chung $d$ của $i$ và $j$. Các ước chung này là các ước của $\gcd(i, j)$, và mọi ước này đều không quá $n$, nên phần 1 cho $\gcd(i, j)$.
3. Một ước $d$ của $i$ thỏa mãn $d \le i$, và $e_{ii} = 1$. Vậy $E$ là ma trận tam giác dưới với các số $1$ trên đường chéo, $\det E = 1$, và $E$ khả nghịch. Ma trận đường chéo có các phần tử dương $\varphi(d) \ge 1$, nên nó là xác định dương. Theo phần 2 của @lem:psdm-basics với ma trận khả nghịch $X = E^{\mathsf T}$, $G$ là xác định dương. Ngoài ra $\det G = \det E \cdot \prod_d \varphi(d) \cdot \det E^{\mathsf T} = \prod_d \varphi(d)$. Với $n = 8$, các giá trị $\varphi(1), \dots, \varphi(8)$ là $1, 1, 2, 2, 4, 2, 6, 4$, và $\det G = 768$.
:::

::: solution exr:psdm-koteljanskii
Định thức của một ma trận con chính không thay đổi khi ta liệt kê các chỉ số của nó theo một thứ tự khác, vì các hàng và các cột di chuyển cùng nhau. Đặt $K = S \cap T$, $P = S \setminus T$ và $Q = T \setminus S$. Nếu $P = \varnothing$, thì $S \subseteq T$, nên $S \cup T = T$ và $S \cap T = S$, và hai vế bằng nhau. Điều tương tự cũng đúng nếu $Q = \varnothing$. Cho $P$ và $Q$ khác rỗng.

Nếu $K = \varnothing$, khẳng định trở thành $\det M[P \cup Q] \le \det M[P] \det M[Q]$. Đây là phần 1 của @thm:psdm-fischer cho $M[P \cup Q]$, được liệt kê với $P$ trước. Theo @lem:psdm-basics, ma trận này là xác định dương.

Cho $K \neq \varnothing$. Ma trận $M[K]$ là xác định dương. Cho $N'$ là phần bù Schur của $M[K]$ trong $M[K \cup P \cup Q]$, với các hàng và các cột trong $P \cup Q$:
$$ N' = M[P \cup Q] - M[P \cup Q, K] \, M[K]^{-1} M[K, P \cup Q] . $$
Theo phần 1 của @thm:psdm-block, nó là xác định dương. Mỗi phần tử của $N'$ chỉ dùng hàng và cột của chính nó trong $P \cup Q$. Vậy phần bù Schur của $M[K]$ trong $M[K \cup P] = M[S]$ là $N'[P]$, và phần bù Schur của $M[K]$ trong $M[T]$ là $N'[Q]$. Công thức định thức sau @eq:psdm-factor cho
$$ \begin{aligned} \det M[S \cup T] &= \det M[K] \det N' , \\ \det M[S] &= \det M[K] \det N'[P] , \qquad \det M[T] = \det M[K] \det N'[Q] . \end{aligned} $$
Vì $\det M[K] > 0$, khẳng định tương đương với $\det N' \le \det N'[P] \det N'[Q]$. Đây là phần 1 của @thm:psdm-fischer cho $N'$.
:::

::: solution exr:psdm-fiedler
1. Theo phần 1 của @thm:psdm-block, ma trận $M_1 = \begin{pmatrix} A & I \\ I & A^{-1} \end{pmatrix}$ là nửa xác định dương, vì phần bù Schur của $A$ là $A^{-1} - A^{-1} = 0$. Tương tự, $M_2 = \begin{pmatrix} A^{-1} & I \\ I & A \end{pmatrix} \succeq 0$. Đặt $P = A \circ A^{-1}$. Tích Schur có tính giao hoán và $I \circ I = I$, nên @thm:psdm-schur-product cho
$$ M_1 \circ M_2 = \begin{pmatrix} P & I \\ I & P \end{pmatrix} \succeq 0 . $$
Ma trận $P$ là ma trận Hermite, vì cả hai thừa số là ma trận Hermite. Với $x \in \mathbb{C}^n$, vectơ $(x, -x)$ cho $2x^*Px - 2x^*x \ge 0$. Vậy $P \succeq I$.
2. Đặt $B = A^{-1}$ và $Q = A \circ B^{\mathsf T}$, với các phần tử $q_{ij} = a_{ij}b_{ji}$. Ma trận này là ma trận Hermite: $\bar q_{ji} = \bar a_{ji}\bar b_{ij} = a_{ij}b_{ji}$. Với $x \in \mathbb{C}^n$, phần tử $(i, i)$ của $D_x^*AD_xB$ là $\sum_j \bar x_ia_{ij}x_jb_{ji}$. Vậy $x^*Qx = \operatorname{tr}(D_x^*AD_xB)$. Đặt $Z = A^{1/2}D_xA^{-1/2}$. Khi đó $Z^*Z = A^{-1/2}D_x^*AD_xA^{-1/2}$, và $\operatorname{tr} Z^*Z = \operatorname{tr}(D_x^*AD_xA^{-1}) = x^*Qx$. Ma trận $Z$ đồng dạng với $D_x$, nên các trị riêng của nó là $x_1, \dots, x_n$. Theo bất đẳng thức Schur,
$$ x^*x = \sum_i \lvert x_i \rvert^2 \le \lVert Z \rVert_F^2 = x^*Qx . $$
Vậy $Q \succeq I$.
3. Cho $e = (1, \dots, 1)$. Khi đó $(Qe)_i = \sum_j a_{ij}b_{ji} = (AB)_{ii} = 1$, nên $Qe = e$.

Với một ma trận thực $A$, ma trận $A^{-1}$ là ma trận thực và đối xứng, nên hai tích trùng nhau. Khi đó phần 3 cho thấy trị riêng nhỏ nhất của $A \circ A^{-1}$ bằng đúng $1$.
:::

::: solution exr:psdm-reduction
1. Cho $X \succeq 0$ có các trị riêng $\lambda_1, \lambda_2 \ge 0$. Khi đó $\Psi_c(X)$ có cùng các vectơ riêng và có các trị riêng $(1 - c)\lambda_1 + \lambda_2$ và $\lambda_1 + (1 - c)\lambda_2$. Với $c \le 1$, cả hai đều lớn hơn hoặc bằng $0$. Với $c > 1$, ma trận $\Psi_c(E_{11}) = \operatorname{diag}(1 - c, 1)$ không nửa xác định dương.
2. $\Psi_c(E_{ij}) = \delta_{ij}I - cE_{ij}$, trong đó $\delta_{ij}$ bằng $1$ khi $i = j$ và bằng $0$ trong các trường hợp khác. Vậy $C_{\Psi_c} = I_4 - c[E_{ij}] = I_4 - c\,ee^*$ với $e = (1, 0, 0, 1)$, như trong chứng minh của @thm:psdm-choi. Vectơ $e$ có $\lvert e \rvert^2 = 2$. Vậy $C_{\Psi_c}e = (1 - 2c)e$, và mỗi vectơ trực giao với $e$ là một vectơ riêng ứng với $1$. Các trị riêng là $1, 1, 1$ và $1 - 2c$. Theo @thm:psdm-choi, $\Psi_c$ là dương hoàn toàn khi và chỉ khi $1 - 2c \ge 0$, tức là $c \le \tfrac12$.
3. Lấy $[E_{ij}] = ee^* \succeq 0$ trong $M_4$. Ảnh của nó là $C_{\Psi_c}$, và ma trận này có trị riêng $1 - 2c < 0$. Vậy $\Psi_c$ là dương nhưng không $2$-dương.

Với $c = 1$, $\Psi_1(X) = \begin{pmatrix} x_{22} & -x_{12} \\ -x_{21} & x_{11} \end{pmatrix}$, và ma trận này bằng $WX^{\mathsf T}W^*$ với $W = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Vậy $\Psi_1$ là phép chuyển vị theo sau bởi một phép tương đẳng unita. Với $\tfrac12 < c < 1$, ta được các ví dụ khác.
:::

::: solution exr:psdm-riccati
1. Đặt $C = A^{-1/2}BA^{-1/2}$, sao cho $G = A^{1/2}C^{1/2}A^{1/2}$. Khi đó
$$ GA^{-1}G = A^{1/2}C^{1/2}A^{1/2}A^{-1}A^{1/2}C^{1/2}A^{1/2} = A^{1/2}CA^{1/2} = B . $$
Cho $X \succ 0$ với $XA^{-1}X = B$, và đặt $Y = A^{-1/2}XA^{-1/2}$. Khi đó theo @lem:psdm-basics, $Y \succ 0$, và $Y^2 = A^{-1/2}XA^{-1}XA^{-1/2} = C$. Theo tính duy nhất trong @thm:spec-square-root, $Y = C^{1/2}$. Vậy $X = A^{1/2}C^{1/2}A^{1/2} = G$.
2. Lấy nghịch đảo hai vế của $GA^{-1}G = B$: $G^{-1}AG^{-1} = B^{-1}$. Vậy $X = G^{-1} \succ 0$ là nghiệm của $X(A^{-1})^{-1}X = B^{-1}$. Đây là phương trình của phần 1 cho cặp $A^{-1}$ và $B^{-1}$. Theo phần 1, $G^{-1} = A^{-1} \mathbin{\#} B^{-1}$.
3. Từ $GA^{-1}G = B$, ta được $A^{-1} = G^{-1}BG^{-1}$, và do đó $A = GB^{-1}G$. Vậy $G$ là một nghiệm xác định dương của $XB^{-1}X = A$. Theo phần 1 cho cặp $(B, A)$, $G = B \mathbin{\#} A$.
:::

::: solution exr:psdm-distance-powers
Đặt $d_{ij} = \lvert p_i - p_j \rvert^2$. Theo @cor:psdm-distances, ma trận $D = [d_{ij}]$ là xác định âm có điều kiện, và đây là trường hợp $r = 2$.

Cho $0 < r < 2$. Trước hết, $c_r$ là một số dương hữu hạn. Với $0 < v \le 1$, hàm dưới dấu tích phân không quá $v \cdot v^{-1 - r/2} = v^{-r/2}$, và $r/2 < 1$. Với $v \ge 1$, hàm này không quá $v^{-1 - r/2}$, và $r/2 > 0$. Với $s > 0$, thay $v = us^2$ vào tích phân của công thức. Khi đó $du = s^{-2}dv$ và $u^{-1 - r/2} = s^{2 + r}v^{-1 - r/2}$, nên tích phân bằng $s^rc_r$. Với $s = 0$, cả hai vế đều bằng $0$.

Cho $x \in \mathbb{C}^n$ với $\sum_i x_i = 0$, và đặt $E_u = [e^{-ud_{ij}}]$. Vì $x^*Jx = \lvert \sum_i x_i \rvert^2 = 0$, ta được $x^*[1 - e^{-ud_{ij}}]x = -x^*E_ux$. Công thức với $s = \lvert p_i - p_j \rvert$ cho $\lvert p_i - p_j \rvert^r = c_r^{-1}\int_0^\infty (1 - e^{-ud_{ij}})u^{-1 - r/2}\,du$. Mỗi tích phân trong $n^2$ tích phân này hội tụ, nên ta có thể cộng chúng:
$$ \sum_{i, j} \bar x_ix_j\lvert p_i - p_j \rvert^r = -\frac{1}{c_r}\int_0^\infty x^*E_ux \; u^{-1 - r/2} \, du \le 0 , $$
vì theo @thm:psdm-schoenberg, $E_u \succeq 0$ với mọi $u > 0$.

Ma trận $[\lvert p_i - p_j \rvert^r]$ là ma trận thực đối xứng với đường chéo bằng $0$. Theo @cor:psdm-distances, có các điểm $q_1, \dots, q_n \in \mathbb{R}^{n - 1}$ với $\lvert q_i - q_j \rvert^2 = \lvert p_i - p_j \rvert^r$, tức là $\lvert q_i - q_j \rvert = \lvert p_i - p_j \rvert^{r/2}$. Với các điểm $0, 1, 2$ và $r = 1$, ta cần các bình phương khoảng cách $1$, $1$ và $2$. Các điểm $q_1 = (1, 0)$, $q_2 = (0, 0)$ và $q_3 = (0, 1)$ có các bình phương khoảng cách này.
:::
