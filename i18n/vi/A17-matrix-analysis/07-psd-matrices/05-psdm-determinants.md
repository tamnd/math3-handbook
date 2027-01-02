---
title: Các bất đẳng thức cho định thức
source: content/A17-matrix-analysis/07-psd-matrices/05-psdm-determinants.md
source_hash: "65bc706b"
translator: agent
reviewed_by: ""
---

Với một ma trận nửa xác định dương cỡ $2 \times 2$, $\det M = m_{11}m_{22} - |m_{12}|^2 \le m_{11}m_{22}$. Định thức nhiều nhất bằng tích các phần tử đường chéo, và các phần tử ngoài đường chéo chỉ có thể làm nó nhỏ đi. Mục này chứng minh bốn bất đẳng thức thuộc loại này. Phép kiểm tra khối của Mục 7.2 cho hai bất đẳng thức đầu, và định lý tích Schur cho bất đẳng thức thứ ba.

## Fischer và Hadamard

::: theorem thm:psdm-fischer (Các bất đẳng thức Fischer và Hadamard) {lean="none: Mathlib không có các bất đẳng thức này cho các ma trận nửa xác định dương"}
Cho ma trận $M = \begin{pmatrix} A & B \\ B^* & C \end{pmatrix}$ của @eq:psdm-block là nửa xác định dương.

1. $\det M \le \det A \det C$. Nếu $M \succ 0$, dấu bằng xảy ra khi và chỉ khi $B = 0$.
2. $\det M \le m_{11}m_{22} \cdots m_{nn}$, trong đó $n = p + q$. Nếu $M \succ 0$, dấu bằng xảy ra khi và chỉ khi $M$ là ma trận đường chéo.
:::

::: proof
Phần 1. Trước hết cho $A$ suy biến, và cho $Ax = 0$ với $x \neq 0$. Khi đó $B^*x = 0$ theo @cor:psdm-block-cs. Vậy vectơ $(x, 0)$ nằm trong hạt nhân của $M$, và $\det M = 0 = \det A \det C$.

Bây giờ cho $A \succ 0$, và cho $S = C - B^*A^{-1}B$ là phần bù Schur. Khi đó $\det M = \det A \det S$ theo @eq:psdm-factor, và $S \succeq 0$ theo @thm:psdm-block. Ngoài ra $S \preceq C$, vì $B^*A^{-1}B \succeq 0$. Ta chỉ ra rằng $\det S \le \det C$. Nếu $C$ suy biến, cho $Cy = 0$ với $y \neq 0$. Khi đó $0 \le y^*Sy \le y^*Cy = 0$, nên $Sy = 0$ theo phần 4 của @lem:psdm-basics, và $\det S = 0$. Nếu $C \succ 0$, đặt $Z = C^{-1/2}SC^{-1/2}$. Khi đó $Z \succeq 0$ và $I - Z = C^{-1/2}(C - S)C^{-1/2} \succeq 0$ theo phần 2 của @lem:psdm-basics. Vậy các trị riêng của $Z$ nằm trong $[0, 1]$, và
$$ \frac{\det S}{\det C} = \det Z \le 1 . $$
Điều này chứng minh $\det M \le \det A \det C$.

Cho $M \succ 0$. Khi đó $A$, $C$ và $S$ là xác định dương, và dấu bằng xảy ra khi và chỉ khi $\det Z = 1$. Mọi trị riêng của $Z$ nằm trong $(0, 1]$, nên $\det Z = 1$ có nghĩa là tất cả chúng đều bằng $1$. Điều này đúng khi và chỉ khi $Z = I$, tức là $S = C$. Bây giờ $C - S = B^*A^{-1}B = (A^{-1/2}B)^*(A^{-1/2}B)$, và ma trận này bằng $0$ khi và chỉ khi $A^{-1/2}B = 0$, tức là $B = 0$.

Phần 2. Ta dùng quy nạp theo $n$. Với $n = 1$ không có gì phải chứng minh. Với $n \ge 2$, áp dụng phần 1 với $p = 1$. Nó cho $\det M \le m_{11}\det M'$, trong đó $M'$ là ma trận con chính ở các hàng và các cột $2, \dots, n$. Ma trận $M'$ là nửa xác định dương, và theo giả thiết quy nạp $\det M' \le m_{22} \cdots m_{nn}$. Nếu $M \succ 0$ và dấu bằng xảy ra, thì cả hai bước đều là đẳng thức. Vậy theo phần 1, hàng thứ nhất của $M$ bằng $0$ ngoài đường chéo, và theo giả thiết quy nạp $M'$ là ma trận đường chéo. Một ma trận đường chéo $M$ cho dấu bằng.
:::

