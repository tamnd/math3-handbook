---
title: Lời giải
source: content/A1-linear-algebra/10-orthogonality/solutions.md
source_hash: "6aac0fa7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:inner-products
1. Không. Phép này cho $(u_1 + u_2)(v_1 + v_2)$, và với $\mathbf{u} = \mathbf{v} = (1, -1)$ nó cho $1 - 1 - 1 + 1 = 0$ trong khi $\mathbf{u} \neq \mathbf{0}$. Tính dương bị vi phạm.
2. $\lVert x^2 \rVert^2 = \int_0^1 x^4 \, dx = \tfrac15$, nên $\lVert x^2 \rVert = 1/\sqrt5$.
3. $(3, -2)$, vì $2 \cdot 1 \cdot 3 + 3 \cdot 1 \cdot (-2) = 0$. Mọi bội khác không của nó cũng thỏa mãn.
:::

::: answer chk:orthonormal-bases
1. Mỗi vectơ có độ dài $\sqrt{1 + 4 + 4}/3 = 1$, và các tích vô hướng là $(2 + 2 - 4)/9$, $(2 - 4 + 2)/9$ và $(4 - 2 - 2)/9$, đều bằng 0. Theo @thm:orthogonal-independent, ba vectơ trực chuẩn trong $\mathbb{R}^3$ lập thành một cơ sở. Tọa độ của $(3, 0, 3)$ là $(3 + 0 + 6)/3 = 3$, $(6 + 0 - 6)/3 = 0$ và $(6 + 0 + 3)/3 = 3$.
2. $(a, b) = (\tfrac45, -\tfrac35)$ hoặc $(a, b) = (-\tfrac45, \tfrac35)$.
3. $\lVert Q\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T}Q^{\mathsf T}Q\mathbf{x} = \lVert \mathbf{x} \rVert^2$, nên $\lVert Q\mathbf{x} \rVert = 5$.
:::

::: answer chk:complements
1. $W^{\perp}$ là đường thẳng gồm các vectơ trực giao với $(1, 0, 1)$ và $(0, 1, 1)$, tức là các nghiệm của $x + z = 0$ và $y + z = 0$. Đó là đường thẳng đi qua $(1, 1, -1)$.
2. $C(A^{\mathsf T})^{\perp} = N(A)$ có số chiều $5 - 2 = 3$, và $C(A)^{\perp} = N(A^{\mathsf T})$ có số chiều $3 - 2 = 1$.
3. Không. Theo @thm:complement, phần bù của một đường thẳng trong $\mathbb{R}^3$ là một mặt phẳng. Vectơ $(1, 1, 1)$ nằm trong phần bù của đường thẳng đi qua $(1, -1, 0)$, nhưng $(0, 0, 1)$ cũng vậy, và vectơ này không nằm trên đường thẳng đi qua $(1, 1, 1)$.
:::

::: answer chk:projections
1. $\mathbf{a} \cdot \mathbf{b} = 6$ và $\mathbf{a} \cdot \mathbf{a} = 3$, nên $\mathbf{p} = 2\mathbf{a} = (2, 2, 2)$ và $\mathbf{e} = (-1, 0, 1)$, với $\mathbf{e} \cdot \mathbf{a} = 0$.
2. $P = \tfrac15\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$, và $P^2 = \tfrac{1}{25}\begin{bmatrix} 5 & 10 \\ 10 & 20 \end{bmatrix} = P$.
3. $\mathbf{0}$. Vectơ $\mathbf{p} = \mathbf{0}$ thuộc $W$, và $\mathbf{b} - \mathbf{0} = \mathbf{b}$ thuộc $W^{\perp}$.
:::

::: answer chk:gram-schmidt
1. $\mathbf{q}_1 = (\tfrac35, \tfrac45)$. Khi đó $(1, 0) \cdot \mathbf{q}_1 = \tfrac35$ và $\mathbf{v}_2 = (1, 0) - \tfrac35\mathbf{q}_1 = (\tfrac{16}{25}, -\tfrac{12}{25})$, có độ dài $\tfrac45$, nên $\mathbf{q}_2 = (\tfrac45, -\tfrac35)$.
2. $\lVert 1 \rVert = 1$, nên $q_1 = 1$. Khi đó $\langle x, 1 \rangle = \tfrac12$ và $v_2 = x - \tfrac12$, với $\lVert v_2 \rVert^2 = \int_0^1 (x - \tfrac12)^2 \, dx = \tfrac{1}{12}$. Vậy $q_2 = 2\sqrt3\,(x - \tfrac12)$.
3. $Q = A$ và $R = I$. Đây là một phân tích thuộc loại trong @thm:qr, và chỉ có duy nhất một phân tích như vậy.
:::

