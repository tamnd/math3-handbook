---
title: Lời giải
source: content/A1-linear-algebra/05-dimension/solutions.md
source_hash: "27e67241"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:independence
1. Chúng phụ thuộc: $(1, 2, 3) - 2(2, 3, 4) + (3, 4, 5) = \mathbf{0}$.
2. Ma trận có các cột $(1, t)$ và $(t, 4)$ rút gọn về các phần tử trụ $1$ và $4 - t^2$. Vậy hai vectơ độc lập khi và chỉ khi $t^2 \neq 4$, nghĩa là $t \neq 2$ và $t \neq -2$.
3. Không. Ta có $x(x - 1) = x^2 - x$, nên $x - x^2 + x(x - 1) = 0$ là một phụ thuộc.
:::

::: answer chk:exchange
1. Không: $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ sinh ra $\mathbb{R}^3$, nên một danh sách độc lập có không quá 3 vectơ. Không: $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ độc lập, nên một hệ sinh có ít nhất 3 vectơ.
2. Ba vectơ nằm trong bao tuyến tính của hai vectơ thì phụ thuộc, vì $3 > 2$.
3. Có: trong $\mathbf{u}_2 = 0\mathbf{u}_1 + \mathbf{e}_2 + \mathbf{e}_3$, hệ số của $\mathbf{e}_3$ bằng 1, và $\mathbf{u}_1, \mathbf{e}_2, \mathbf{u}_2$ sinh ra $\mathbb{R}^3$. Không: hệ số của $\mathbf{u}_1$ bằng 0, và $\mathbf{u}_2, \mathbf{e}_2, \mathbf{e}_3$ chỉ sinh ra mặt phẳng của $\mathbf{e}_2$ và $\mathbf{e}_3$.
:::

::: answer chk:bases
1. Không: $(2, 4) = 2(1, 2)$, nên cặp này phụ thuộc. Không: ba vectơ của $\mathbb{R}^2$ thì phụ thuộc.
2. Phương trình cho $x = 2y - z$, với các biến tự do $y$ và $z$. Các nghiệm đặc biệt $(2, 1, 0)$ và $(-1, 0, 1)$ là một cơ sở.
3. Không. Gọi $\mathbf{e}_k$ là dãy có số hạng 1 ở vị trí $k$ và 0 ở các vị trí khác. Với mỗi $n$, các dãy $\mathbf{e}_1, \dots, \mathbf{e}_{n+1}$ độc lập, nên theo bổ đề trao đổi không có $n$ dãy nào sinh ra không gian này.
:::

::: answer chk:dimension
1. Sáu: các ma trận $E_{ij}$ với $i \le j$ là một cơ sở.
2. Không. Không gian $\mathbb{R}^4$ có số chiều 4, và ít hơn 4 vectơ thì không sinh ra nó.
3. $W$ chứa $x^3 = (x^3 + x) - x$, nên nó chứa cơ sở $1, x, x^2, x^3$, và $W = \mathcal{P}_3$.
:::

::: answer chk:coordinates
1. $(3, 3) = (2, 1) + (1, 2)$, nên tọa độ là $(1, 1)$.
2. $x^2 = 1 - 2(1 + x) + (1 + x)^2$, nên tọa độ là $(1, -2, 1)$.
3. $L_1 = -x(x - 2) = 2x - x^2$, nên tọa độ là $(0, 2, -1)$.
:::

::: answer chk:four-subspaces
1. Không gian hàng có số chiều 3 và không gian null có số chiều $7 - 3 = 4$, cả hai nằm trong $\mathbb{R}^7$. Không gian cột có số chiều 3 và không gian null trái có số chiều $5 - 3 = 2$, cả hai nằm trong $\mathbb{R}^5$.
2. Ở đây $R = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$ và $r = 1$. Không gian hàng: $(1, 1)$. Không gian null: $(-1, 1)$. Không gian cột: $(1, 1)$. Không gian null trái: $(-1, 1)$.
3. Không. Không gian hàng có số chiều $r$ và không gian null có số chiều $3 - r$. Cả hai bằng 1 chỉ khi $r = 1$ và $r = 2$.
:::

::: answer chk:dimension-of-sum
1. Tổng có số chiều từ 3 đến 5, nên $\dim (U \cap W) = 6 - \dim (U + W)$ bằng 1, 2 hoặc 3.
2. Không: theo @eq:intersection-bound, giao có số chiều ít nhất là $4 + 4 - 6 = 2$.
3. Không: khi đó tổng có số chiều $2 + 3 - 0 = 5$, lớn hơn $\dim \mathbb{R}^4$.
:::

