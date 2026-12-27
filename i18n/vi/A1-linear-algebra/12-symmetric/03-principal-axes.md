---
title: Dạng toàn phương và trục chính
source: content/A1-linear-algebra/12-symmetric/03-principal-axes.md
source_hash: "8a3b5cac"
translator: agent
reviewed_by: ""
---

Một biểu thức như $5x^2 + 4xy + 2y^2$ chỉ gồm các số hạng bậc 2. Nó là tích $\mathbf{x}^{\mathsf T}A\mathbf{x}$ với một ma trận đối xứng:
$$ \begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = 5x^2 + 2xy + 2yx + 2y^2 = 5x^2 + 4xy + 2y^2 . $$
Hệ số 4 của $xy$ được chia thành hai nửa, một nửa ở vị trí $(1, 2)$ và một nửa ở vị trí $(2, 1)$.

::: definition def:quadratic-form (Dạng toàn phương)
Một **dạng toàn phương** trên $\mathbb{R}^n$ là một hàm số
$$ q(\mathbf{x}) = \mathbf{x}^{\mathsf T}A\mathbf{x} = \sum_{i=1}^n \sum_{j=1}^n a_{ij}x_ix_j $$
với $A$ là một ma trận đối xứng cỡ $n \times n$, gọi là ma trận của dạng.
:::

::: lean def:quadratic-form
:::

Mọi đa thức theo $x_1, \dots, x_n$ chỉ gồm các số hạng bậc 2 đều là một dạng toàn phương theo đúng một cách. Hệ số của $x_i^2$ đặt vào $a_{ii}$, còn hệ số của $x_ix_j$ với $i \neq j$ được chia đều cho $a_{ij}$ và $a_{ji}$. Một ma trận không đối xứng cũng cho một dạng toàn phương, nhưng $\mathbf{x}^{\mathsf T}B\mathbf{x} = \mathbf{x}^{\mathsf T}\tfrac12(B + B^{\mathsf T})\mathbf{x}$, nên chỉ phần đối xứng của $B$ có tác dụng. Vì vậy định nghĩa đòi hỏi một ma trận đối xứng.

Trong vật lý, $\tfrac12\mathbf{x}^{\mathsf T}A\mathbf{x}$ thường là một năng lượng, chẳng hạn năng lượng tích trong các lò xo khi các vật nặng dịch chuyển một đoạn $\mathbf{x}$. Trong cuốn sách này, ta gọi $\mathbf{x}^{\mathsf T}A\mathbf{x}$ là [năng lượng]{.idx} của $\mathbf{x}$, kể cả ngoài vật lý. @fig:quadratic-surfaces vẽ đồ thị của ba dạng toàn phương trên mặt phẳng, và @fig:level-sets vẽ các đường cong mà trên đó chúng nhận một giá trị cố định.

::: figure fig:quadratic-surfaces {fig=a1-quadratic-surfaces width=0.95}
Các đồ thị $z = \mathbf{x}^{\mathsf T}A\mathbf{x}$ trên hình vuông $-1 \le x, y \le 1$. (a) $2x^2 + 2xy + 2y^2$, với các trị riêng 3 và 1: một cái bát. (b) $x^2 - y^2$, với các trị riêng 1 và $-1$: một yên ngựa. (c) $(x + y)^2$, với các trị riêng 2 và 0: một cái máng, nằm ngang dọc theo đường thẳng $y = -x$.
:::

::: figure fig:level-sets {fig=a1-level-sets width=0.95}
Các đường mức $\mathbf{x}^{\mathsf T}A\mathbf{x} = c$ của ba dạng trong @fig:quadratic-surfaces. (a) Các elip với $c = 1, 2, 4, 8$. (b) Các hypebol với $c = 1, 4$ (nét liền) và $c = -1, -4$ (nét đứt), quanh hai đường thẳng mà trên đó dạng bằng 0. (c) Các cặp đường thẳng song song với $c = 1, 4$, quanh đường thẳng mà trên đó dạng bằng 0.
:::

## Trục chính

Số hạng chéo $4xy$ che khuất hình dạng của đường cong $5x^2 + 4xy + 2y^2 = 6$. Định lý phổ khử số hạng này bằng một phép quay hệ tọa độ.