::: answer chk:orthogonal-matrices
1. Hàng đầu tiên phải là một vectơ đơn vị trực giao với $(\tfrac35, \tfrac45)$, nên $(a, b) = (\tfrac45, -\tfrac35)$ hoặc $(-\tfrac45, \tfrac35)$. Khi đó các hàng trực chuẩn, nên $QQ^{\mathsf T} = I$, và $Q$ là ma trận trực giao theo @prop:orthogonal-matrix.
2. Cả ba đều bằng $\det Q$, tức là bằng $1$ hoặc $-1$: $\det Q^{\mathsf T} = \det Q$, $\det Q^{-1} = 1/\det Q = \det Q$, và $\det Q^3 = (\det Q)^3 = \det Q$.
3. $\lVert \mathbf{x} \rVert = \lVert Q\mathbf{x} \rVert = \sqrt{9 + 16 + 144} = 13$.
:::

::: answer chk:householder
1. Theo @prop:orth-householder-target, $\mathbf{v} = (0, 1) - (1, 0) = (-1, 1)$ và $H = I - \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Tấm gương là đường thẳng $y = x$.
2. Vì $x_1 = -3 < 0$, ta có $\alpha = 5$ và $\mathbf{v} = (-3 - 5, 4) = (-8, 4)$. Phép phản xạ biến $\mathbf{x}$ thành $(5, 0)$.
3. Pháp tuyến của phép phản xạ thứ hai có số 0 ở vị trí 1. Vì vậy $H_2$ giữ nguyên hàng 1, và trên mỗi cột nó chỉ thay đổi các phần tử $2, \dots, m$, bằng một ánh xạ tuyến tính. Ở cột 1 các phần tử này bằng 0, và một ánh xạ tuyến tính biến $\mathbf{0}$ thành $\mathbf{0}$.
:::

## Bài tập

::: solution exr:orth-check-inner
1. Có. Đây là tích có trọng số @eq:orth-weighted với các trọng số 2 và 1.
2. Không. Phép này không tuyến tính: $\langle \mathbf{0}, \mathbf{0} \rangle = 1$, trong khi tính tuyến tính cho $\langle 0\mathbf{x}, \mathbf{y} \rangle = 0$. Tính dương cũng bị vi phạm.
3. Không. $\langle \mathbf{e}_1, \mathbf{e}_1 \rangle = 0$, và $\langle (1, -1), (1, -1) \rangle = -2$.
4. Có. Tính đối xứng và tính tuyến tính được thỏa mãn vì mỗi số hạng là tích của một phần tử của $\mathbf{x}$ và một phần tử của $\mathbf{y}$, và hai số hạng ở giữa đối xứng với nhau. Về tính dương, $\langle \mathbf{x}, \mathbf{x} \rangle = x_1^2 + 2x_1x_2 + 2x_2^2 = (x_1 + x_2)^2 + x_2^2$, biểu thức này chỉ bằng 0 khi $x_2 = 0$ và $x_1 + x_2 = 0$, tức là khi $\mathbf{x} = \mathbf{0}$.
:::

::: solution exr:orth-project-lines
1. $\mathbf{a} \cdot \mathbf{b} = 7$ và $\mathbf{a} \cdot \mathbf{a} = 25$, nên $\mathbf{p} = \tfrac{7}{25}(3, 4) = (\tfrac{21}{25}, \tfrac{28}{25})$ và $\mathbf{e} = (\tfrac{4}{25}, -\tfrac{3}{25})$. Kiểm tra: $\tfrac{12 - 12}{25} = 0$.
2. $\mathbf{a} \cdot \mathbf{b} = 3$ và $\mathbf{a} \cdot \mathbf{a} = 2$, nên $\mathbf{p} = (\tfrac32, 0, \tfrac32)$ và $\mathbf{e} = (-\tfrac12, 2, \tfrac12)$. Kiểm tra: $-\tfrac12 + \tfrac12 = 0$.
3. $\mathbf{a} \cdot \mathbf{b} = 1$ và $\mathbf{a} \cdot \mathbf{a} = 4$, nên $\mathbf{p} = (\tfrac14, \tfrac14, \tfrac14, \tfrac14)$ và $\mathbf{e} = (\tfrac34, -\tfrac14, -\tfrac14, -\tfrac14)$. Kiểm tra: $\tfrac34 - \tfrac34 = 0$.
:::

