---
title: Phần bù Schur
source: content/C3-numerical-linear-algebra/03-lu-cholesky/04-luc-schur.md
source_hash: "ab8ea899"
translator: agent
reviewed_by: ""
---

Dạng tích ngoài @eq:luc-outer để lại sau một bước ma trận $A_{22} - v w^{\mathsf T}/a_{11}$, và dạng khối @eq:luc-blocked để lại $A_{22} - L_{21} U_{12}$. Cả hai là cùng một đối tượng, phần bù Schur, và nó giải thích vì sao phép khử giữ các tính chất tốt của một ma trận.

## Định nghĩa và phép phân tích khối

::: definition def:luc-schur-complement (Phần bù Schur)
Cho $A$ là một ma trận $n \times n$ ở dạng khối
$$ A = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix} , $$
với $A_{11}$ cấp $k$ và khả nghịch. **Phần bù Schur** của $A_{11}$ trong $A$ là ma trận cấp $n - k$
$$ S = A_{22} - A_{21} A_{11}^{-1} A_{12} . $$ {#eq:luc-schur}
:::

::: lean def:luc-schur-complement
:::

Với $k = 1$, khối $A_{11}$ là số $a_{11}$, và $S$ là ma trận của @eq:luc-outer.

::: proposition prop:luc-schur-det (Phép khử theo khối)
Cho $A$, $A_{11}$ và $S$ như trong @def:luc-schur-complement.

1. $A = \begin{pmatrix} I & 0 \\ A_{21} A_{11}^{-1} & I \end{pmatrix} \begin{pmatrix} A_{11} & A_{12} \\ 0 & S \end{pmatrix}$, và $\det A = \det A_{11} \cdot \det S$.
2. $A$ khả nghịch khi và chỉ khi $S$ khả nghịch, và khi đó khối $(2, 2)$ của $A^{-1}$ là $S^{-1}$.
3. Nếu phép khử không chọn trụ chạy $k$ bước trên $A$ với các phần tử trụ khác không, thì khối đang xử lý sau $k$ bước này là $S$.
:::

::: proof
1. Nhân ra: khối $(2, 1)$ của tích là $A_{21} A_{11}^{-1} A_{11} = A_{21}$, và khối $(2, 2)$ là $A_{21} A_{11}^{-1} A_{12} + S = A_{22}$. Nhân tử thứ nhất là tam giác dưới đơn vị theo khối, nên định thức của nó là 1. Nhân tử thứ hai là tam giác trên theo khối, nên định thức của nó là $\det A_{11} \det S$.
2. Theo phần 1, $\det A = 0$ khi và chỉ khi $\det S = 0$. Nếu cả hai khả nghịch, thì $A^{-1}$ là nghịch đảo của nhân tử thứ hai nhân với nghịch đảo của nhân tử thứ nhất. Nghịch đảo của nhân tử thứ hai có $S^{-1}$ ở khối $(2, 2)$ và 0 ở khối $(2, 1)$. Nghịch đảo của nhân tử thứ nhất là $\begin{pmatrix} I & 0 \\ -A_{21} A_{11}^{-1} & I \end{pmatrix}$. Trong tích, khối $(2, 2)$ là $0 \cdot 0 + S^{-1} I = S^{-1}$.
3. Mỗi bước của phép khử áp dụng @eq:luc-outer cho khối đang xử lý. Sau $k$ bước, điều này cho
$$ A = \begin{pmatrix} L_{11} & 0 \\ L_{21} & I \end{pmatrix} \begin{pmatrix} U_{11} & U_{12} \\ 0 & \tilde{A}_{22} \end{pmatrix} , $$
trong đó $L_{11}$ là tam giác dưới đơn vị, $U_{11}$ là tam giác trên với $k$ phần tử trụ khác không trên đường chéo, và $\tilde{A}_{22}$ là khối đang xử lý. So sánh các khối: $A_{11} = L_{11} U_{11}$, nên $A_{11}$ khả nghịch, và $A_{12} = L_{11} U_{12}$, $A_{21} = L_{21} U_{11}$ và $A_{22} = L_{21} U_{12} + \tilde{A}_{22}$. Do đó
$$ \tilde{A}_{22} = A_{22} - L_{21} U_{12} = A_{22} - (A_{21} U_{11}^{-1})(L_{11}^{-1} A_{12}) = A_{22} - A_{21} A_{11}^{-1} A_{12} = S . $$
:::

::: lean prop:luc-schur-det
:::

Phần 3 nói rằng phép khử không phụ thuộc vào cách nó được gom nhóm. Khử từng cột một hay một khối $k$ cột cùng lúc, như thuật toán khối làm, thì cùng một ma trận còn lại. Nó cũng cho các phần tử trụ theo các định thức. Gọi $A_k$ là khối đầu cấp $k$. Theo các phần 1 và 3, $\det A_k$ là tích của $k$ phần tử trụ đầu tiên, nên phần tử trụ của bước $k$ là $\det A_k / \det A_{k - 1}$. Đây là công thức mà Wilkinson dùng để xây dựng cận @eq:luc-complete-bound.

Lấy ma trận
$$ A = \begin{pmatrix} 2 & 1 & 1 \\ 4 & 3 & 3 \\ 8 & 7 & 9 \end{pmatrix} . $$
Phần bù Schur của $a_{11} = 2$ là
$$ S_1 = \begin{pmatrix} 3 & 3 \\ 7 & 9 \end{pmatrix} - \frac{1}{2} \begin{pmatrix} 4 \\ 8 \end{pmatrix} \begin{pmatrix} 1 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ 3 & 5 \end{pmatrix} , $$
với $\det S_1 = 2$, nên $\det A = 2 \cdot 2 = 4$. Với $k = 2$, khối $A_{11} = \begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix}$ có $A_{11}^{-1} \begin{pmatrix} 1 \\ 3 \end{pmatrix} = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$, và phần bù Schur là $S_2 = 9 - (8, 7) \cdot (0, 1)^{\mathsf T} = 2$. Nó cũng là phần bù Schur của phần tử 1 trong $S_1$, cụ thể là $5 - 3 \cdot 1 = 2$. Phép kiểm thử `TestSchur` tính cả hai phần bù và định thức.

