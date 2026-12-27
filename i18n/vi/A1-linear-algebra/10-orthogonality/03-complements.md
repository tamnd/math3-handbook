---
title: Phần bù trực giao
source: content/A1-linear-algebra/10-orthogonality/03-complements.md
source_hash: "ab81b3aa"
translator: agent
reviewed_by: ""
---

Một mặt phẳng đi qua gốc tọa độ trong $\mathbb{R}^3$ có một [[normal-vector|vectơ pháp tuyến]] $\mathbf{n}$, và mặt phẳng là tập các vectơ trực giao với $\mathbf{n}$. Hãy đảo ngược điều này. Tập mọi vectơ trực giao với từng vectơ của mặt phẳng là đường thẳng đi qua $\mathbf{n}$. Đường thẳng và mặt phẳng chỉ cắt nhau tại $\mathbf{0}$, và gộp lại chúng cho toàn bộ không gian: mỗi vectơ là tổng của một vectơ trên đường thẳng và một vectơ trên mặt phẳng. Mục này biến cặp “đường thẳng và mặt phẳng pháp” thành một cặp không gian con, tồn tại với mỗi không gian con của mỗi không gian tích trong hữu hạn chiều. Với một ma trận, cặp này cho tính trực giao của bốn không gian con mà Chương 5 đã vẽ trong @fig:four-subspaces.

## Định nghĩa

::: definition def:orthogonal-complement (Phần bù trực giao)
Cho $W$ là một không gian con của không gian tích trong $V$. **Phần bù trực giao** của $W$ là tập
$$ W^{\perp} = \{ \mathbf{v} \in V : \langle \mathbf{v}, \mathbf{w} \rangle = 0 \text{ với mọi } \mathbf{w} \in W \} . $$
:::

::: lean def:orthogonal-complement
:::

Ký hiệu $W^{\perp}$ được đọc là “W trực giao”. Một vectơ $\mathbf{v}$ trực giao với $W$ khi nó trực giao với mọi vectơ của $W$, nên $W^{\perp}$ là tập các vectơ trực giao với $W$.

::: proposition prop:orth-complement-subspace (Phần bù là một không gian con)
Cho $W$ là một không gian con của không gian tích trong $V$.

1. $W^{\perp}$ là một [[subspace]] của $V$, và $W \cap W^{\perp} = \{\mathbf{0}\}$.
2. Nếu $W = \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k)$ thì một vectơ $\mathbf{v}$ thuộc $W^{\perp}$ khi và chỉ khi $\langle \mathbf{v}, \mathbf{w}_i \rangle = 0$ với $i = 1, \dots, k$.
3. Nếu $U \subseteq W$ thì $W^{\perp} \subseteq U^{\perp}$. Ngoài ra $\{\mathbf{0}\}^{\perp} = V$ và $V^{\perp} = \{\mathbf{0}\}$.
:::

::: proof
1. $\langle \mathbf{0}, \mathbf{w} \rangle = 0$ với mọi $\mathbf{w}$, nên $\mathbf{0} \in W^{\perp}$. Nếu $\mathbf{u}$ và $\mathbf{v}$ thuộc $W^{\perp}$ và $c$ là một số thì $\langle \mathbf{u} + c\mathbf{v}, \mathbf{w} \rangle = \langle \mathbf{u}, \mathbf{w} \rangle + c\langle \mathbf{v}, \mathbf{w} \rangle = 0$ với mọi $\mathbf{w}$ thuộc $W$. Nếu $\mathbf{v}$ thuộc cả $W$ lẫn $W^{\perp}$ thì nó trực giao với chính nó, nên $\langle \mathbf{v}, \mathbf{v} \rangle = 0$ và $\mathbf{v} = \mathbf{0}$ theo tính dương.
2. Nếu $\mathbf{v}$ trực giao với mọi $\mathbf{w}_i$ và $\mathbf{w} = c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k$ thì $\langle \mathbf{v}, \mathbf{w} \rangle = c_1\langle \mathbf{v}, \mathbf{w}_1 \rangle + \dots + c_k\langle \mathbf{v}, \mathbf{w}_k \rangle = 0$. Chiều ngược lại đúng vì mỗi $\mathbf{w}_i$ thuộc $W$.
3. Một vectơ trực giao với mọi vectơ của $W$ thì trực giao với mọi vectơ của tập nhỏ hơn $U$. Mọi vectơ đều trực giao với $\mathbf{0}$. Một vectơ của $V^{\perp}$ thuộc cả $V$ lẫn $V^{\perp}$, nên nó bằng $\mathbf{0}$ theo phần 1.
:::