## Bài tập

::: solution exr:independent-test
1. Độc lập. Ma trận có các cột này rút gọn về ba phần tử trụ; định thức của nó, khái niệm được định nghĩa ở Chương 7, bằng $-2$.
2. Phụ thuộc: $(1, 2, 3, 4) - 2(2, 3, 4, 5) + (3, 4, 5, 6) = \mathbf{0}$.
3. Độc lập. Từ $a(1 + x) + b(1 - x) + cx^2 = 0$ ta được $a + b = 0$, $a - b = 0$ và $c = 0$.
4. Phụ thuộc: ma trận thứ nhất trừ ma trận thứ hai bằng ma trận thứ ba.
:::

::: solution exr:bases-of-subspaces
1. $x = y - 2z$. Cơ sở $(1, 1, 0)$, $(-2, 0, 1)$; số chiều 2.
2. $x_1 = -x_2$ và $x_3 = x_4$. Cơ sở $(-1, 1, 0, 0)$, $(0, 0, 1, 1)$; số chiều 2.
3. Điều kiện là $a_0 + a_1 + a_2 + a_3 = 0$ trên các hệ số, một phương trình bốn ẩn. Cơ sở $x - 1$, $x^2 - 1$, $x^3 - 1$; số chiều 3.
4. Ma trận có bốn vectơ đã cho làm cột có các cột trụ là cột 1 và cột 3. Cơ sở $(1, 2, 1)$, $(1, 0, 1)$; số chiều 2.
:::

::: solution exr:dimension-count
1. Sai: hơn 3 vectơ của $\mathbb{R}^3$ thì phụ thuộc, theo @thm:exchange.
2. Sai: một hệ sinh của $\mathbb{R}^4$ có ít nhất 4 vectơ.
3. Đúng, theo phần 2 của @cor:n-vectors-basis.
4. Đúng, theo @prop:subspace-dimension.
5. Sai: $(1, 0)$ và $(2, 0)$ khác không và phụ thuộc.
:::

::: solution exr:coordinates-r2
1. $(1, 0)$ có tọa độ $(\tfrac12, \tfrac12)$, $(0, 1)$ có tọa độ $(\tfrac12, -\tfrac12)$, và $(5, 1)$ có tọa độ $(3, 2)$.
2. $(1, 0)$ có tọa độ $(\tfrac23, -\tfrac13)$, $(0, 1)$ có tọa độ $(-\tfrac13, \tfrac23)$, và $(5, 1)$ có tọa độ $(3, -1)$.
3. $\mathbf{x} = 3(2, 1) - (1, 2) = (5, 1)$, khớp với phần 2.
:::

::: solution exr:four-small
$R = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 0 & 0 \end{bmatrix}$ và $r = 1$. Không gian hàng: $(1, 2, 3)$, số chiều 1. Không gian null: $(-2, 1, 0)$ và $(-3, 0, 1)$, số chiều 2. Không gian cột: $(1, 2)$, số chiều 1. Không gian null trái: $(-2, 1)$, số chiều 1. Các tích vô hướng $(-2, 1, 0) \cdot (1, 2, 3)$ và $(-3, 0, 1) \cdot (1, 2, 3)$ bằng 0. Các cột của $A$ là $(1, 2)$, $(2, 4)$, $(3, 6)$, và mỗi cột có tích vô hướng với $(-2, 1)$ bằng 0.
:::

::: solution exr:extend-small
Ma trận có các cột $(1, 2, 0, 0)$, $(0, 1, 1, 0)$, $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_4$ có các cột trụ là cột 1, 2, 3 và 6. Vậy cơ sở là $(1, 2, 0, 0)$, $(0, 1, 1, 0)$, $\mathbf{e}_1$, $\mathbf{e}_4$.
:::

::: solution exr:matrices-conditions
1. $n(n + 1)/2$. Với $n = 3$: $E_{11}$, $E_{22}$, $E_{33}$, $E_{12} + E_{21}$, $E_{13} + E_{31}$, $E_{23} + E_{32}$.
2. $n(n - 1)/2$, vì đường chéo bằng 0. Với $n = 3$: $E_{12} - E_{21}$, $E_{13} - E_{31}$, $E_{23} - E_{32}$.
3. $n(n + 1)/2$. Với $n = 3$: sáu ma trận $E_{ij}$ với $i \le j$.
4. $n^2 - 1$, vì có một phương trình trên $n^2$ phần tử. Với $n = 3$: sáu ma trận $E_{ij}$ với $i \neq j$, cùng $E_{11} - E_{22}$, $E_{22} - E_{33}$.
5. Với $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, đẳng thức $AJ = JA$ cho $c = 0$ và $a = d$. Vậy $A = aI + bE_{12}$, và số chiều bằng 2.
:::

