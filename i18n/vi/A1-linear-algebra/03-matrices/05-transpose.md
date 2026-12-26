---
title: Ma trận chuyển vị và ma trận đối xứng
source: content/A1-linear-algebra/03-matrices/05-transpose.md
source_hash: "33b73c6d"
translator: agent
reviewed_by: ""
---

Hàng và cột của một ma trận đóng hai vai trò khác nhau trong một tích. Phép chuyển vị đổi chỗ chúng cho nhau.

::: definition def:transpose (Ma trận chuyển vị)
Ma trận **chuyển vị** của ma trận $A$ cỡ $m \times n$ là ma trận $A^{\mathsf T}$ cỡ $n \times m$ có các phần tử
$$ (A^{\mathsf T})_{ij} = a_{ji} . $$
Hàng $i$ của $A^{\mathsf T}$ là cột $i$ của $A$.
:::

::: lean def:transpose
:::

Chẳng hạn,
$$ \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}^{\mathsf T} = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}. $$
Chuyển vị của một vectơ cột $\mathbf{x}$ thuộc $\mathbb{R}^n$ là một ma trận cỡ $1 \times n$, tức là một hàng. Với ký hiệu này, [[dot-product|tích vô hướng]] là một tích ma trận: $\mathbf{x}^{\mathsf T}\mathbf{y} = x_1y_1 + \dots + x_ny_n = \mathbf{x} \cdot \mathbf{y}$, ở đây ta coi ma trận cỡ $1 \times 1$ là một số.

::: proposition prop:transpose-rules (Các quy tắc của phép chuyển vị)
Khi các cỡ làm cho mỗi vế được xác định, $(A^{\mathsf T})^{\mathsf T} = A$, $(A + B)^{\mathsf T} = A^{\mathsf T} + B^{\mathsf T}$, $(cA)^{\mathsf T} = cA^{\mathsf T}$, và $I^{\mathsf T} = I$.
:::

::: lean prop:transpose-rules
:::

Mỗi quy tắc đúng theo từng phần tử. Quy tắc cho tích đảo ngược thứ tự, giống như quy tắc cho nghịch đảo.

::: proposition prop:transpose-product (Chuyển vị của một tích)
Nếu $A$ cỡ $m \times n$ và $B$ cỡ $n \times p$ thì $(AB)^{\mathsf T} = B^{\mathsf T} A^{\mathsf T}$. Nếu $A$ khả nghịch thì $A^{\mathsf T}$ cũng khả nghịch, và $(A^{\mathsf T})^{-1} = (A^{-1})^{\mathsf T}$.
:::

::: proof
Phần tử $(i, j)$ của $(AB)^{\mathsf T}$ là phần tử $(j, i)$ của $AB$, tức là $\sum_k a_{jk}b_{ki}$. Phần tử $(i, j)$ của $B^{\mathsf T}A^{\mathsf T}$ là $\sum_k (B^{\mathsf T})_{ik}(A^{\mathsf T})_{kj} = \sum_k b_{ki}a_{jk}$, cũng là tổng đó. Với khẳng định thứ hai, chuyển vị hai vế của $AA^{-1} = I$ để được $(A^{-1})^{\mathsf T}A^{\mathsf T} = I^{\mathsf T} = I$, rồi dùng @thm:one-sided-inverse.
:::

::: lean prop:transpose-product
:::

Quy tắc thứ nhất chuyển một ma trận sang phía bên kia của tích vô hướng. Với $\mathbf{x}$ thuộc $\mathbb{R}^n$ và $\mathbf{y}$ thuộc $\mathbb{R}^m$,
$$ (A\mathbf{x}) \cdot \mathbf{y} = (A\mathbf{x})^{\mathsf T}\mathbf{y} = \mathbf{x}^{\mathsf T}A^{\mathsf T}\mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y}) . $$ {#eq:transpose-dot}
Đồng nhất thức này là lý do khiến phép chuyển vị quan trọng. Nó trở lại ở Chương 10 với phép chiếu và ở Chương 11 với bình phương tối thiểu.

## Ma trận đối xứng và ma trận phản đối xứng

::: definition def:symmetric-matrix (Ma trận đối xứng)
Ma trận vuông $A$ là **đối xứng** khi $A^{\mathsf T} = A$, tức là $a_{ij} = a_{ji}$ với mọi $i$ và $j$. Nó là [phản đối xứng]{.idx} khi $A^{\mathsf T} = -A$.
:::

::: lean def:symmetric-matrix
:::

Một ma trận đối xứng là ảnh qua gương của chính nó, với gương là đường chéo:
$$ \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix} \text{ là đối xứng}, \qquad \begin{bmatrix} 0 & 3 \\ -3 & 0 \end{bmatrix} \text{ là phản đối xứng}. $$
Đường chéo của một ma trận phản đối xứng bằng không, vì $a_{ii} = -a_{ii}$. Mỗi ma trận vuông là tổng của một ma trận đối xứng và một ma trận phản đối xứng:
$$ A = \tfrac12 (A + A^{\mathsf T}) + \tfrac12 (A - A^{\mathsf T}) , $$
và @exr:symmetric-split yêu cầu bạn chứng minh rằng hai phần này là duy nhất.