::: corollary cor:principal-axes (Trục chính)
Cho $A = Q\Lambda Q^{\mathsf T}$ là một phân tích phổ của ma trận đối xứng $A$, và gán cho mỗi $\mathbf{x}$ các tọa độ mới $\mathbf{y} = Q^{\mathsf T}\mathbf{x}$, tức là $y_k = \mathbf{q}_k \cdot \mathbf{x}$. Khi đó
$$ \mathbf{x}^{\mathsf T}A\mathbf{x} = \lambda_1y_1^2 + \lambda_2y_2^2 + \dots + \lambda_ny_n^2 . $$ {#eq:principal-axes}
Các đường thẳng chứa $\mathbf{q}_1, \dots, \mathbf{q}_n$ là các **trục chính** của dạng.
:::

::: proof
Vì $QQ^{\mathsf T} = I$ nên $\mathbf{x} = Q\mathbf{y}$. Khi đó $\mathbf{x}^{\mathsf T}A\mathbf{x} = \mathbf{y}^{\mathsf T}Q^{\mathsf T}Q\Lambda Q^{\mathsf T}Q\mathbf{y} = \mathbf{y}^{\mathsf T}\Lambda\mathbf{y} = \sum_k \lambda_ky_k^2$.
:::

::: lean cor:principal-axes
:::

Các số $y_1, \dots, y_n$ là tọa độ của $\mathbf{x}$ trong cơ sở trực chuẩn $\mathbf{q}_1, \dots, \mathbf{q}_n$. Phép chuyển từ $\mathbf{x}$ sang $\mathbf{y}$ giữ nguyên độ dài và góc, nên trong hệ tọa độ mới, một đường cong giữ nguyên hình dạng và kích thước.

::: example ex:sym-ellipse (Một elip)
Ma trận của $5x^2 + 4xy + 2y^2$ là $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$. Đa thức đặc trưng của nó là $\lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1)$. Với $\lambda = 6$, ma trận $A - 6I = \begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix}$ cho $\mathbf{q}_1 = (2, 1)/\sqrt5$. Với $\lambda = 1$, ta có $\mathbf{q}_2 = (-1, 2)/\sqrt5$. Với $u = (2x + y)/\sqrt5$ và $v = (-x + 2y)/\sqrt5$,
$$ 5x^2 + 4xy + 2y^2 = 6u^2 + v^2 . $$
Vậy đường cong $5x^2 + 4xy + 2y^2 = 6$ là elip $u^2 + v^2/6 = 1$: các bán trục của nó bằng 1 theo phương $\mathbf{q}_1$ và bằng $\sqrt6$ theo phương $\mathbf{q}_2$. @fig:principal-axes vẽ elip này trong cả hai hệ tọa độ. Kiểm tra một điểm: $u = 1$, $v = 0$ là điểm $\mathbf{x} = \mathbf{q}_1 = (2, 1)/\sqrt5$, và $5 \cdot \tfrac45 + 4 \cdot \tfrac25 + 2 \cdot \tfrac15 = \tfrac{30}{5} = 6$.
:::

::: figure fig:principal-axes {fig=a1-principal-axes width=0.95}
Đường cong $5x^2 + 4xy + 2y^2 = 6$. (a) Trong mặt phẳng $x, y$, đó là một elip nằm nghiêng, và các trục của nó là các đường thẳng chứa các vectơ riêng $\mathbf{q}_1$ và $\mathbf{q}_2$, tức là các trục $u$ và $v$. (b) Trong hệ tọa độ $u$, $v$, phương trình là $6u^2 + v^2 = 6$, và các trục của elip là các trục tọa độ.
:::

Trị riêng lớn cho trục ngắn. Tổng quát, đường cong $\lambda_1u^2 + \lambda_2v^2 = 1$ với $\lambda_1$, $\lambda_2$ dương có các bán trục $1/\sqrt{\lambda_1}$ và $1/\sqrt{\lambda_2}$. Hãy so sánh với @fig:symmetric-opening, ở đó elip là ảnh $S\mathbf{x}$ của đường tròn đơn vị và trị riêng lớn cho trục dài. Hai elip này liên hệ với nhau: $\mathbf{y} = S\mathbf{x}$ với $\|\mathbf{x}\| = 1$ nghĩa là $\mathbf{y}^{\mathsf T}S^{-2}\mathbf{y} = 1$, một đường mức của dạng ứng với $S^{-2}$, ma trận có các trị riêng $1/\lambda_k^2$.