::: solution exr:orth-check-orthonormal
1. Mỗi vectơ có bốn phần tử $\pm\tfrac12$, nên độ dài của nó là $\sqrt{4/4} = 1$. Hai vectơ khác nhau cùng dấu ở đúng hai vị trí và khác dấu ở hai vị trí còn lại, nên tích vô hướng của chúng là $\tfrac14(1 + 1 - 1 - 1) = 0$. Theo @thm:orthogonal-independent, bốn vectơ trực chuẩn trong $\mathbb{R}^4$ lập thành một cơ sở.
2. $\mathbf{v} \cdot \mathbf{q}_1 = \tfrac{10}{2} = 5$, $\mathbf{v} \cdot \mathbf{q}_2 = \tfrac{1 + 2 - 3 - 4}{2} = -2$, $\mathbf{v} \cdot \mathbf{q}_3 = \tfrac{1 - 2 + 3 - 4}{2} = -1$ và $\mathbf{v} \cdot \mathbf{q}_4 = \tfrac{1 - 2 - 3 + 4}{2} = 0$. Vậy $\mathbf{v} = 5\mathbf{q}_1 - 2\mathbf{q}_2 - \mathbf{q}_3$, và $25 + 4 + 1 + 0 = 30 = 1 + 4 + 9 + 16$.
:::

::: solution exr:orth-gs-hand
$r_{11} = \lVert \mathbf{a}_1 \rVert = 2$ và $\mathbf{q}_1 = \tfrac12(1, 1, 1, 1)$. Khi đó $r_{12} = \mathbf{a}_2 \cdot \mathbf{q}_1 = 5$ và $\mathbf{v}_2 = (1, 2, 3, 4) - \tfrac52(1, 1, 1, 1) = (-\tfrac32, -\tfrac12, \tfrac12, \tfrac32)$, với $r_{22} = \lVert \mathbf{v}_2 \rVert = \sqrt{5}$. Vậy $\mathbf{q}_2 = (-3, -1, 1, 3)/(2\sqrt5)$, và
$$ \begin{bmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 3 \\ 1 & 4 \end{bmatrix} = \begin{bmatrix} 1/2 & -3/(2\sqrt5) \\ 1/2 & -1/(2\sqrt5) \\ 1/2 & 1/(2\sqrt5) \\ 1/2 & 3/(2\sqrt5) \end{bmatrix} \begin{bmatrix} 2 & 5 \\ 0 & \sqrt5 \end{bmatrix} . $$
:::

::: solution exr:orth-angle-functions
1. $\lVert x \rVert^2 = \tfrac13$, $\lVert x^2 \rVert^2 = \tfrac15$ và $\langle x, x^2 \rangle = \int_0^1 x^3 \, dx = \tfrac14$. Vậy $\lVert x \rVert = 1/\sqrt3$, $\lVert x^2 \rVert = 1/\sqrt5$, và $\cos\theta = \tfrac14\sqrt{15} \approx 0.968$, nên $\theta \approx 14.5^\circ$. Hai hàm số này gần như cùng hướng.
2. $\langle x^2 - cx, x \rangle = \tfrac14 - \tfrac{c}{3} = 0$ cho $c = \tfrac34$.
:::

::: solution exr:orth-complement-compute
1. Tập nghiệm của $x + 2y + 3z = 0$, với cơ sở $(-2, 1, 0)$, $(-3, 0, 1)$.
2. Tập nghiệm của $x_1 + x_3 = 0$ và $x_2 + x_4 = 0$, với cơ sở $(-1, 0, 1, 0)$, $(0, -1, 0, 1)$.
3. Mặt phẳng này là $\{(1, 1, 1)\}^{\perp}$, đường thẳng tương ứng của nó là đường thẳng $L$ đi qua $(1, 1, 1)$, và $W = L^{\perp}$. Theo @thm:complement, $W^{\perp} = (L^{\perp})^{\perp} = L$, với cơ sở $(1, 1, 1)$.
:::

::: solution exr:orth-projection-matrix
1. Gọi $A$ là ma trận có các cột $(1, 0, 1)$ và $(1, 1, 0)$; khi đó $A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ và $(A^{\mathsf T}A)^{-1} = \tfrac13\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$. Suy ra
$$ P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T} = \frac13\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & -1 \\ 1 & -1 & 2 \end{bmatrix} . $$
Ma trận này đối xứng, và nhân trực tiếp cho $P^2 = \tfrac19\begin{bmatrix} 6 & 3 & 3 \\ 3 & 6 & -3 \\ 3 & -3 & 6 \end{bmatrix} = P$.
2. $\mathbf{n} = (1, -1, -1)$ trực giao với cả hai cột. Khi đó $I - P = \tfrac13\begin{bmatrix} 1 & -1 & -1 \\ -1 & 1 & 1 \\ -1 & 1 & 1 \end{bmatrix} = \mathbf{n}\mathbf{n}^{\mathsf T}/3$.
3. $P\mathbf{b}$ thuộc $C(P)$. Với mỗi vectơ $P\mathbf{y}$ của $C(P)$, $(\mathbf{b} - P\mathbf{b}) \cdot P\mathbf{y} = (P^{\mathsf T}(\mathbf{b} - P\mathbf{b})) \cdot \mathbf{y} = (P\mathbf{b} - P^2\mathbf{b}) \cdot \mathbf{y} = 0$ theo @eq:transpose-dot. Vậy $P\mathbf{b}$ là hình chiếu trực giao của $\mathbf{b}$ lên $C(P)$.
:::

