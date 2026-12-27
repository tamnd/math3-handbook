---
title: Cơ sở trực chuẩn
source: content/A1-linear-algebra/10-orthogonality/02-orthonormal-bases.md
source_hash: "46aa13d5"
translator: agent
reviewed_by: ""
---

Hãy viết $\mathbf{v} = (1, 2, 3)$ trong cơ sở $\mathbf{u}_1 = (1, 1, 1)$, $\mathbf{u}_2 = (1, -1, 0)$, $\mathbf{u}_3 = (1, 1, -2)$ của $\mathbb{R}^3$. Ở Chương 5, việc này có nghĩa là giải một hệ $3 \times 3$ để tìm các tọa độ. Nhưng ba vectơ này đôi một trực giao: $\mathbf{u}_1 \cdot \mathbf{u}_2 = 0$, $\mathbf{u}_1 \cdot \mathbf{u}_3 = 0$ và $\mathbf{u}_2 \cdot \mathbf{u}_3 = 0$. Lấy tích vô hướng của $\mathbf{v} = c_1\mathbf{u}_1 + c_2\mathbf{u}_2 + c_3\mathbf{u}_3$ với $\mathbf{u}_1$. Hai trong ba số hạng ở vế phải bằng 0, và phần còn lại là $\mathbf{v} \cdot \mathbf{u}_1 = c_1 \, \mathbf{u}_1 \cdot \mathbf{u}_1$, nên $c_1 = 6/3 = 2$. Tương tự, $c_2 = -1/2$ và $c_3 = -3/6 = -1/2$. Kiểm tra: $2(1, 1, 1) - \tfrac12(1, -1, 0) - \tfrac12(1, 1, -2) = (1, 2, 3)$. Mỗi tọa độ đến từ một tích vô hướng, không phải giải hệ nào.

## Danh sách trực giao và danh sách trực chuẩn

::: definition def:orthogonal-set (Tập trực giao)
Một danh sách $\mathbf{u}_1, \dots, \mathbf{u}_k$ các vectơ của một không gian tích trong là một **tập trực giao** khi $\langle \mathbf{u}_i, \mathbf{u}_j \rangle = 0$ với mọi $i \neq j$.
:::

::: lean def:orthogonal-set
:::