::: lean prop:orth-complement-subspace
:::

Phần 2 biến việc tính $W^{\perp}$ thành một danh sách hữu hạn các phương trình: bạn chỉ cần thử với một hệ sinh, chứ không phải với vô hạn vectơ của $W$.

::: example ex:orth-complements (Các phần bù)
1. Trong $\mathbb{R}^3$, cho $L$ là đường thẳng đi qua $\mathbf{n} = (1, 2, 2)$. Theo phần 2, $L^{\perp}$ là mặt phẳng $x + 2y + 2z = 0$. @fig:complement-line-plane vẽ cặp này.
2. Trong $\mathbb{R}^2$, phần bù của trục $x$ là trục $y$.
3. Cho $V$ là các đa thức bậc không quá 1 với $\langle p, q \rangle = \int_0^1 p q \, dx$, và cho $W$ là các hằng số. Một đa thức $a + bx$ thuộc $W^{\perp}$ khi và chỉ khi $\langle a + bx, 1 \rangle = a + b/2 = 0$. Vậy $W^{\perp}$ là đường thẳng sinh bởi $x - \tfrac12$, hàm số ở hình (b) của @fig:function-angle.
:::

::: figure fig:complement-line-plane {fig=a1-complement-line-plane width=0.6}
Đường thẳng $L$ đi qua $\mathbf{n} = (1, 2, 2)$ và phần bù $L^{\perp}$ của nó, mặt phẳng $x + 2y + 2z = 0$. Vectơ $(3, 3, 0)$ tách thành $(1, 2, 2) + (2, 1, -2)$, mỗi phần nằm trên một không gian con.
:::

## Lại bàn về bốn không gian con

Một vectơ $\mathbf{x}$ thuộc [[null-space|không gian null]] $N(A)$ khi $A\mathbf{x} = \mathbf{0}$. Xét từng hàng, điều này nói rằng $\mathbf{x}$ trực giao với mọi hàng của $A$. Các hàng sinh ra [[row-space|không gian hàng]] $C(A^{\mathsf T})$, nên phần 2 của @prop:orth-complement-subspace cho nửa đầu của khẳng định tiếp theo.

