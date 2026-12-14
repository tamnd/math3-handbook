---
title: Bài tập
source: content/A1-linear-algebra/12-symmetric/exercises.md
source_hash: "23efa894"
translator: agent
reviewed_by: ""
---

::: exercise exr:sym-diagonalize-two {level=1}
Tìm một phân tích phổ $A = Q\Lambda Q^{\mathsf T}$ của mỗi ma trận sau, và kiểm tra lại bằng cách nhân ra.

1. $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$
2. $\begin{bmatrix} 4 & -2 \\ -2 & 1 \end{bmatrix}$
:::

::: exercise exr:sym-diagonalize-three {level=1}
Tìm các trị riêng và một cơ sở trực chuẩn gồm các vectơ riêng của $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 1 \end{bmatrix}$. Viết $A$ thành một tổng phổ @eq:spectral-sum.
:::

::: exercise exr:sym-classify-forms {level=1}
Xác định xem mỗi dạng toàn phương sau là xác định dương, nửa xác định dương, xác định âm hay không xác định dấu.

1. $2x^2 + 2xy + y^2$
2. $x^2 - 6xy + y^2$
3. $4x^2 + 4xy + y^2$
4. $-x^2 + 2xy - 3y^2$
:::

::: exercise exr:sym-real-condition {level=1}
Cho $A = \begin{bmatrix} 1 & a \\ b & 1 \end{bmatrix}$ với $a$ và $b$ thực.

1. Với những $a$, $b$ nào thì các trị riêng của $A$ là số thực?
2. Với những $a$, $b$ nào thì $A$ có hai vectơ riêng trực giao?
:::

::: exercise exr:sym-five-tests {level=2}
Cho $A = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 2 \\ 1 & 2 & 3 \end{bmatrix}$. Chứng minh rằng $A$ xác định dương bằng các tiêu chuẩn 4 và 5 của @thm:positive-definite-tests. Sau đó tìm một ma trận $R$ với $A = R^{\mathsf T}R$, viết năng lượng $\mathbf{x}^{\mathsf T}A\mathbf{x}$ thành tổng của ba bình phương, và tìm tích và tổng các trị riêng mà không tính chúng.
:::

::: exercise exr:sym-conic {level=2}
Tìm các trục chính và gọi tên mỗi đường cong. Cho biết các bán trục của elip và các tiệm cận của hypebol.

1. $3x^2 + 2xy + 3y^2 = 8$
2. $2x^2 - 4xy - y^2 = 6$
:::

::: exercise exr:sym-cholesky-hand {level=2}
1. Tìm phân tích Cholesky của $A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 8 & 10 \\ 3 & 10 & 22 \end{bmatrix}$ bằng @alg:cholesky.
2. Dùng nó để giải $A\mathbf{x} = (4, 12, 25)$.
3. Chạy thuật toán với $\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 2 \\ 1 & 2 & 3 \end{bmatrix}$ và giải thích nó dừng ở đâu. Tìm một vectơ có năng lượng âm đối với ma trận này.
:::

::: exercise exr:sym-spectral-powers {level=2}
Cho $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$, ma trận của @ex:sym-ellipse.

1. Viết $A = 6P_1 + P_2$ với các phép chiếu $P_k = \mathbf{q}_k\mathbf{q}_k^{\mathsf T}$, dưới dạng các ma trận cỡ $2 \times 2$.
2. Đưa ra một công thức cho $A^m$, và tìm $A^{-1}$ từ tổng phổ.
3. Tìm ma trận đối xứng $B$ có các trị riêng dương và $B^2 = A$.
:::

::: exercise exr:sym-skew {level=2}
Cho $A$ là một ma trận phản đối xứng thực, $A^{\mathsf T} = -A$.

1. Chứng minh rằng $\mathbf{x}^{\mathsf T}A\mathbf{x} = 0$ với mọi vectơ thực $\mathbf{x}$.
2. Sửa chứng minh của @thm:symmetric-real-eigenvalues để chứng minh rằng mọi trị riêng của $A$ đều có dạng $bi$ với $b$ thực.
3. Kiểm tra phần 2 với $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.
:::

::: exercise exr:sym-rayleigh-bounds {level=2}
Cho $K$ là ma trận của @ex:sym-second-difference. Tính thương Rayleigh tại $\mathbf{x} = (1, -1, 1)$ và tại $\mathbf{x} = (1, 1.4, 1)$. Hai số này cho biết gì về các trị riêng của $K$? Hãy so sánh với các trị riêng đúng, và giải thích vì sao ước lượng thứ hai gần đến vậy.
:::

::: exercise exr:sym-hessian {level=2}
Khi các đạo hàm cấp một của $f$ bằng không tại gốc tọa độ thì gần gốc tọa độ, $f(\mathbf{x}) \approx f(\mathbf{0}) + \tfrac12 \mathbf{x}^{\mathsf T}H\mathbf{x}$, trong đó $H$ là ma trận đối xứng của các đạo hàm cấp hai tại gốc tọa độ. Các đạo hàm cấp một của mỗi hàm số dưới đây bằng không tại $(0, 0)$. Dùng $H$ để xác định $(0, 0)$ là cực tiểu địa phương, cực đại địa phương hay điểm yên ngựa.

1. $f(x, y) = x^2 + 3xy + y^2$
2. $g(x, y) = x^2 + xy + y^2 + x^4$
3. $h(x, y) = -x^2 + xy - y^2$
:::

::: exercise exr:sym-jacobi-rotation {level=2}
Cho $A = \begin{bmatrix} 4 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$.