## Các đường cônic

Trong mặt phẳng, dấu của hai trị riêng quyết định đường cong $\mathbf{x}^{\mathsf T}A\mathbf{x} = 1$:

- cả hai dương: một elip, là đường tròn nếu $\lambda_1 = \lambda_2$;
- một dương và một âm: một hypebol;
- một dương và một bằng không: hai đường thẳng song song;
- không có trị riêng nào dương: không có điểm nào.

Tích các trị riêng bằng $\det A$ (theo quy tắc tích, $\det A = \det Q \det\Lambda \det Q^{\mathsf T} = \det\Lambda$, vì $\det Q \det Q^{\mathsf T} = \det(QQ^{\mathsf T}) = 1$), và tổng của chúng bằng vết $a_{11} + a_{22}$, hệ số trong đa thức đặc trưng $\lambda^2 - (a_{11} + a_{22})\lambda + \det A$. Vậy với $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$, ta đọc được các dấu mà không cần tìm trị riêng: $ac - b^2 > 0$ và $a > 0$ cho một elip, còn $ac - b^2 < 0$ cho một hypebol.

::: example ex:sym-hyperbola (Một hypebol)
Đường cong $x^2 + 4xy + y^2 = 1$ có ma trận $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ với $\det = -3 < 0$. Các trị riêng của nó là 3 và $-1$, với các vectơ riêng $(1, 1)/\sqrt2$ và $(-1, 1)/\sqrt2$. Trong hệ tọa độ này, đường cong là $3u^2 - v^2 = 1$, một hypebol cắt trục $u$ tại $u = \pm 1/\sqrt3$ và không bao giờ gặp trục $v$. Các tiệm cận của nó là các đường thẳng $v = \pm\sqrt3\, u$.
:::

@fig:conic-classification cố định $b = 1$ và biểu diễn cùng lúc mọi dạng $ax^2 + 2xy + cy^2$, mỗi dạng ứng với một điểm $(a, c)$ của một mặt phẳng. Hypebol $ac = 1$ chia mặt phẳng đó thành các miền của danh sách trên.

::: figure fig:conic-classification {fig=a1-conic-classification width=0.75}
Đường cong $ax^2 + 2xy + cy^2 = 1$ ứng với mỗi điểm $(a, c)$. Phía trên nhánh phải của $ac = 1$, dạng có hai trị riêng dương, và đường cong là một elip. Giữa hai nhánh, các trị riêng trái dấu, và đường cong là một hypebol. Phía dưới nhánh trái, cả hai trị riêng đều âm, và không có điểm nào thỏa mãn phương trình. Trên các nhánh, một trị riêng bằng 0. Điểm $(2, 2)$ là cái bát của @fig:quadratic-surfaces, và $(1, 1)$ là cái máng của nó.
:::

Trong không gian, cùng lập luận đó phân loại các mặt $\mathbf{x}^{\mathsf T}A\mathbf{x} = 1$. Ba trị riêng dương cho một [ellipsoid]{.idx}, với các bán trục $1/\sqrt{\lambda_k}$ theo phương các vectơ riêng. Hai trị riêng dương và một trị riêng âm cho một hyperboloid một tầng, còn một trị riêng dương và hai trị riêng âm cho một hyperboloid hai tầng. Trong cơ học, quán tính của một vật rắn là một ma trận đối xứng cỡ $3 \times 3$, và các trục chính của nó là các trục mà vật quay quanh chúng không bị lắc.

::: check chk:sym-principal
1. Viết $3x^2 - 2xy + 3y^2$ dưới dạng $\mathbf{x}^{\mathsf T}A\mathbf{x}$, tìm các trục chính của nó, và gọi tên đường cong $3x^2 - 2xy + 3y^2 = 1$.
2. Không tính trị riêng, hãy gọi tên các đường cong $x^2 + 6xy + 2y^2 = 1$ và $2x^2 + 2xy + 2y^2 = 1$.
3. Viết dạng toàn phương $x_1^2 + 2x_2^2 - x_3^2 + 4x_1x_3 - 2x_2x_3$ dưới dạng $\mathbf{x}^{\mathsf T}A\mathbf{x}$.
:::