::: proposition prop:fundamental-orthogonality (Tính trực giao của bốn không gian con)
Với mọi ma trận $A$ cỡ $m \times n$,
$$ N(A) = C(A^{\mathsf T})^{\perp} \quad\text{trong } \mathbb{R}^n, \qquad N(A^{\mathsf T}) = C(A)^{\perp} \quad\text{trong } \mathbb{R}^m . $$ {#eq:orth-four-subspaces}
:::

::: proof
Thành phần thứ $i$ của $A\mathbf{x}$ là tích vô hướng của hàng $i$ của $A$ với $\mathbf{x}$. Vậy $A\mathbf{x} = \mathbf{0}$ khi và chỉ khi $\mathbf{x}$ trực giao với mọi hàng, và theo phần 2 của @prop:orth-complement-subspace, khi và chỉ khi $\mathbf{x}$ thuộc $C(A^{\mathsf T})^{\perp}$. Áp dụng điều này cho $A^{\mathsf T}$ thay cho $A$: các hàng của $A^{\mathsf T}$ là các cột của $A$, do đó $N(A^{\mathsf T}) = C(A)^{\perp}$.
:::

::: lean prop:fundamental-orthogonality
:::

@fig:row-null-orthogonal minh họa nửa đầu cho một ma trận cỡ $2 \times 3$. Nửa sau giải thích tên gọi [[left-null-space|không gian null trái]]: một vectơ $\mathbf{y}$ với $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$ trực giao với mọi cột. Với ma trận trong hình, $\operatorname{rank} A = 2$, nên $\dim N(A) = 3 - 2 = 1$ theo @eq:dim-column-null, và $1 + 2 = 3$. Phép đếm này không phải ngẫu nhiên.

::: figure fig:row-null-orthogonal {fig=a1-row-null-orthogonal width=0.6}
Với $A$ có các hàng $(1, 0, -1)$ và $(1, 1, 1)$, không gian hàng $C(A^{\mathsf T})$ là một mặt phẳng trong $\mathbb{R}^3$ và không gian null $N(A)$ là đường thẳng đi qua $(1, -2, 1)$. Đường thẳng vuông góc với mặt phẳng.
:::

## Phần bù trong $\mathbb{R}^n$

::: theorem thm:complement (Phần bù trực giao)
Cho $W$ là một không gian con của $\mathbb{R}^n$ với tích vô hướng. Khi đó
$$ \mathbb{R}^n = W \oplus W^{\perp}, \qquad \dim W + \dim W^{\perp} = n, \qquad (W^{\perp})^{\perp} = W . $$ {#eq:orth-complement}
:::

::: proof
Đặt $k = \dim W$, và cho $\mathbf{w}_1, \dots, \mathbf{w}_k$ là một cơ sở của $W$; nếu $k = 0$ thì $W^{\perp} = \mathbb{R}^n$ và cả ba khẳng định đều đúng. Cho $A$ là ma trận cỡ $k \times n$ có các hàng $\mathbf{w}_1^{\mathsf T}, \dots, \mathbf{w}_k^{\mathsf T}$. Khi đó $C(A^{\mathsf T}) = W$, và $W^{\perp} = N(A)$ theo @prop:fundamental-orthogonality. Các hàng độc lập tuyến tính, nên $\operatorname{rank} A = \dim C(A^{\mathsf T}) = k$ theo @thm:row-rank-column-rank. Theo @eq:dim-column-null,
$$ \dim W^{\perp} = \dim N(A) = n - \operatorname{rank} A = n - k . $$
Tổng $W + W^{\perp}$ là tổng trực tiếp theo @thm:direct-sum-criterion, vì $W \cap W^{\perp} = \{\mathbf{0}\}$. Theo @thm:dimension-of-sum, $\dim(W + W^{\perp}) = \dim W + \dim W^{\perp} - \dim(W \cap W^{\perp}) = k + (n - k) - 0 = n$, và $W + W^{\perp} = \mathbb{R}^n$ theo @prop:subspace-dimension.

Với khẳng định cuối, mỗi $\mathbf{w}$ thuộc $W$ trực giao với mọi vectơ của $W^{\perp}$, nên $W \subseteq (W^{\perp})^{\perp}$. Khẳng định thứ hai áp dụng cho $W^{\perp}$ cho $\dim (W^{\perp})^{\perp} = n - (n - k) = k = \dim W$. Theo @prop:subspace-dimension, một không gian con của $(W^{\perp})^{\perp}$ có cùng số chiều thì bằng chính nó.
:::

::: lean thm:complement
:::

Chứng minh dùng tích vô hướng trên $\mathbb{R}^n$ để biến $W^{\perp}$ thành một không gian null. @cor:orth-complement-any của @sec:gram-schmidt chứng minh cùng ba khẳng định đó trong mọi không gian tích trong hữu hạn chiều, với một cơ sở trực chuẩn thay cho ma trận. Trong một không gian vô hạn chiều, khẳng định thứ ba có thể sai; tập A2 sẽ gặp điều này.

Với $W = C(A^{\mathsf T})$, định lý nói rằng $N(A)$ và $C(A^{\mathsf T})$ tách $\mathbb{R}^n$, và không gian hàng là phần bù của không gian null: $C(A^{\mathsf T}) = N(A)^{\perp}$. Mỗi $\mathbf{x}$ thuộc $\mathbb{R}^n$ có dạng $\mathbf{x}_r + \mathbf{x}_n$ với $\mathbf{x}_r$ thuộc không gian hàng và $\mathbf{x}_n$ thuộc không gian null, và $A\mathbf{x} = A\mathbf{x}_r$. Tương tự, $\mathbb{R}^m = C(A) \oplus N(A^{\mathsf T})$. Đây là điều Chương 5 đã hứa, và giờ đây bức tranh của @fig:four-subspaces có các góc vuông.

::: example ex:orth-complement-r4 (Một phần bù trong $\mathbb{R}^4$)
Cho $W$ là bao tuyến tính của $\mathbf{w}_1 = (1, 1, 0, 0)$ và $\mathbf{w}_2 = (0, 1, 1, 1)$ trong $\mathbb{R}^4$. Tìm một cơ sở của $W^{\perp}$.

Vectơ $\mathbf{x}$ thuộc $W^{\perp}$ khi $x_1 + x_2 = 0$ và $x_2 + x_3 + x_4 = 0$. Đây là hệ $A\mathbf{x} = \mathbf{0}$ với các hàng $\mathbf{w}_1$ và $\mathbf{w}_2$. Ma trận đã ở dạng bậc thang, với các phần tử trụ ở cột 1 và cột 2, và các biến tự do $x_3$ và $x_4$. Các nghiệm đặc biệt là
$$ \mathbf{s}_1 = (1, -1, 1, 0) \quad (x_3 = 1, x_4 = 0), \qquad \mathbf{s}_2 = (1, -1, 0, 1) \quad (x_3 = 0, x_4 = 1) . $$
Vậy $\dim W^{\perp} = 2 = 4 - \dim W$, đúng như @thm:complement khẳng định. Kiểm tra: $\mathbf{s}_1 \cdot \mathbf{w}_1 = 0$, $\mathbf{s}_1 \cdot \mathbf{w}_2 = -1 + 1 = 0$, $\mathbf{s}_2 \cdot \mathbf{w}_1 = 0$ và $\mathbf{s}_2 \cdot \mathbf{w}_2 = -1 + 1 = 0$. Cơ sở $\mathbf{s}_1, \mathbf{s}_2$ không trực giao, vì $\mathbf{s}_1 \cdot \mathbf{s}_2 = 2$. Cơ sở $\mathbf{s}_1$, $\mathbf{s}_2 - \mathbf{s}_1 = (0, 0, -1, 1)$ thì trực giao; @sec:gram-schmidt biến bước này thành một phương pháp.
:::

::: pitfall pit:orth-perpendicular-planes
Hai không gian con có thể “vuông góc” theo nghĩa thông thường mà không phải là phần bù trực giao của nhau, thậm chí không trực giao với nhau. Mặt phẳng $z = 0$ và mặt phẳng $x = 0$ của $\mathbb{R}^3$ cắt nhau theo một góc vuông, nhưng cả hai đều chứa $\mathbf{e}_2 = (0, 1, 0)$, một vectơ không trực giao với chính nó. Phần bù của mặt phẳng $z = 0$ là đường thẳng trục $z$, và $2 + 1 = 3$. Hai không gian con $U$ và $W$ của $\mathbb{R}^n$ với $U \subseteq W^{\perp}$ có $\dim U + \dim W \le n$, nên hai mặt phẳng trong $\mathbb{R}^3$ không bao giờ trực giao với nhau.
:::

::: check chk:complements
1. Tìm $W^{\perp}$ với $W$ là mặt phẳng sinh bởi $(1, 0, 1)$ và $(0, 1, 1)$ trong $\mathbb{R}^3$.
2. Một ma trận $A$ cỡ $3 \times 5$ có hạng 2. Tìm số chiều của $C(A^{\mathsf T})^{\perp}$ và của $C(A)^{\perp}$.
3. Đường thẳng đi qua $(1, 1, 1)$ có phải là phần bù trực giao của đường thẳng đi qua $(1, -1, 0)$ trong $\mathbb{R}^3$ không?
:::