1. Tìm $\tau$, $t$, $c$ và $s$ của @eq:jacobi-angle cho phép quay làm phần tử $(1, 2)$ bằng không.
2. Tính $J^{\mathsf T}AJ$ với ba chữ số thập phân, và kiểm tra rằng $\operatorname{off}(A)^2$ giảm từ 4 xuống 2.
3. Phần tử $(1, 3)$ bằng không trước phép quay. Sau phép quay nó bằng bao nhiêu, và vì sao nó thay đổi?
:::

::: exercise exr:sym-cholesky-tridiagonal {level=2 compute=true}
Cho $K_n$ là ma trận sai phân cấp hai cỡ $n \times n$, với 2 trên đường chéo và $-1$ ở hai bên đường chéo.

1. Chứng minh rằng thừa số Cholesky của nó chỉ có hai đường chéo khác không, với $l_{kk} = \sqrt{(k + 1)/k}$ và $l_{k+1,k} = -\sqrt{k/(k + 1)}$. Dùng @eq:pivot-minors và $\det K_k = k + 1$.
2. Viết một phép kiểm thử Go cho gói `chol`, phân tích $K_{100}$ và kiểm tra các phần tử này cùng các số 0.
:::

::: exercise exr:sym-ata {level=3 lean=true}
Cho $A$ là một ma trận thực cỡ $m \times n$.

1. Chứng minh rằng $A^{\mathsf T}A$ nửa xác định dương.
2. Chứng minh rằng $A^{\mathsf T}A$ xác định dương khi và chỉ khi các cột của $A$ độc lập tuyến tính.
3. Khi nào thì $AA^{\mathsf T}$ xác định dương? Khi $m \neq n$, có thể nào cả $A^{\mathsf T}A$ và $AA^{\mathsf T}$ đều xác định dương không?
:::

::: exercise exr:sym-sum-pd {level=3 lean=true}
Cho $A$ và $B$ là các ma trận xác định dương cỡ $n \times n$.

1. Chứng minh rằng $A + B$ xác định dương.
2. Chứng minh rằng $A^{-1}$ xác định dương.
3. Cho $C$ là ma trận cỡ $n \times k$. Chứng minh rằng $C^{\mathsf T}AC$ xác định dương khi và chỉ khi các cột của $C$ độc lập tuyến tính.
4. Ma trận $AB$ có xác định dương không? Hãy thử với $A = \begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}$ và $B = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.
:::

::: exercise exr:sym-square-root {level=3}
Cho $A$ nửa xác định dương. Chứng minh rằng có đúng một ma trận nửa xác định dương $B$ với $B^2 = A$.
:::

::: exercise exr:sym-courant-fischer {level=4 source=hornjohnson2013}
Cho $A$ đối xứng với các trị riêng $\lambda_1 \ge \dots \ge \lambda_n$ và các vectơ riêng trực chuẩn $\mathbf{q}_1, \dots, \mathbf{q}_n$. Chứng minh nguyên lý minimax của Courant và Fischer:
$$ \lambda_k = \max_{\dim V = k} \; \min_{\mathbf{x} \in V, \, \mathbf{x} \neq \mathbf{0}} R(\mathbf{x}) , $$
trong đó $V$ chạy trên các không gian con $k$ chiều của $\mathbb{R}^n$. Với $k = 1$, đây là @thm:rayleigh. Dùng nguyên lý này để chứng minh rằng khi $E$ đối xứng, các trị riêng của $A + E$ sai khác các trị riêng của $A$ không quá $|\lambda|$ lớn nhất của $E$.
:::

::: exercise exr:sym-sylvester-semidefinite {level=4 source=hornjohnson2013}
Một [định thức con chính]{.idx} của $A$ là định thức của ma trận con gồm các hàng và các cột $i_1 < \dots < i_k$, với cách chọn chỉ số bất kỳ.

1. Chứng minh rằng mọi định thức con chính của một ma trận nửa xác định dương đều không âm.
2. Tìm một ma trận đối xứng cỡ $3 \times 3$ không nửa xác định dương nhưng có mọi định thức con chính góc đều không âm.
3. Chứng minh mệnh đề đảo của phần 1. Dùng đẳng thức $\det(tI + A) = t^n + E_1t^{n-1} + \dots + E_n$, trong đó $E_k$ là tổng các định thức con chính cấp $k$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao một ma trận đối xứng có thể chuyển từ bên này sang bên kia của tích vô hướng, và vì sao chỉ một quy tắc này cho cả hai phần của @thm:symmetric-real-eigenvalues. Sau đó thử tìm một ma trận không đối xứng nhưng vẫn có các vectơ riêng trực giao.
- Cùng một người bạn, vẽ các đường cong $ax^2 + 2xy + cy^2 = 1$ ứng với một vài điểm $(a, c)$ của @fig:conic-classification: một người chọn điểm, người kia đoán đường cong trước khi tính.
- Thảo luận xem bạn sẽ dùng tiêu chuẩn nào trong năm tiêu chuẩn của @thm:positive-definite-tests cho một ma trận cỡ $2 \times 2$, cho một ma trận cỡ $10 \times 10$ khi tính bằng tay, và cho một ma trận cấp 1000 trên máy tính.
- Một dự án nhỏ: đo thời gian chạy của hàm Go `Cholesky` và của phép khử ở Chương 3 trên cùng các ma trận xác định dương cấp 200, 400 và 800. So sánh tỉ số thời gian với tỉ số số phép toán.