Bất đẳng thức Hadamard cũng là @lem:pert-hadamard của Chương 6. Một ma trận $X$ với các cột $x_1, \dots, x_n$ cho ma trận nửa xác định dương $M = X^*X$ với $\det M = |\det X|^2$ và $m_{jj} = \lvert x_j \rvert^2$. Vậy phần 2 của @thm:psdm-fischer là bình phương của bất đẳng thức $|\det X| \le \lvert x_1 \rvert \cdots \lvert x_n \rvert$. Chứng minh ở đây cũng cho trường hợp dấu bằng.

Điều kiện $M \succ 0$ là cần cho các trường hợp dấu bằng. Ma trận $M$ cỡ $3 \times 3$ có mọi phần tử bằng $1$ là nửa xác định dương. Với $p = 2$ nó có $\det M = 0 = \det A \det C$, và $B \neq 0$.

Với ma trận của @ex:psdm-elimination, bất đẳng thức Fischer với $A = (4)$ là $16 \le 4 \cdot 14 = 56$, và bất đẳng thức Hadamard là $16 \le 4 \cdot 5 \cdot 3 = 60$.

## Bất đẳng thức Oppenheim

Bất đẳng thức Hadamard là trường hợp $B = I$ của định lý tiếp theo, **bất đẳng thức Oppenheim**, vì $A \circ I$ là phần đường chéo của $A$.