::: solution exr:polynomials-conditions
$\mathcal{P}_4$ có số chiều 5, và mỗi điều kiện tuyến tính độc lập làm số chiều giảm đi 1.

1. Số chiều 4: $x$, $x^2$, $x^3$, $x^4$.
2. Điều kiện là $a_1 + a_3 = 0$. Số chiều 4: $1$, $x^2$, $x^4$, $x^3 - x$.
3. Số chiều 3: $1$, $x^2$, $x^4$.
4. Số chiều 3: $x^2$, $x^3$, $x^4$.
5. Điều kiện là $2a_0 + \tfrac23 a_2 + \tfrac25 a_4 = 0$. Số chiều 4: $x$, $x^3$, $3x^2 - 1$, $5x^4 - 1$.
:::

::: solution exr:coordinates-lagrange
1. $L_{-1} = \tfrac12 x(x - 1)$, $L_0 = 1 - x^2$, $L_1 = \tfrac12 x(x + 1)$.
2. Tọa độ là các giá trị tại $-1$, $0$, $1$: $[1]_{\mathcal{L}} = (1, 1, 1)$, $[x]_{\mathcal{L}} = (-1, 0, 1)$, $[x^2]_{\mathcal{L}} = (1, 0, 1)$.
3. $M = \begin{bmatrix} 0 & 1 & 0 \\ -\tfrac12 & 0 & \tfrac12 \\ \tfrac12 & -1 & \tfrac12 \end{bmatrix}$ và $V = \begin{bmatrix} 1 & -1 & 1 \\ 1 & 0 & 0 \\ 1 & 1 & 1 \end{bmatrix}$, và tích của chúng bằng $I$. Lý do: $M$ đổi tọa độ Lagrange thành tọa độ đơn thức, còn $V$ làm ngược lại, nên $MV$ biến tọa độ đơn thức thành chính nó.
:::

::: solution exr:four-subspaces-3x4
1. $[\,A \mid I\,]$ rút gọn về $\left[\begin{array}{cccc|ccc} 1 & 0 & -2 & 1 & 0 & -3 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 & 1 & -1 \end{array}\right]$, và hạng bằng 2.
2. Không gian hàng: $(1, 0, -2, 1)$, $(0, 1, 1, 0)$. Không gian null: $(2, -1, 1, 0)$, $(-1, 0, 0, 1)$. Không gian cột: $(1, 0, 1)$, $(2, 1, 3)$. Không gian null trái: $(1, 1, -1)$. Các số chiều là $2 = r$, $2 = n - r$, $2 = r$ và $1 = m - r$.
3. $b_1 + b_2 - b_3 = 0$, nghĩa là $\mathbf{b}$ trực giao với cơ sở $(1, 1, -1)$ của $N(A^{\mathsf T})$. Hàng 3 của $A$ bằng hàng 1 cộng hàng 2.
:::

::: solution exr:sum-dimension-r4
Bốn vectơ đặt làm cột có hạng 3, và không gian null sinh bởi $(-1, -1, 1, 0)$: $(1, 1, 0, 0) + (0, 1, 1, 0) = (1, 2, 1, 0)$. Vậy $\dim (U + W) = 3$, và $U \cap W$ có cơ sở $(1, 2, 1, 0)$. Kiểm tra: $3 + 1 = 2 + 2$.
:::

::: solution exr:independent-functions
1. Độc lập. Đặt $t = e^x$, khi đó $ae^x + be^{2x} + ce^{3x} = at + bt^2 + ct^3$ bằng 0 với mọi $t > 0$. Một đa thức có vô số nghiệm thì là đa thức không, nên $a = b = c = 0$.
2. Độc lập. Nếu $a + bx + c\lvert x \rvert = 0$ với mọi $x$, thì $x = 0$ cho $a = 0$, và $x = \pm 1$ cho $b + c = 0$ và $-b + c = 0$.
3. Phụ thuộc. Ta có $\sin(x + k) = \cos k \sin x + \sin k \cos x$, nên ba hàm nằm trong bao tuyến tính của $\sin x$ và $\cos x$, và ba vectơ nằm trong bao tuyến tính của hai vectơ thì phụ thuộc.
4. Phụ thuộc: $\cos 2x = 2\cos^2 x - 1$.
:::