::: definition def:orthonormal (Danh sách trực chuẩn và cơ sở trực chuẩn)
Một danh sách $\mathbf{q}_1, \dots, \mathbf{q}_k$ là **trực chuẩn** khi nó là một tập trực giao gồm các vectơ đơn vị:
$$ \langle \mathbf{q}_i, \mathbf{q}_j \rangle = \begin{cases} 1 & \text{nếu } i = j, \\ 0 & \text{nếu } i \neq j. \end{cases} $$ {#eq:orth-orthonormal}
Một **cơ sở trực chuẩn** của không gian tích trong $V$ là một danh sách trực chuẩn đồng thời là một [[basis]] của $V$.
:::

::: lean def:orthonormal
:::

Ta dùng chữ $\mathbf{q}$ cho các vectơ của một danh sách trực chuẩn. Một tập trực giao có thể chứa vectơ không, nhưng một danh sách trực chuẩn thì không, vì mỗi vectơ của nó có độ dài 1. Nếu $\mathbf{u}_1, \dots, \mathbf{u}_k$ là một tập trực giao gồm các vectơ khác không thì $\mathbf{u}_1 / \lVert \mathbf{u}_1 \rVert, \dots, \mathbf{u}_k / \lVert \mathbf{u}_k \rVert$ là trực chuẩn: chia cho một số dương giữ các tích trong bằng 0 và làm cho các độ dài bằng 1.

::: example ex:orth-orthonormal-lists (Các danh sách trực chuẩn)
1. [[standard-basis|Cơ sở chính tắc]] $\mathbf{e}_1, \dots, \mathbf{e}_n$ của $\mathbb{R}^n$ là một cơ sở trực chuẩn.
2. Các vectơ $\mathbf{q}_1 = (\tfrac35, \tfrac45)$ và $\mathbf{q}_2 = (-\tfrac45, \tfrac35)$ lập thành một cơ sở trực chuẩn của $\mathbb{R}^2$. Chúng là cơ sở chính tắc quay đi một góc $\theta$ với $\cos\theta = \tfrac35$.
3. Các vectơ $(1, 1, 1)/\sqrt3$, $(1, -1, 0)/\sqrt2$ và $(1, 1, -2)/\sqrt6$ là các vectơ của ví dụ mở đầu, được co giãn về độ dài 1. Chúng lập thành một cơ sở trực chuẩn của $\mathbb{R}^3$.
4. Trong không gian các hàm số liên tục trên $[-\pi, \pi]$ với $\langle f, g \rangle = \int_{-\pi}^{\pi} f g \, dx$, các hàm $1, \cos x, \sin x, \cos 2x, \sin 2x, \dots$ lập thành một tập trực giao. Chẳng hạn $\int_{-\pi}^{\pi} \sin x \cos x \, dx = \tfrac12 \int_{-\pi}^{\pi} \sin 2x \, dx = 0$. Chương 11 dùng tập này để xấp xỉ hàm số.
5. Danh sách $(1, 0)$, $(1, 1)$ là một cơ sở của $\mathbb{R}^2$ nhưng không phải là một tập trực giao, vì $(1, 0) \cdot (1, 1) = 1$.
:::

## Tập trực giao thì độc lập

::: theorem thm:orthogonal-independent (Tập trực giao thì độc lập tuyến tính)
Một tập trực giao $\mathbf{u}_1, \dots, \mathbf{u}_k$ gồm các vectơ khác không là [[linear-independence|độc lập tuyến tính]]. Nói riêng, mọi danh sách trực chuẩn đều độc lập tuyến tính, và một danh sách trực chuẩn gồm $n$ vectơ trong một không gian có [[dimension]] $n$ là một cơ sở trực chuẩn.
:::

::: proof
Giả sử $c_1\mathbf{u}_1 + \dots + c_k\mathbf{u}_k = \mathbf{0}$. Lấy tích trong của cả hai vế với $\mathbf{u}_j$. Theo tính tuyến tính,
$$ c_1 \langle \mathbf{u}_1, \mathbf{u}_j \rangle + \dots + c_k \langle \mathbf{u}_k, \mathbf{u}_j \rangle = \langle \mathbf{0}, \mathbf{u}_j \rangle = 0 . $$
Mỗi số hạng với $i \neq j$ bằng 0, nên $c_j \langle \mathbf{u}_j, \mathbf{u}_j \rangle = 0$. Vì $\mathbf{u}_j \neq \mathbf{0}$, tính dương cho $\langle \mathbf{u}_j, \mathbf{u}_j \rangle > 0$, do đó $c_j = 0$. Điều này đúng với mọi $j$. Phần cuối suy ra từ @cor:n-vectors-basis: $n$ vectơ độc lập trong một không gian có số chiều $n$ lập thành một cơ sở.
:::

::: lean thm:orthogonal-independent
:::

Chẳng hạn, định lý cho biết các hàm $1, \cos x, \sin x, \dots, \cos nx, \sin nx$ độc lập tuyến tính, một điều không dễ thấy từ đồ thị của chúng.

## Tọa độ qua các tích trong

Phép tính ở phần mở đầu đúng trong mọi không gian tích trong.

::: proposition prop:orth-coordinates (Tọa độ trong một cơ sở trực giao)
Cho $\mathbf{u}_1, \dots, \mathbf{u}_n$ là một cơ sở trực giao của $V$ gồm các vectơ khác không. Khi đó mỗi $\mathbf{v}$ thuộc $V$ được viết là
$$ \mathbf{v} = \frac{\langle \mathbf{v}, \mathbf{u}_1 \rangle}{\langle \mathbf{u}_1, \mathbf{u}_1 \rangle}\mathbf{u}_1 + \dots + \frac{\langle \mathbf{v}, \mathbf{u}_n \rangle}{\langle \mathbf{u}_n, \mathbf{u}_n \rangle}\mathbf{u}_n . $$
Nếu cơ sở $\mathbf{q}_1, \dots, \mathbf{q}_n$ là trực chuẩn thì công thức trở thành
$$ \mathbf{v} = \langle \mathbf{v}, \mathbf{q}_1 \rangle \mathbf{q}_1 + \dots + \langle \mathbf{v}, \mathbf{q}_n \rangle \mathbf{q}_n . $$ {#eq:orth-coordinates}
:::

::: proof
Vì các $\mathbf{u}_i$ lập thành một cơ sở, ta có $\mathbf{v} = c_1\mathbf{u}_1 + \dots + c_n\mathbf{u}_n$ với các số $c_i$ nào đó. Tích trong với $\mathbf{u}_j$ cho $\langle \mathbf{v}, \mathbf{u}_j \rangle = c_j \langle \mathbf{u}_j, \mathbf{u}_j \rangle$, như trong chứng minh của @thm:orthogonal-independent. Chia cho $\langle \mathbf{u}_j, \mathbf{u}_j \rangle > 0$. Với một cơ sở trực chuẩn, mỗi $\langle \mathbf{q}_j, \mathbf{q}_j \rangle$ bằng 1.
:::

::: lean prop:orth-coordinates
:::

Vậy [[coordinate-vector|tọa độ]] thứ $j$ của $\mathbf{v}$ trong một cơ sở trực chuẩn là $\langle \mathbf{v}, \mathbf{q}_j \rangle$, độ dài có dấu của cái bóng của $\mathbf{v}$ trên đường thẳng của $\mathbf{q}_j$. @fig:orthonormal-coordinates minh họa điều này trong mặt phẳng.

::: figure fig:orthonormal-coordinates {fig=a1-orthonormal-coordinates width=0.6}
Vectơ $\mathbf{v} = (2, 1)$ trong cơ sở trực chuẩn $\mathbf{q}_1 = (\tfrac35, \tfrac45)$, $\mathbf{q}_2 = (-\tfrac45, \tfrac35)$. Các đường nét đứt hạ từ $\mathbf{v}$ vuông góc xuống hai đường thẳng, tại $\langle \mathbf{v}, \mathbf{q}_1 \rangle \mathbf{q}_1 = 2\mathbf{q}_1$ và $\langle \mathbf{v}, \mathbf{q}_2 \rangle \mathbf{q}_2 = -\mathbf{q}_2$.
:::

Ở đây $\mathbf{v} \cdot \mathbf{q}_1 = \tfrac65 + \tfrac45 = 2$ và $\mathbf{v} \cdot \mathbf{q}_2 = -\tfrac85 + \tfrac35 = -1$, nên $\mathbf{v} = 2\mathbf{q}_1 - \mathbf{q}_2$. Kiểm tra: $2(\tfrac35, \tfrac45) - (-\tfrac45, \tfrac35) = (2, 1)$.

Trong một cơ sở trực chuẩn, tích trong và độ dài được tính từ tọa độ bằng tích vô hướng, dù không gian là gì.

::: proposition prop:orth-parseval (Độ dài tính từ tọa độ)
Cho $\mathbf{q}_1, \dots, \mathbf{q}_n$ là một cơ sở trực chuẩn của $V$, và cho $\mathbf{v} = \sum a_i\mathbf{q}_i$ và $\mathbf{w} = \sum b_i\mathbf{q}_i$. Khi đó
$$ \langle \mathbf{v}, \mathbf{w} \rangle = a_1 b_1 + \dots + a_n b_n \quad\text{và}\quad \lVert \mathbf{v} \rVert^2 = a_1^2 + \dots + a_n^2 . $$ {#eq:orth-parseval}
:::

::: proof
Khai triển theo tính tuyến tính ở từng vị trí: $\langle \mathbf{v}, \mathbf{w} \rangle = \sum_i \sum_j a_i b_j \langle \mathbf{q}_i, \mathbf{q}_j \rangle$. Theo @eq:orth-orthonormal, chỉ còn lại các số hạng với $i = j$, và mỗi số hạng đó bằng $a_i b_i$. Đặt $\mathbf{w} = \mathbf{v}$ để được công thức thứ hai.
:::

::: lean prop:orth-parseval
:::

Với $\mathbf{v} = (2, 1)$ ở trên, $\lVert \mathbf{v} \rVert^2 = 2^2 + (-1)^2 = 5$, cũng bằng $2^2 + 1^2$ trong cơ sở chính tắc. Công thức @eq:orth-parseval là định lý Pythagore với $n$ cạnh trực giao. Nó sai trong một cơ sở không trực chuẩn: trong cơ sở $(1, 0)$, $(1, 1)$, vectơ $(0, 1)$ có các tọa độ $-1$ và $1$, và $(-1)^2 + 1^2 = 2 \neq 1$.

## Ma trận có các cột trực chuẩn

Đặt các vectơ $\mathbf{q}_1, \dots, \mathbf{q}_k$ của $\mathbb{R}^m$ làm các cột của một ma trận $Q$ cỡ $m \times k$. Phần tử $(i, j)$ của $Q^{\mathsf T}Q$ là hàng $i$ của $Q^{\mathsf T}$ nhân với cột $j$ của $Q$, tức là $\mathbf{q}_i \cdot \mathbf{q}_j$. Vậy
$$ \text{các cột của } Q \text{ trực chuẩn} \quad\text{khi và chỉ khi}\quad Q^{\mathsf T}Q = I_k . $$ {#eq:orth-qtq}
Đây là @eq:orth-orthonormal cho mọi cặp cùng một lúc. Nếu $k = m$, tọa độ của một vectơ $\mathbf{v}$ trong cơ sở gồm các cột là $\mathbf{c} = (\mathbf{q}_1 \cdot \mathbf{v}, \dots, \mathbf{q}_m \cdot \mathbf{v}) = Q^{\mathsf T}\mathbf{v}$. Ở Chương 5, tọa độ là $\mathbf{c} = Q^{-1}\mathbf{v}$, nên nghịch đảo của một ma trận $Q$ như vậy là ma trận [[transpose]] của nó. @sec:orthogonal-matrices nghiên cứu các ma trận này.

::: example ex:orth-coordinates-matrix (Tọa độ qua một tích ma trận)
Cho $Q$ có các cột $(1, 1, 1)/\sqrt3$, $(1, -1, 0)/\sqrt2$ và $(1, 1, -2)/\sqrt6$, và cho $\mathbf{v} = (1, 2, 3)$. Khi đó
$$ Q^{\mathsf T}\mathbf{v} = \left( \frac{6}{\sqrt3}, \frac{-1}{\sqrt2}, \frac{-3}{\sqrt6} \right) = \left( 2\sqrt3, -\frac{\sqrt2}{2}, -\frac{\sqrt6}{2} \right) . $$
Đây là các tọa độ trong cơ sở trực chuẩn. Chúng khác các số $2, -\tfrac12, -\tfrac12$ ở phần mở đầu bởi các thừa số $\sqrt3$, $\sqrt2$, $\sqrt6$, là độ dài của các vectơ trước khi co giãn. Tổng bình phương của chúng là $12 + \tfrac12 + \tfrac32 = 14 = \lVert \mathbf{v} \rVert^2$, đúng như @prop:orth-parseval khẳng định.
:::

::: pitfall pit:orth-formula-needs-orthogonal
Công thức $c_j = \langle \mathbf{v}, \mathbf{u}_j \rangle / \langle \mathbf{u}_j, \mathbf{u}_j \rangle$ chỉ dùng cho cơ sở trực giao. Trong cơ sở $\mathbf{u}_1 = (1, 0)$, $\mathbf{u}_2 = (1, 1)$, với $\mathbf{v} = (0, 1)$ nó cho các số $0$ và $\tfrac12$, và $0\mathbf{u}_1 + \tfrac12\mathbf{u}_2 = (\tfrac12, \tfrac12) \neq \mathbf{v}$. Tọa độ đúng là $-1$ và $1$. Nếu cơ sở không trực giao, hãy giải hệ, hoặc trước hết làm cho cơ sở trực giao bằng @sec:gram-schmidt.
:::

::: check chk:orthonormal-bases
1. Chứng minh rằng $(1, 2, 2)/3$, $(2, 1, -2)/3$ và $(2, -2, 1)/3$ lập thành một cơ sở trực chuẩn của $\mathbb{R}^3$, và tìm tọa độ của $(3, 0, 3)$ trong cơ sở đó.
2. Với các số $a$ và $b$ nào thì $(a, b)$ là một vectơ đơn vị trực giao với $(\tfrac35, \tfrac45)$?
3. Một ma trận $Q$ cỡ $4 \times 2$ có $Q^{\mathsf T}Q = I_2$. Tính $\lVert Q\mathbf{x} \rVert$ với $\mathbf{x} = (3, 4)$.
:::