::: theorem thm:psdm-oppenheim (Bất đẳng thức Oppenheim) {lean="none: Mathlib không có bất đẳng thức này"}
Cho $A, B \in M_n$ là nửa xác định dương. Khi đó
$$ \det(A \circ B) \ge \det A \cdot b_{11}b_{22} \cdots b_{nn} . $$ {#eq:psdm-oppenheim}
:::

::: proof
Ma trận $A \circ B$ là nửa xác định dương theo @thm:psdm-schur-product, nên định thức của nó ít nhất bằng $0$. Nếu $\det A = 0$, khẳng định được suy ra. Cho $A \succ 0$. Ta dùng quy nạp theo $n$, và $n = 1$ cho dấu bằng. Cho $n \ge 2$ và tách hàng và cột thứ nhất ra,
$$ A = \begin{pmatrix} a_{11} & a^* \\ a & A_{22} \end{pmatrix} , \qquad B = \begin{pmatrix} b_{11} & b^* \\ b & B_{22} \end{pmatrix} . $$
Khối góc $A_{22}$ là xác định dương. Chuyển tọa độ thứ nhất xuống cuối. Ma trận $\begin{pmatrix} A_{22} & a \\ a^* & a_{11} \end{pmatrix}$ có cùng định thức với $A$, và phần bù Schur của $A_{22}$ trong nó là $s = a_{11} - a^*A_{22}^{-1}a$. Theo @eq:psdm-factor, $\det A = \det A_{22} \cdot s$, nên $s > 0$. Đặt $\hat A = A - sE_{11}$, trong đó $E_{11}$ có phần tử $1$ ở vị trí $(1, 1)$ và các số 0 ở mọi chỗ khác. Sau phép chuyển tọa độ như trên, phần bù Schur của $A_{22}$ trong $\hat A$ là $a_{11} - s - a^*A_{22}^{-1}a = 0$. Vậy $\hat A \succeq 0$ theo phần 1 của @thm:psdm-block, và $\hat A \circ B \succeq 0$ theo @thm:psdm-schur-product.

Bây giờ $A \circ B = \hat A \circ B + sb_{11}E_{11}$. Định thức tuyến tính theo phần tử $(1, 1)$: khai triển theo hàng thứ nhất cho $\det(X + tE_{11}) = \det X + t\det X'$, trong đó $X'$ là ma trận nhận được từ $X$ khi xóa hàng và cột thứ nhất. Ở đây $X = \hat A \circ B$ và $X' = A_{22} \circ B_{22}$. Vậy
$$ \det(A \circ B) = \det(\hat A \circ B) + sb_{11}\det(A_{22} \circ B_{22}) \ge sb_{11}\det(A_{22} \circ B_{22}) . $$
Theo giả thiết quy nạp, $\det(A_{22} \circ B_{22}) \ge \det A_{22} \cdot b_{22} \cdots b_{nn}$. Vì $s\det A_{22} = \det A$, điều này cho @eq:psdm-oppenheim.
:::

::: corollary cor:psdm-oppenheim-det (Định thức của một tích Schur) {lean="none: Mathlib không có bất đẳng thức này"}
Nếu $A, B \in M_n$ là nửa xác định dương, thì $\det(A \circ B) \ge \det A \det B$.
:::

::: proof
Theo bất đẳng thức Hadamard (@thm:psdm-fischer), $b_{11} \cdots b_{nn} \ge \det B$. Dùng điều này trong @eq:psdm-oppenheim, ở đó $\det A \ge 0$.
:::

Với $A = B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ ta được $A \circ B = \begin{pmatrix} 4 & 1 \\ 1 & 1 \end{pmatrix}$. Ba số là $\det(A \circ B) = 3$, $\det A \cdot b_{11}b_{22} = 2$ và $\det A \det B = 1$.

## Bất đẳng thức Minkowski

::: theorem thm:psdm-minkowski (Bất đẳng thức Minkowski cho định thức) {lean="none: Mathlib không có bất đẳng thức này"}
Cho $A, B \in M_n$ là nửa xác định dương. Khi đó
$$ \det(A + B)^{1/n} \ge (\det A)^{1/n} + (\det B)^{1/n} . $$ {#eq:psdm-minkowski}
:::

::: proof
Ta dùng bất đẳng thức giữa trung bình cộng và trung bình nhân: với các số $t_1, \dots, t_n \ge 0$,
$$ (t_1t_2 \cdots t_n)^{1/n} \le \frac{t_1 + \dots + t_n}{n} . $$
Nếu một $t_i$ nào đó bằng $0$, vế trái bằng $0$. Trong trường hợp còn lại, áp dụng bất đẳng thức Jensen (@prop:jensen-finite) cho hàm lồi $-\log$ trên $(0, \infty)$ với các trọng số bằng nhau $1/n$, rồi lấy hàm mũ.

Trước hết cho $A \succ 0$. Đặt $C = A^{-1/2}BA^{-1/2}$, với các trị riêng $\mu_1, \dots, \mu_n \ge 0$. Khi đó $A + B = A^{1/2}(I + C)A^{1/2}$, nên
$$ \det(A + B) = \det A \prod_{i = 1}^n (1 + \mu_i) , \qquad \det B = \det A \prod_{i = 1}^n \mu_i . $$
Áp dụng bất đẳng thức trung bình cho các số $1/(1 + \mu_i)$ và cho các số $\mu_i/(1 + \mu_i)$, rồi cộng lại:
$$ \prod_{i = 1}^n \Bigl(\frac{1}{1 + \mu_i}\Bigr)^{1/n} + \prod_{i = 1}^n \Bigl(\frac{\mu_i}{1 + \mu_i}\Bigr)^{1/n} \le \frac1n \sum_{i = 1}^n \frac{1 + \mu_i}{1 + \mu_i} = 1 . $$
Nhân với $\prod_i (1 + \mu_i)^{1/n}$. Điều này cho $1 + \prod_i \mu_i^{1/n} \le \prod_i (1 + \mu_i)^{1/n}$. Nhân với $(\det A)^{1/n}$ để được @eq:psdm-minkowski.

Nếu $A$ suy biến và $B \succ 0$, đổi chỗ $A$ và $B$. Nếu cả hai đều suy biến, vế phải bằng $0$, và vế trái ít nhất bằng $0$, vì $A + B \succeq 0$.
:::

Với $A = B$, cả hai vế của @eq:psdm-minkowski đều bằng $2(\det A)^{1/n}$. Với $0 \le t \le 1$, áp dụng định lý cho $tA$ và $(1 - t)B$, và dùng $\det(tA)^{1/n} = t(\det A)^{1/n}$. Vậy $A \mapsto (\det A)^{1/n}$ là hàm lõm trên các ma trận nửa xác định dương. Một bài tập chứng minh rằng $\log\det$ là hàm lõm trên các ma trận xác định dương.

::: check chk:psdm-determinants
1. Kiểm tra bất đẳng thức Fischer cho $M = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ với $p = 1$.
2. Dùng @cor:psdm-block-cs để giải thích vì sao một ma trận nửa xác định dương có một khối góc $A$ suy biến thì suy biến.
3. Kiểm tra bất đẳng thức Minkowski với $A = \operatorname{diag}(1, 4)$ và $B = \operatorname{diag}(4, 1)$.
:::
