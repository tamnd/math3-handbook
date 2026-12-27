---
title: Ma trận trực giao
source: content/A1-linear-algebra/10-orthogonality/06-orthogonal-matrices.md
source_hash: "99a4a352"
translator: agent
reviewed_by: ""
---

Hãy xoay một tờ giấy trên mặt bàn, hoặc lật nó lại. Mỗi điểm giữ nguyên khoảng cách tới mọi điểm khác, và mỗi góc của một hình vẽ trên giấy vẫn như cũ. Trong $\mathbb{R}^n$, các ánh xạ tuyến tính giữ nguyên mọi độ dài được cho bởi các ma trận vuông có các cột trực chuẩn. Chúng là các phép quay, các phép đối xứng và tích của chúng, và đó là những ma trận mà bạn có thể áp dụng cho dữ liệu mà không làm thay đổi khoảng cách nào. Nghịch đảo của chúng là ma trận chuyển vị, nên hoàn tác chúng không tốn gì.

## Định nghĩa

::: definition def:orthogonal-matrix (Ma trận trực giao)
Một **ma trận trực giao** là một ma trận vuông $Q$ cỡ $n \times n$ với $Q^{\mathsf T}Q = I$.
:::

::: lean def:orthogonal-matrix
:::

Theo @eq:orth-qtq, điều kiện này nói rằng các cột của $Q$ trực chuẩn, nên chúng lập thành một cơ sở trực chuẩn của $\mathbb{R}^n$. Tên gọi là “trực giao”, dù các cột còn hơn thế: chúng trực chuẩn. Tên gọi này đã có từ lâu và ta giữ nguyên.

::: example ex:orth-matrices (Các ma trận trực giao)
1. Phép quay một góc $\theta$, $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$. Các cột của nó là vectơ đơn vị, và tích vô hướng của chúng là $-\cos\theta\sin\theta + \sin\theta\cos\theta = 0$.
2. Mọi [[permutation-matrix|ma trận hoán vị]]. Các cột của nó là các vectơ $\mathbf{e}_1, \dots, \mathbf{e}_n$ theo một thứ tự khác.
3. Ma trận $\tfrac13\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}$. Mỗi cột có độ dài $\sqrt{1 + 4 + 4}/3 = 1$, và tích vô hướng của các cột là $(2 + 2 - 4)/9$, $(2 - 4 + 2)/9$ và $(4 - 2 - 2)/9$, đều bằng 0.
4. Ma trận $\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ không trực giao. Các cột của nó trực giao, nhưng độ dài của chúng là $\sqrt2$. Chia cho $\sqrt2$, ta được một ma trận trực giao.
5. Phép trượt $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ không trực giao, vì $(1, 0) \cdot (1, 1) = 1$.
:::

## Độ dài và góc được giữ nguyên

::: proposition prop:orthogonal-matrix (Ma trận trực giao giữ nguyên độ dài)
Với một ma trận vuông $Q$ cỡ $n \times n$, các điều sau là tương đương:

1. $Q^{\mathsf T}Q = I$;
2. $QQ^{\mathsf T} = I$, tức là $Q$ khả nghịch và $Q^{-1} = Q^{\mathsf T}$;
3. $\lVert Q\mathbf{x} \rVert = \lVert \mathbf{x} \rVert$ với mọi $\mathbf{x}$ thuộc $\mathbb{R}^n$;
4. $(Q\mathbf{x}) \cdot (Q\mathbf{y}) = \mathbf{x} \cdot \mathbf{y}$ với mọi $\mathbf{x}$, $\mathbf{y}$ thuộc $\mathbb{R}^n$.
:::

::: proof
Điều 1 và 2 tương đương theo @thm:one-sided-inverse: với ma trận vuông, $Q^{\mathsf T}Q = I$ cho thấy $Q^{\mathsf T}$ là nghịch đảo của $Q$, và khi đó cũng có $QQ^{\mathsf T} = I$; chiều ngược lại cũng vậy, với $Q^{\mathsf T}$ thay cho $Q$.

Điều 1 suy ra điều 4 theo @eq:transpose-dot: $(Q\mathbf{x}) \cdot (Q\mathbf{y}) = \mathbf{x}^{\mathsf T}Q^{\mathsf T}Q\mathbf{y} = \mathbf{x}^{\mathsf T}\mathbf{y}$. Điều 4 với $\mathbf{y} = \mathbf{x}$ cho điều 3.