::: solution exr:three-lines
Cho $U$, $W$, $X$ là ba đường thẳng khác nhau qua $\mathbf{0}$ trong $\mathbb{R}^2$. Hai đường bất kỳ chỉ gặp nhau tại $\mathbf{0}$, và $U + W + X = \mathbb{R}^2$. Vế trái của công thức là $\dim \mathbb{R}^2 = 2$. Vế phải là $1 + 1 + 1 - 0 - 0 - 0 + 0 = 3$.
:::

::: hint exr:dimension-of-sum-proof
Với phần 2: $[\,A \ B\,](\mathbf{x}, \mathbf{z}) = \mathbf{0}$ nghĩa là $A\mathbf{x} = -B\mathbf{z}$, một vectơ thuộc cả $U$ lẫn $W$. Nếu hai vectơ của không gian null cho cùng một $A\mathbf{x}$, thì hiệu của chúng có $A\mathbf{x} = \mathbf{0}$, nên $\mathbf{x} = \mathbf{0}$ vì các cột của $A$ độc lập, và khi đó $B\mathbf{z} = \mathbf{0}$ cho $\mathbf{z} = \mathbf{0}$. Với phần 3, dùng @prop:coordinates-linear theo cách tương tự. Thư viện Lean chứng minh định lý từ `Submodule.finrank_sup_add_finrank_inf_eq` của Mathlib.
:::

::: hint exr:rank-of-sum
$(A + B)\mathbf{x} = A\mathbf{x} + B\mathbf{x}$. Sau đó dùng @prop:subspace-dimension và @thm:dimension-of-sum: $\dim (C(A) + C(B)) \le \dim C(A) + \dim C(B)$. Với phần 3, thử $A = E_{11}$, $B = E_{22}$, và $B = -A$.
:::

::: hint exr:sines-independent
Với các số tự nhiên $j, k \ge 1$, $\int_0^{\pi} \sin jx \sin kx \, dx$ bằng 0 khi $j \neq k$ và bằng $\pi/2$ khi $j = k$. Nhân một phụ thuộc $\sum c_j \sin jx = 0$ với $\sin kx$ rồi lấy tích phân.
:::

::: hint exr:hyperplanes
Với phần 1, một hàng khác không có hạng 1. Với chiều ngược lại, đặt một cơ sở của siêu phẳng làm các hàng của một ma trận cỡ $(n - 1) \times n$ và lấy một $\mathbf{a}$ khác không trong không gian null của nó. Với phần 2, dùng @eq:intersection-bound và quy nạp: một không gian con $X$ cắt một siêu phẳng theo một không gian có số chiều ít nhất là $\dim X - 1$.
:::

::: hint exr:oddtown
Trên $\mathbb{F}_2$, $\mathbf{v}_i \cdot \mathbf{v}_i$ là số thành viên của câu lạc bộ $i$ và $\mathbf{v}_i \cdot \mathbf{v}_j$ là số thành viên chung, cả hai đều lấy trong $\mathbb{F}_2$. Vậy $\mathbf{v}_i \cdot \mathbf{v}_i = 1$ và $\mathbf{v}_i \cdot \mathbf{v}_j = 0$ với $i \neq j$. Lấy tích vô hướng của một phụ thuộc với $\mathbf{v}_j$. $n$ câu lạc bộ một người đạt đúng chặn này. Với các câu lạc bộ có số thành viên chẵn, hãy ghép mọi người thành từng cặp và lấy mọi hợp của các cặp.
:::

::: hint exr:equal-sum-squares
Các điều kiện là 8 phương trình với 10 ẩn, có hạng 7, nên $\dim \mathcal{M} = 3$. Một cơ sở: ma trận có mọi phần tử bằng 1, $\begin{bmatrix} 1 & -1 & 0 \\ -1 & 0 & 1 \\ 0 & 1 & -1 \end{bmatrix}$ và $\begin{bmatrix} 0 & 1 & -1 \\ -1 & 0 & 1 \\ 1 & -1 & 0 \end{bmatrix}$. Với phần 4, cộng hàng giữa, cột giữa và hai đường chéo. Các hình vuông có tổng các hàng và tổng các cột bằng nhau lập thành một không gian có số chiều 5.
:::