::: solution exr:orth-qr-small
$\mathbf{q}_1 = \tfrac12(1, 1, 1, 1)$ với $r_{11} = 2$, $r_{12} = (3 + 1 + 1 + 3)/2 = 4$, $\mathbf{v}_2 = (3, 1, 1, 3) - 2(1, 1, 1, 1) = (1, -1, -1, 1)$, $r_{22} = 2$ và $\mathbf{q}_2 = \tfrac12(1, -1, -1, 1)$. Vậy
$$ Q = \frac12\begin{bmatrix} 1 & 1 \\ 1 & -1 \\ 1 & -1 \\ 1 & 1 \end{bmatrix}, \qquad R = \begin{bmatrix} 2 & 4 \\ 0 & 2 \end{bmatrix} . $$
Khi đó $Q^{\mathsf T}\mathbf{b} = (5, 0)$, và $R\hat{\mathbf{x}} = (5, 0)$ cho $\hat x_2 = 0$ và $\hat x_1 = \tfrac52$. Hình chiếu là $A\hat{\mathbf{x}} = (\tfrac52, \tfrac52, \tfrac52, \tfrac52)$, và sai số $(-\tfrac32, -\tfrac12, \tfrac12, \tfrac32)$ trực giao với cả hai cột.
:::

::: solution exr:orth-four-subspaces
Phép biến đổi hàng $R_2 \to R_2 - 2R_1$ cho các hàng $(1, 2, 0)$ và $(0, 0, 1)$, nên $\operatorname{rank} A = 2$. Không gian hàng có cơ sở $(1, 2, 0)$, $(0, 0, 1)$, và không gian null có cơ sở $(-2, 1, 0)$; cả hai hàng đều trực giao với $(-2, 1, 0)$, và $2 + 1 = 3$. Không gian cột là toàn bộ $\mathbb{R}^2$, với cơ sở $(1, 2)$, $(0, 1)$, và không gian null trái là $\{\mathbf{0}\}$, với cơ sở rỗng; $2 + 0 = 2$. Để tách, $\mathbf{x}_n$ là hình chiếu của $\mathbf{x}$ lên không gian null, $\tfrac{-2 + 1}{5}(-2, 1, 0) = (\tfrac25, -\tfrac15, 0)$, và $\mathbf{x}_r = \mathbf{x} - \mathbf{x}_n = (\tfrac35, \tfrac65, 1) = \tfrac35(1, 2, 0) + (0, 0, 1)$. Khi đó $A\mathbf{x} = (3, 7)$ và $A\mathbf{x}_r = (\tfrac35 + \tfrac{12}{5}, \tfrac65 + \tfrac{24}{5} + 1) = (3, 7)$.
:::