Điều 3 suy ra điều 4 nhờ một mẹo gọi là [phân cực]{.idx}. Theo @prop:orth-pythagoras, $\mathbf{x} \cdot \mathbf{y} = \tfrac12(\lVert \mathbf{x} + \mathbf{y} \rVert^2 - \lVert \mathbf{x} \rVert^2 - \lVert \mathbf{y} \rVert^2)$, nên biết các độ dài thì biết tích vô hướng. Với điều 3 và $Q\mathbf{x} + Q\mathbf{y} = Q(\mathbf{x} + \mathbf{y})$,
$$ (Q\mathbf{x}) \cdot (Q\mathbf{y}) = \tfrac12\left(\lVert Q(\mathbf{x} + \mathbf{y}) \rVert^2 - \lVert Q\mathbf{x} \rVert^2 - \lVert Q\mathbf{y} \rVert^2\right) = \tfrac12\left(\lVert \mathbf{x} + \mathbf{y} \rVert^2 - \lVert \mathbf{x} \rVert^2 - \lVert \mathbf{y} \rVert^2\right) = \mathbf{x} \cdot \mathbf{y} . $$
Điều 4 suy ra điều 1: phần tử $(i, j)$ của $Q^{\mathsf T}Q$ là $(Q\mathbf{e}_i) \cdot (Q\mathbf{e}_j) = \mathbf{e}_i \cdot \mathbf{e}_j$, bằng 1 khi $i = j$ và bằng 0 trong các trường hợp còn lại.
:::

::: lean prop:orthogonal-matrix
:::

Theo điều 4, một ma trận trực giao cũng giữ nguyên góc, vì côsin của một góc là thương của một tích vô hướng cho các độ dài. Theo điều 2, các hàng của một ma trận trực giao cũng trực chuẩn. Điều này không dễ thấy từ các phần tử: với ví dụ $3 \times 3$ ở trên, các hàng lại chính là các cột, nhưng với phép quay một góc $30^\circ$ thì hàng và cột khác nhau, và cả hai đều trực chuẩn.

::: proposition prop:orth-matrix-group (Tích, nghịch đảo và định thức)
Cho $Q$, $Q_1$ và $Q_2$ là các ma trận trực giao cỡ $n \times n$. Khi đó $Q_1Q_2$ và $Q^{-1} = Q^{\mathsf T}$ là các ma trận trực giao, và $\det Q = 1$ hoặc $\det Q = -1$.
:::

::: proof
Theo @prop:transpose-product, $(Q_1Q_2)^{\mathsf T}(Q_1Q_2) = Q_2^{\mathsf T}Q_1^{\mathsf T}Q_1Q_2 = Q_2^{\mathsf T}Q_2 = I$. Với nghịch đảo, $(Q^{\mathsf T})^{\mathsf T}Q^{\mathsf T} = QQ^{\mathsf T} = I$ theo điều 2 của @prop:orthogonal-matrix. Với định thức, @thm:det-product và @prop:det-transpose cho $1 = \det I = \det(Q^{\mathsf T}Q) = \det Q^{\mathsf T} \det Q = (\det Q)^2$.
:::

::: lean prop:orth-matrix-group
:::

Chương 7 hiểu $|\det A|$ là hệ số mà $A$ nhân vào thể tích. Một ma trận trực giao giữ nguyên độ dài và góc, nên nó biến hình lập phương đơn vị thành một hình lập phương đơn vị, và hệ số này bằng 1. Dấu cho biết $Q$ giữ nguyên định hướng ($\det Q = 1$) hay lật ngược nó ($\det Q = -1$).

## Mặt phẳng

Trong mặt phẳng có hai loại, và @fig:orthogonal-maps vẽ mỗi loại một ví dụ.