Ma trận đối xứng xuất hiện từ nhiều nguồn. Chẳng hạn bảng khoảng cách giữa các thành phố, ma trận kề của một mạng lưới đường sá trong @sec:walks, và các đạo hàm cấp hai của một hàm số nhiều biến. Chương 12 chỉ ra rằng một ma trận đối xứng có một bộ đầy đủ các phương vuông góc với nhau mà nó chỉ kéo giãn.

## Ma trận A chuyển vị nhân A

Với mọi ma trận $A$ cỡ $m \times n$, ma trận $A^{\mathsf T}A$ cỡ $n \times n$ là đối xứng, vì $(A^{\mathsf T}A)^{\mathsf T} = A^{\mathsf T}(A^{\mathsf T})^{\mathsf T} = A^{\mathsf T}A$ theo @prop:transpose-product. Phần tử $(i, j)$ của nó là $\mathbf{a}_i \cdot \mathbf{a}_j$, tích vô hướng của cột $i$ và cột $j$ của $A$. Đường chéo của nó chứa các bình phương độ dài $\|\mathbf{a}_i\|^2$. Theo @eq:transpose-dot,
$$ \mathbf{x} \cdot (A^{\mathsf T}A\mathbf{x}) = (A\mathbf{x}) \cdot (A\mathbf{x}) = \|A\mathbf{x}\|^2 \ge 0 . $$
Số này bằng không chỉ khi $A\mathbf{x} = \mathbf{0}$. Vậy $A^{\mathsf T}A$ và $A$ có cùng tập nghiệm của hệ thuần nhất: $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$ cho $\|A\mathbf{x}\|^2 = 0$, nên $A\mathbf{x} = \mathbf{0}$.

::: example ex:gram (Ma trận các tích vô hướng)
Cho $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}$, với các cột $\mathbf{a}_1 = (1, 1, 0)$ và $\mathbf{a}_2 = (0, 1, 1)$. Khi đó
$$ A^{\mathsf T}A = \begin{bmatrix} \mathbf{a}_1 \cdot \mathbf{a}_1 & \mathbf{a}_1 \cdot \mathbf{a}_2 \\ \mathbf{a}_2 \cdot \mathbf{a}_1 & \mathbf{a}_2 \cdot \mathbf{a}_2 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad AA^{\mathsf T} = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 1 \end{bmatrix}. $$
Cả hai đều đối xứng, và chúng có cỡ khác nhau. Góc giữa hai cột có $\cos\theta = 1/(\sqrt2\sqrt2) = \tfrac12$, nên $\theta = 60^\circ$.
:::

::: pitfall pit:transpose-order
$(AB)^{\mathsf T}$ là $B^{\mathsf T}A^{\mathsf T}$, không phải $A^{\mathsf T}B^{\mathsf T}$. Với ma trận $A$ cỡ $2 \times 3$ và ma trận $B$ cỡ $3 \times 4$, tích $A^{\mathsf T}B^{\mathsf T}$ thậm chí không xác định.
:::

::: pitfall pit:symmetric-product
Nói chung, tích của hai ma trận đối xứng không đối xứng. $(AB)^{\mathsf T} = B^{\mathsf T}A^{\mathsf T} = BA$, và ma trận này bằng $AB$ chỉ khi $A$ và $B$ giao hoán.
:::

::: check chk:transpose
1. Viết ma trận chuyển vị của $\begin{bmatrix} 1 & 0 & 2 \\ 3 & -1 & 4 \end{bmatrix}$.
2. Chứng minh rằng $A + A^{\mathsf T}$ đối xứng với mọi ma trận vuông $A$.
3. Với $\mathbf{u} = (1, 2)$, tính ma trận $\mathbf{u}\mathbf{u}^{\mathsf T}$ cỡ $2 \times 2$ và số $\mathbf{u}^{\mathsf T}\mathbf{u}$.
:::