::: solution exr:orth-parallelogram
1. Theo @prop:orth-pythagoras, $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\langle \mathbf{u}, \mathbf{v} \rangle + \lVert \mathbf{v} \rVert^2$, và thay $\mathbf{v}$ bằng $-\mathbf{v}$ ta được $\lVert \mathbf{u} - \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 - 2\langle \mathbf{u}, \mathbf{v} \rangle + \lVert \mathbf{v} \rVert^2$. Cộng lại. Trong một hình bình hành có các cạnh $\mathbf{u}$ và $\mathbf{v}$, tổng bình phương hai đường chéo bằng tổng bình phương bốn cạnh.
2. Với $\mathbf{u} = (1, 0)$ và $\mathbf{v} = (0, 1)$, $\lVert \mathbf{u} + \mathbf{v} \rVert_{\max} = \lVert \mathbf{u} - \mathbf{v} \rVert_{\max} = 1$, nên vế trái của đẳng thức bằng 2, trong khi vế phải bằng $2 + 2 = 4$. Vì đẳng thức đúng với mọi tích trong, không có tích trong nào cho các độ dài này.
:::

::: solution exr:orth-reflector-three
1. $\lVert \mathbf{x} \rVert = 3$ và $x_1 > 0$, nên $\alpha = -3$ và $\mathbf{v} = (1 + 3, 2, 2) = (4, 2, 2)$, với $\mathbf{v}^{\mathsf T}\mathbf{v} = 24$. Khi đó
$$ H = I - \frac{1}{12}\begin{bmatrix} 16 & 8 & 8 \\ 8 & 4 & 4 \\ 8 & 4 & 4 \end{bmatrix} = \frac13\begin{bmatrix} -1 & -2 & -2 \\ -2 & 2 & -1 \\ -2 & -1 & 2 \end{bmatrix} . $$
2. $H\mathbf{x} = \tfrac13(-1 - 4 - 4, -2 + 4 - 2, -2 - 2 + 4) = (-3, 0, 0)$. $H$ đối xứng do dạng của nó. Các cột của $H$ có độ dài $\sqrt{1 + 4 + 4}/3 = 1$ và các tích vô hướng giữa chúng là $(2 - 4 + 2)/9 = 0$, $(2 + 2 - 4)/9 = 0$ và $(4 - 2 - 2)/9 = 0$, nên $H^{\mathsf T}H = H^2 = I$.
3. $H(0, 3, 0) = (-2, 2, -1)$, bằng 3 lần cột thứ hai của $H$, và độ dài của nó là $\sqrt{4 + 4 + 1} = 3$.
:::

::: solution exr:orth-nearest-line
Hệ phương trình chuẩn là $\langle 1, 1 \rangle a + \langle x, 1 \rangle b = \langle x^2, 1 \rangle$ và $\langle 1, x \rangle a + \langle x, x \rangle b = \langle x^2, x \rangle$, tức là $a + \tfrac12 b = \tfrac13$ và $\tfrac12 a + \tfrac13 b = \tfrac14$. Hệ này cho $b = 1$ và $a = -\tfrac16$, nên đa thức gần nhất là $x - \tfrac16$. Sai số $e = x^2 - x + \tfrac16$ thỏa mãn $\langle e, 1 \rangle = \tfrac13 - \tfrac12 + \tfrac16 = 0$ và $\langle e, x \rangle = \tfrac14 - \tfrac13 + \tfrac{1}{12} = 0$. Vì $e$ trực giao với $x - \tfrac16$, ta có $\lVert e \rVert^2 = \langle e, x^2 \rangle = \tfrac15 - \tfrac14 + \tfrac{1}{18} = \tfrac{1}{180}$, và khoảng cách là $1/\sqrt{180} = 1/(6\sqrt5) \approx 0.075$.
:::

::: hint exr:orth-complement-proof
1. Viết $\mathbf{v} = \sum_i \langle \mathbf{v}, \mathbf{q}_i \rangle \mathbf{q}_i$ theo @eq:orth-coordinates. Vectơ $\mathbf{v}$ thuộc $W^{\perp}$ khi và chỉ khi $\langle \mathbf{v}, \mathbf{q}_i \rangle = 0$ với $i \le k$. Khi đó $\dim W^{\perp} = n - k$, và cùng lập luận đó, với vai trò hai phần của cơ sở đổi cho nhau, cho $(W^{\perp})^{\perp} = W$.
2. Với đẳng thức thứ nhất, một vectơ trực giao với mọi $\mathbf{u} + \mathbf{w}$ khi và chỉ khi nó trực giao với mọi $\mathbf{u}$ và mọi $\mathbf{w}$. Với đẳng thức thứ hai, áp dụng đẳng thức thứ nhất cho $U^{\perp}$ và $W^{\perp}$ rồi lấy phần bù, dùng $(X^{\perp})^{\perp} = X$.
:::

