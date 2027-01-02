---
title: Tích Schur
source: content/A17-matrix-analysis/07-psd-matrices/04-psdm-schur-product.md
source_hash: "c27af808"
translator: agent
reviewed_by: ""
---

Tích thông thường của hai ma trận nửa xác định dương không nhất thiết là ma trận Hermite. Tích theo từng phần tử thì bảo toàn tính dương, và mục này chứng minh điều đó.

::: definition def:psdm-schur-product (Tích Schur) {lean="none: Mathlib có tích này dưới tên Matrix.hadamard, và chúng tôi chưa gắn định nghĩa này với nó"}
**Tích Schur** của hai ma trận $A = [a_{ij}]$ và $B = [b_{ij}]$ trong $M_{m, n}$ là ma trận $A \circ B = [a_{ij}b_{ij}]$ trong $M_{m, n}$. Nó cũng được gọi là tích Hadamard.
:::

Tích Schur có tính giao hoán, tính kết hợp và là song tuyến tính. Phần tử đơn vị của nó là ma trận $J$ có mọi phần tử bằng $1$, nên $J \circ X = X$ với mỗi $X$. Với các ma trận đường chéo $D$ và $D'$ ta có $D(A \circ B)D' = (DAD') \circ B$, vì cả hai vế có các phần tử $d_ia_{ij}b_{ij}d'_j$. Với một vectơ $v \in \mathbb{C}^n$, cho $D_v$ là ma trận đường chéo có đường chéo $v$. Ma trận $vv^*$ có các phần tử $v_i\bar v_j$, nên
$$ A \circ (vv^*) = D_vAD_v^* . $$ {#eq:psdm-rank-one-product}

## Định lý tích Schur

Kết quả tiếp theo là **định lý tích Schur**.

::: theorem thm:psdm-schur-product (Định lý tích Schur) {lean="none: Mathlib có phần đầu dưới tên Matrix.PosSemidef.hadamard, nhưng không có trường hợp xác định dương với một đường chéo dương"}
Cho $A, B \in M_n$ là nửa xác định dương.

1. Tích Schur $A \circ B$ là nửa xác định dương.
2. Nếu $A \succ 0$ và mọi phần tử đường chéo của $B$ đều dương, thì $A \circ B \succ 0$.
:::

::: proof
Viết $B = \sum_{k = 1}^n \mu_kv_kv_k^*$ với các trị riêng $\mu_k \ge 0$ và một cơ sở trực chuẩn gồm các vectơ riêng $v_k$. Tích Schur tuyến tính theo $B$, nên @eq:psdm-rank-one-product cho
$$ A \circ B = \sum_{k = 1}^n \mu_k D_{v_k}AD_{v_k}^* . $$
Mỗi số hạng là nửa xác định dương theo @lem:psdm-basics, và tổng cũng vậy. Điều này chứng minh phần 1.

Với phần 2, cho $x \in \mathbb{C}^n$ với $x^*(A \circ B)x = 0$. Khi đó
$$ 0 = \sum_{k = 1}^n \mu_k (D_{v_k}^*x)^*A(D_{v_k}^*x) , $$
và mỗi số hạng ít nhất bằng $0$. Vậy $D_{v_k}^*x = 0$ với mỗi $k$ có $\mu_k > 0$, vì $A \succ 0$. Vectơ $D_{v_k}^*x$ có các phần tử $\bar v_{k, i}x_i$. Bây giờ giả sử $x_i \neq 0$ với một $i$ nào đó. Khi đó $v_{k, i} = 0$ với mọi $k$ có $\mu_k > 0$, và $b_{ii} = \sum_k \mu_k|v_{k, i}|^2 = 0$. Điều này sai, nên $x = 0$, và $A \circ B \succ 0$.
:::

::: remark rem:psdm-schur-kronecker (Một chứng minh thứ hai bằng tích Kronecker)
Cho $A, B \succeq 0$ trong $M_n$, và đặt $X = A^{1/2} \otimes B^{1/2}$. Theo các quy tắc của @prop:tp-kronecker-rules, $X$ là ma trận Hermite và $X^2 = A \otimes B$. Vậy $A \otimes B \succeq 0$ theo @lem:psdm-basics. Theo @def:tp-kronecker, phần tử của $A \otimes B$ ở hàng $(i - 1)n + i$ và cột $(j - 1)n + j$ là $a_{ij}b_{ij}$. Vậy $A \circ B$ là ma trận con chính của $A \otimes B$ ở các hàng và các cột này, và nó là nửa xác định dương. Bài tập Lean của chương này đi theo chứng minh này.
:::

::: example ex:psdm-unit-product (Phần tử đơn vị và một phần tử đường chéo bằng số 0)
Ma trận $J = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ là nửa xác định dương và suy biến, và $J \circ X = X$ với mỗi $X \in M_2$. Vậy một tích Schur có một thừa số suy biến vẫn có thể xác định dương, chẳng hạn $J \circ I = I$. Nó cũng có thể suy biến: $J \circ J = J$. Trong phần 2, đường chéo của $B$ là quan trọng. Với $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} \succ 0$ và $B = \operatorname{diag}(1, 0)$ ta được $A \circ B = \operatorname{diag}(2, 0)$, ma trận này suy biến.
:::

## Chuẩn của một tích Schur

Ánh xạ $B \mapsto A \circ B$ với một ma trận nửa xác định dương $A$ cố định làm chuẩn thay đổi nhiều nhất bằng phần tử đường chéo lớn nhất của $A$. Chứng minh kết hợp định lý trên với phép kiểm tra khối của Mục 7.2.

::: corollary cor:psdm-schur-multiplier (Chuẩn của một tích Schur) {lean="none: Mathlib không phát biểu cận này"}
Cho $A \in M_n$ là nửa xác định dương, và cho $B \in M_n$ là một ma trận bất kỳ. Khi đó
$$ \lVert A \circ B \rVert \le \bigl(\max_i a_{ii}\bigr) \lVert B \rVert . $$ {#eq:psdm-schur-multiplier}
Dấu bằng xảy ra với $B = I$.
:::

::: proof
Đặt $c = \lVert B \rVert$ và $d = \max_i a_{ii}$. Nếu $c = 0$, thì $B = 0$. Nếu $d = 0$, thì $A = 0$ theo phần 3 của @lem:psdm-basics. Trong cả hai trường hợp, cả hai vế đều bằng $0$. Cho $c, d > 0$. Khi đó $B^*B \preceq c^2I$ theo phần 6 của @lem:psdm-basics, và phần 1 của @thm:psdm-block cho
$$ \begin{pmatrix} cI & B \\ B^* & cI \end{pmatrix} \succeq 0 , \qquad \begin{pmatrix} A & A \\ A & A \end{pmatrix} = \begin{pmatrix} I \\ I \end{pmatrix} A \begin{pmatrix} I & I \end{pmatrix} \succeq 0 . $$
Tích Schur của chúng là nửa xác định dương theo @thm:psdm-schur-product. Cho $D$ là phần đường chéo của $A$. Vì $A$ là ma trận Hermite, $A \circ B^* = (A \circ B)^*$, và tích đó là
$$ \begin{pmatrix} cD & A \circ B \\ (A \circ B)^* & cD \end{pmatrix} \succeq 0 . $$
Cộng thêm ma trận $c(dI - D) \oplus c(dI - D)$, ma trận này nửa xác định dương. Vậy ma trận khối có các khối góc $cdI$ và khối $A \circ B$ là nửa xác định dương. Phần 1 của @thm:psdm-block cho $(A \circ B)^*(A \circ B) \preceq (cd)^2I$, và phần 6 của @lem:psdm-basics cho $\lVert A \circ B \rVert \le cd$. Với $B = I$, tích $A \circ I = D$ có chuẩn $d$.
:::

Với $A = J$, hệ quả chỉ nói rằng $\lVert B \rVert \le \lVert B \rVert$. Với $A = I$, nó nói rằng phần đường chéo của $B$ có chuẩn nhiều nhất là $\lVert B \rVert$.

## Hàm theo từng phần tử

Với $A \in M_n$ và $k \ge 1$, viết $A^{\circ k} = A \circ \dots \circ A$ với $k$ thừa số, và $A^{\circ 0} = J$. Theo @thm:psdm-schur-product và quy nạp, $A^{\circ k} \succeq 0$ với $A \succeq 0$. Ma trận $J = ee^*$ với $e = (1, \dots, 1)$ cũng là nửa xác định dương.

::: proposition prop:psdm-power-series (Chuỗi lũy thừa theo từng phần tử) {lean="none: Mathlib không phát biểu điều này"}
Cho $f(t) = \sum_{k = 0}^\infty c_kt^k$ với mọi $c_k \ge 0$, và cho chuỗi hội tụ với $|t| < \rho$, trong đó $0 < \rho \le \infty$. Cho $A \in M_n$ là nửa xác định dương với $\max_i a_{ii} < \rho$. Khi đó ma trận $[f(a_{ij})]$ là nửa xác định dương.
:::

::: proof
Theo phần 3 của @lem:psdm-basics, $|a_{ij}| \le (a_{ii}a_{jj})^{1/2} \le \max_i a_{ii} < \rho$. Vậy mỗi chuỗi $\sum_k c_ka_{ij}^k$ hội tụ tuyệt đối, và $f(a_{ij})$ là tổng của nó, cả với một phần tử phức $a_{ij}$. Các tổng riêng $\sum_{k = 0}^N c_kA^{\circ k}$ là nửa xác định dương theo @prop:psdm-cone, và chúng dần đến $[f(a_{ij})]$ theo từng phần tử. Nón này là đóng.
:::

Chẳng hạn, $[e^{a_{ij}}] \succeq 0$ với mọi ma trận nửa xác định dương $A$, và $[1/(1 - a_{ij})] \succeq 0$ khi mọi $a_{ii} < 1$. I. J. Schoenberg đã chứng minh một chiều đảo cho các ma trận thực. Ta phát biểu nó ở dạng của [@beltonguillotkhareputinar2019, Theorem 2.12].

::: theorem thm:psdm-positive-functions (Định lý Schoenberg về các hàm dương) {lean="none: chỉ phát biểu, không chứng minh"}
Cho $f : [-1, 1] \to \mathbb{R}$ liên tục. Các điều sau là tương đương.

1. Ma trận $[f(a_{ij})]$ là nửa xác định dương với mọi $n \ge 1$ và mọi ma trận nửa xác định dương $A \in M_n$ có các phần tử thực trong $[-1, 1]$.
2. $f(t) = \sum_{k = 0}^\infty c_kt^k$ trên $[-1, 1]$ với mọi $c_k \ge 0$ và $\sum_k c_k < \infty$.
:::

Ta không chứng minh @thm:psdm-positive-functions, và không chứng minh nào trong chương này dùng nó. Bước từ (2) đến (1) có chứng minh của @prop:psdm-power-series. Ở đây các phần tử cũng có thể bằng $1$ hoặc $-1$. Điều này không tạo ra khác biệt, vì $\sum_k c_k < \infty$ làm cho chuỗi hội tụ tuyệt đối với mọi $|t| \le 1$. Nguồn đó gọi chiều kia là định lý Schoenberg năm 1942 và điểm lại các dạng về sau của nó.

::: check chk:psdm-schur-product
1. Tính $A \circ A$ với $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, và kiểm tra rằng nó xác định dương.
2. Chỉ ra bằng @prop:psdm-power-series rằng $\begin{pmatrix} e & e^{-1} \\ e^{-1} & e \end{pmatrix}$ là nửa xác định dương. Bạn dùng ma trận $A$ nào?
3. Vì sao phần 2 của @thm:psdm-schur-product không áp dụng được cho cặp $A = J$ và $B = I$, mặc dù $J \circ I = I$ là xác định dương?
:::