::: proposition prop:orth-two-by-two (Các ma trận trực giao cỡ 2)
Mỗi ma trận trực giao cỡ $2 \times 2$ có một trong hai dạng
$$ \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \ (\det = 1), \qquad \begin{bmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{bmatrix} \ (\det = -1) $$
với một góc $\theta$ nào đó. Dạng thứ nhất là phép quay một góc $\theta$. Dạng thứ hai là phép đối xứng qua đường thẳng đi qua gốc tọa độ hợp với trục hoành góc $\theta/2$.
:::

::: proof
Cột thứ nhất là một vectơ đơn vị, nên nó bằng $(\cos\theta, \sin\theta)$ với một $\theta$ nào đó. Cột thứ hai là một vectơ đơn vị trực giao với cột thứ nhất. Theo @thm:complement, các vectơ trực giao với $(\cos\theta, \sin\theta)$ lập thành một đường thẳng, đường thẳng đi qua $(-\sin\theta, \cos\theta)$, và hai vectơ đơn vị trên đó là $\pm(-\sin\theta, \cos\theta)$. Chúng cho hai ma trận, với các định thức $\cos^2\theta + \sin^2\theta = 1$ và $-\cos^2\theta - \sin^2\theta = -1$.

Với ma trận thứ hai $F$, đặt $\mathbf{u} = (\cos\frac\theta2, \sin\frac\theta2)$ và $\mathbf{u}' = (-\sin\frac\theta2, \cos\frac\theta2)$. Các công thức côsin và sin của $\theta - \frac\theta2$ cho $F\mathbf{u} = \mathbf{u}$ và $F\mathbf{u}' = -\mathbf{u}'$. Vậy $F$ giữ nguyên đường thẳng của $\mathbf{u}$ và lật ngược đường thẳng trực giao với nó, và đó chính là phép đối xứng qua đường thẳng của $\mathbf{u}$.
:::

::: lean prop:orth-two-by-two
:::

::: figure fig:orthogonal-maps {fig=a1-orthogonal-maps width=0.95}
Hai loại ma trận trực giao cỡ 2. (a) Phép quay một góc $60^\circ$ có định thức 1, và lá cờ sau khi quay vẫn hướng theo cùng chiều. (b) Phép đối xứng qua đường nét đứt nghiêng $30^\circ$, ứng với $\theta = 60^\circ$ trong @prop:orth-two-by-two, có định thức $-1$, và lá cờ hướng theo chiều ngược lại.
:::

Trong $\mathbb{R}^3$, một ma trận trực giao có định thức 1 là một phép quay quanh một trục. Trục là một đường thẳng gồm các vectơ với $Q\mathbf{v} = \mathbf{v}$, tức là các vectơ riêng ứng với trị riêng 1 theo ngôn ngữ của Chương 8. Mỗi ma trận trực giao cỡ $n$ là tích của không quá $n$ phép đối xứng; @exr:orth-cartan-dieudonne yêu cầu bạn chứng minh điều này bằng các phép phản xạ của mục sau.

::: example ex:orth-symmetric-reflection (Một ma trận trực giao đối xứng)
Cho $Q = \tfrac13\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}$, ma trận của @ex:orth-matrices. Nó đối xứng, nên $Q^{\mathsf T}Q = Q^2 = I$: thực hiện nó hai lần cho ánh xạ đồng nhất, giống như một phép đối xứng. Thật vậy, với $\mathbf{u} = (1, -1, -1)/\sqrt3$,
$$ \mathbf{u}\mathbf{u}^{\mathsf T} = \frac13\begin{bmatrix} 1 & -1 & -1 \\ -1 & 1 & 1 \\ -1 & 1 & 1 \end{bmatrix}, \qquad I - 2\mathbf{u}\mathbf{u}^{\mathsf T} = \frac13\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix} = Q . $$
Theo @eq:orth-line-matrix, ma trận $\mathbf{u}\mathbf{u}^{\mathsf T}$ là phép chiếu lên đường thẳng của $\mathbf{u}$. Vậy $Q\mathbf{x} = \mathbf{x} - 2(\mathbf{u} \cdot \mathbf{x})\mathbf{u}$ trừ đi hai lần thành phần của $\mathbf{x}$ theo $\mathbf{u}$: đó là phép đối xứng qua mặt phẳng $\mathbf{u}^{\perp}$, mặt phẳng $x - y - z = 0$. Với $\mathbf{x} = (1, 1, 1)$, $Q\mathbf{x} = \tfrac13(5, 1, 1)$. Kiểm tra độ dài: $\lVert \mathbf{x} \rVert^2 = 3$ và $\lVert Q\mathbf{x} \rVert^2 = (25 + 1 + 1)/9 = 3$. Kiểm tra định thức: khai triển theo phần bù đại số dọc hàng thứ nhất, $27\det Q = 1(1 - 4) - 2(2 + 4) + 2(-4 - 2) = -27$, nên $\det Q = -1$, như với mọi phép đối xứng.
:::

::: pitfall pit:orth-columns-orthonormal
“Các cột trực giao” là chưa đủ. Ma trận $\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ có các cột trực giao nhưng $Q^{\mathsf T}Q = 2I$, và nó nhân đôi diện tích và nhân độ dài với $\sqrt2$. Hãy chia mỗi cột cho độ dài của nó trước.
:::

::: pitfall pit:orth-det-not-enough
Định thức bằng $\pm1$ không làm cho một ma trận trực giao. Phép trượt $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ có định thức 1 và giữ nguyên diện tích, nhưng nó kéo $(0, 1)$ thành $(1, 1)$, có độ dài $\sqrt2$.
:::

::: pitfall pit:orth-tall-q
Nếu $Q$ có cỡ $m \times n$ với các cột trực chuẩn và $m > n$ thì $Q^{\mathsf T}Q = I_n$ nhưng $QQ^{\mathsf T} \neq I_m$. Tích $QQ^{\mathsf T}$ là ma trận chiếu lên $C(Q)$, và nó có hạng $n < m$. Một ma trận $Q$ như vậy vẫn giữ nguyên độ dài, $\lVert Q\mathbf{x} \rVert = \lVert \mathbf{x} \rVert$, nhưng nó không phải là một ma trận trực giao, vì nó không vuông.
:::

::: check chk:orthogonal-matrices
1. Với các số $a$ và $b$ nào thì $\begin{bmatrix} a & b \\ \tfrac35 & \tfrac45 \end{bmatrix}$ là ma trận trực giao?
2. Cho $Q$ là ma trận trực giao. Tính $\det Q^{\mathsf T}$, $\det Q^{-1}$ và $\det Q^3$.
3. Ma trận trực giao $Q$ biến $\mathbf{x}$ thành $(3, 4, 12)$. Tính $\lVert \mathbf{x} \rVert$.
:::