## Những gì phần bù Schur giữ lại

::: theorem thm:luc-schur-spd (Phần bù Schur của các ma trận xác định dương)
Cho $A$ đối xứng và [[positive-definite|xác định dương]], ở dạng khối của @def:luc-schur-complement. Khi đó $A_{11}$ xác định dương, do đó khả nghịch, và phần bù Schur $S$ đối xứng và xác định dương.
:::

::: proof
Với $x \ne 0$ có độ dài $k$, $x^{\mathsf T} A_{11} x$ là dạng toàn phương của $A$ tại vectơ $(x, 0)$, nên nó dương. Vì $A$ đối xứng, $A_{21} = A_{12}^{\mathsf T}$, và $S^{\mathsf T} = A_{22}^{\mathsf T} - A_{12}^{\mathsf T} A_{11}^{-\mathsf T} A_{21}^{\mathsf T} = S$. Cho $y \ne 0$ có độ dài $n - k$, và đặt $x = -A_{11}^{-1} A_{12} y$. Khi đó
$$ \begin{pmatrix} x \\ y \end{pmatrix}^{\mathsf T} A \begin{pmatrix} x \\ y \end{pmatrix} = x^{\mathsf T} A_{11} x + 2 x^{\mathsf T} A_{12} y + y^{\mathsf T} A_{22} y = y^{\mathsf T} A_{21} A_{11}^{-1} A_{12} y - 2 y^{\mathsf T} A_{21} A_{11}^{-1} A_{12} y + y^{\mathsf T} A_{22} y , $$
và biểu thức này là $y^{\mathsf T} S y$. Vectơ $(x, y)$ khác 0, nên $y^{\mathsf T} S y > 0$.
:::

::: lean thm:luc-schur-spd
:::

Với $k = 1$, định lý cho lại sự tồn tại của [[cholesky-factorization|phân tích Cholesky]] (@thm:cholesky): phần tử trụ $a_{11}$ dương, phần bù Schur xác định dương, và quy nạp làm phần còn lại. Vậy phép khử không chọn trụ không bao giờ thất bại trên một ma trận xác định dương, và mọi phần tử trụ đều dương. Phép kiểm thử `TestSchur` kiểm tra điều này trên các ma trận xác định dương ngẫu nhiên cấp 12 với mọi $k$.

Điều tương tự đúng cho tính chéo trội. C1 đã chứng minh rằng một bước của phép khử giữ tính chéo trội ngặt theo hàng (@thm:dls-diagonal-dominance).

::: proposition prop:luc-dominance-kept (Phần bù Schur của các ma trận chéo trội) {lean="none: C1 chỉ gắn trường hợp một bước, thm:dls-diagonal-dominance, còn k bước cần tính chất thương của phần bù Schur, mà Mathlib không có"}
Nếu $A$ [[strictly-diagonally-dominant|chéo trội ngặt]] theo hàng, thì với mọi $k$, khối $A_{11}$ khả nghịch và phần bù Schur của $A_{11}$ chéo trội ngặt theo hàng. Điều tương tự đúng theo cột.
:::

::: proof
Theo @thm:dls-diagonal-dominance, phép khử không chọn trụ chạy $k$ bước với các phần tử trụ khác không, và mỗi khối đang xử lý chéo trội ngặt theo hàng. Theo phần 3 của @prop:luc-schur-det, $A_{11}$ khả nghịch và khối đang xử lý sau $k$ bước là $S$. Theo cột, áp dụng điều này cho $A^{\mathsf T}$: phần bù Schur của $A_{11}^{\mathsf T}$ trong $A^{\mathsf T}$ là $A_{22}^{\mathsf T} - A_{12}^{\mathsf T} A_{11}^{-\mathsf T} A_{21}^{\mathsf T} = S^{\mathsf T}$.
:::

Phương pháp đa mặt trước của @sec:spm-nested-dissection chuyển các phần bù Schur lên theo một cây, và phép phân rã miền giải một hệ phần bù Schur trên các mặt phân cách.

::: check chk:luc-schur
1. Tính phần bù Schur của $a_{11} = 4$ trong $\begin{pmatrix} 4 & 2 \\ 2 & 5 \end{pmatrix}$, và từ đó tính định thức.
2. Vì sao phần bù Schur của một ma trận đối xứng là đối xứng?
3. Nếu $A$ xác định dương cấp 5, có bao nhiêu phần tử trụ của phép khử không chọn trụ là dương?
:::