::: hint exr:orth-group
1. Làm theo @prop:orth-matrix-group.
2. Nếu $Q$ là tam giác trên thì $Q^{-1}$ cũng vậy: phép thế ngược giải $Q\mathbf{x} = \mathbf{e}_j$ với $x_i = 0$ khi $i > j$, và $\mathbf{x}$ này là cột $j$ của $Q^{-1}$. Nhưng $Q^{-1} = Q^{\mathsf T}$ là tam giác dưới. Một ma trận vừa là tam giác trên vừa là tam giác dưới thì là ma trận đường chéo, và các phần tử đường chéo $d$ của nó thỏa mãn $d^2 = 1$.
3. $Q_2^{\mathsf T}Q_1$ là ma trận trực giao và $R_2R_1^{-1}$ là tam giác trên với đường chéo dương, nên cả hai đều bằng $I$.
:::

::: hint exr:orth-legendre
1. $\langle x^k, x^l \rangle = \int_{-1}^1 x^{k+l} \, dx$ bằng $2/(k + l + 1)$ khi $k + l$ chẵn và bằng 0 khi tổng đó lẻ. Với $x^3$ bạn chỉ cần hình chiếu của nó lên $x$, và $\langle x^3, x \rangle / \langle x, x \rangle = \tfrac{2/5}{2/3} = \tfrac35$.
2. $P_0 = 1$, $P_1 = x$, $P_2 = \tfrac12(3x^2 - 1)$, $P_3 = \tfrac12(5x^3 - 3x)$.
3. Tích của một lũy thừa lẻ và một lũy thừa chẵn là một hàm lẻ.
:::

::: hint exr:orth-reorthogonalize
Lượt thứ hai loại bỏ phần theo hướng $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$ mà sai số làm tròn đã đưa trở lại ở lượt thứ nhất. Với độ chính xác kép, độ mất trực giao khi dùng hai lượt vẫn ở gần $10^{-15}$ với cả bốn cấp, trong khi quá trình cổ điển với một lượt đạt khoảng 1 từ cấp 8 trở đi. Lượt thứ hai làm số phép tính tăng gấp đôi.
:::

::: hint exr:orth-householder-count
1. Ở bước $k$, khối có $m - k + 1$ hàng và $n - k + 1$ cột. Mỗi cột cần một tích vô hướng với $\mathbf{v}$ và một lần cập nhật, khoảng $4(m - k + 1)$ phép tính. Lấy tổng $4(m - k + 1)(n - k + 1)$ theo $k = 1, \dots, n$, dùng $\sum j \approx n^2/2$ và $\sum j^2 \approx n^3/3$.
2. Bước $j$ của @alg:gram-schmidt tính $j - 1$ tích vô hướng và $j - 1$ lần cập nhật độ dài $m$, khoảng $4m(j - 1)$ phép tính, nên tổng cộng khoảng $2mn^2$.
3. Đếm mỗi phép nhân và mỗi phép cộng là một, bên trong các vòng lặp trong cùng.
:::

::: hint exr:orth-cartan-dieudonne
Dùng quy nạp theo $n$. Với $n = 1$, $Q = \pm 1$, và $-1$ là một phép phản xạ. Với $n > 1$, nếu $Q\mathbf{e}_1 \neq \mathbf{e}_1$, gọi $H$ là phép phản xạ của @prop:orth-householder-target biến $Q\mathbf{e}_1$ thành $\mathbf{e}_1$; nếu không, đặt $H = I$. Khi đó $HQ$ là ma trận trực giao và giữ cố định $\mathbf{e}_1$, nên nó biến $\mathbf{e}_1^{\perp}$ vào chính nó, và $HQ = \begin{bmatrix} 1 & 0 \\ 0 & Q' \end{bmatrix}$ với $Q'$ là ma trận trực giao cỡ $n - 1$. Một phép phản xạ của $\mathbb{R}^{n-1}$ với pháp tuyến $\mathbf{v}'$ là khối của phép phản xạ của $\mathbb{R}^n$ với pháp tuyến $(0, \mathbf{v}')$. Về định thức, mỗi phép phản xạ có $\det H = -1$, theo @prop:orth-householder và một cơ sở gồm $\mathbf{v}$ và các vectơ của $\mathbf{v}^{\perp}$.
:::
