---
title: Các phép phản xạ sinh ra mọi phép đẳng cự
source: content/G2-classical-geometry/02-plane-isometries/02-ipl-reflections.md
source_hash: "db8cff9b"
translator: agent
reviewed_by: ""
---

Cho $\ell$ là một đường thẳng, $P$ là một điểm của $\ell$ và $\mathbf{n}$ là một vectơ đơn vị vuông góc với $\ell$. Số $(x - P) \cdot \mathbf{n}$ là khoảng cách có dấu từ điểm $x$ đến $\ell$. Nó không phụ thuộc vào cách chọn $P$ trên $\ell$.

::: definition def:ipl-reflection (Phép phản xạ)
**Phép phản xạ của mặt phẳng** qua đường thẳng $\ell$ là ánh xạ
$$\sigma_\ell(x) = x - 2 \big( (x - P) \cdot \mathbf{n} \big) \mathbf{n}.$$
Ta gọi $\ell$ là [gương]{.idx} của nó.
:::

::: lean def:ipl-reflection
:::

Điểm $\sigma_\ell(x)$ nằm ở phía bên kia của $\ell$, cùng khoảng cách, trên đường vuông góc hạ từ $x$ xuống $\ell$. Với trục $x$, với $P = O$ và $\mathbf{n} = (0, 1)$, phép phản xạ là $(x, y) \mapsto (x, -y)$.

::: proposition prop:ipl-reflection-facts (Các sự kiện về phép phản xạ)
Cho $\ell$ là một đường thẳng.

1. $\sigma_\ell$ là một phép đẳng cự, và các điểm bất động của nó là các điểm của $\ell$.
2. $\sigma_\ell \sigma_\ell$ là ánh xạ đồng nhất, nên $\sigma_\ell$ là một song ánh và là nghịch đảo của chính nó.
3. Nếu $P \ne Q$ và $m$ là đường trung trực của $PQ$ thì $\sigma_m$ hoán đổi $P$ và $Q$.
:::

::: proof
(1) Với hai điểm $x$ và $y$, $\sigma_\ell(x) - \sigma_\ell(y) = u - 2 (u \cdot \mathbf{n}) \mathbf{n}$ với $u = x - y$. Đây là phép phản xạ Householder của A1 áp dụng cho $u$, và
$$\lVert u - 2 (u \cdot \mathbf{n}) \mathbf{n} \rVert^2 = \lVert u \rVert^2 - 4 (u \cdot \mathbf{n})^2 + 4 (u \cdot \mathbf{n})^2 = \lVert u \rVert^2.$$
Điểm $x$ bất động khi và chỉ khi $(x - P) \cdot \mathbf{n} = 0$, tức là khi $x$ nằm trên $\ell$.

(2) Điểm $y = \sigma_\ell(x)$ có $(y - P) \cdot \mathbf{n} = -(x - P) \cdot \mathbf{n}$, nên $\sigma_\ell(y) = y + 2 \big( (x - P) \cdot \mathbf{n} \big) \mathbf{n} = x$.

(3) Lấy trung điểm $M$ của $PQ$ làm điểm của $m$, và $\mathbf{n} = (Q - P) / \lVert Q - P \rVert$. Khi đó $(P - M) \cdot \mathbf{n} = -\lVert Q - P \rVert / 2$, nên $\sigma_m(P) = P + (Q - P) = Q$. Theo (2), $\sigma_m(Q) = P$.
:::

::: lean prop:ipl-reflection-facts
:::

Các phép phản xạ là những viên gạch xây nên mọi phép đẳng cự. Ta viết một tích các ánh xạ từ phải sang trái: $\sigma_m \sigma_\ell$ áp dụng $\sigma_\ell$ trước.

::: theorem thm:ipl-three-reflections (Định lý ba phép phản xạ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi phép đẳng cự của mặt phẳng là một tích của nhiều nhất ba phép phản xạ. Đặc biệt, mỗi phép đẳng cự là một song ánh, và nghịch đảo của nó là một phép đẳng cự.
:::

::: proof
Cho $f$ là một phép đẳng cự, và cố định ba điểm $A$, $B$, $C$ không nằm trên một đường thẳng. Ta dựng các phép phản xạ $r_1$, $r_2$, $r_3$, mỗi phép có thể là ánh xạ đồng nhất, sao cho $g = r_3 r_2 r_1 f$ giữ nguyên $A$, $B$ và $C$.

Bước 1. Nếu $f(A) = A$, cho $r_1 = \mathrm{id}$. Nếu không, cho $r_1$ là phép phản xạ qua đường trung trực của $f(A)$ và $A$. Trong cả hai trường hợp, $g_1 = r_1 f$ giữ nguyên $A$, theo @prop:ipl-reflection-facts (3).

Bước 2. Nếu $g_1(B) = B$, cho $r_2 = \mathrm{id}$. Nếu không, cho $r_2$ là phép phản xạ qua đường trung trực $m$ của $g_1(B)$ và $B$. Vì $g_1$ giữ nguyên $A$, $|A g_1(B)| = |AB|$, nên $A$ nằm trên $m$ theo @lem:ipl-bisector. Khi đó $g_2 = r_2 g_1$ giữ nguyên $A$ và $B$.

Bước 3. Nếu $g_2(C) = C$, cho $r_3 = \mathrm{id}$. Nếu không, cho $r_3$ là phép phản xạ qua đường trung trực $n$ của $g_2(C)$ và $C$. Vì $g_2$ giữ nguyên $A$ và $B$, cả hai điểm nằm trên $n$, nên $r_3$ giữ nguyên chúng. Khi đó $g = r_3 g_2$ giữ nguyên $A$, $B$ và $C$.

Theo @thm:ipl-three-point, $g$ là ánh xạ đồng nhất. Nhân bên trái $r_3 r_2 r_1 f = \mathrm{id}$ lần lượt với $r_3$, rồi $r_2$, rồi $r_1$, và dùng $r_i r_i = \mathrm{id}$. Ta được $f = r_1 r_2 r_3$. Một tích các song ánh là một song ánh, và $f^{-1} = r_3 r_2 r_1$ là một phép đẳng cự.
:::

@fig:ipl-three-reflections đi theo chứng minh cho một tam giác $ABC$ và một tam giác bằng nó $A'B'C'$ có hướng ngược lại. Có một phép đẳng cự với $A \mapsto A'$, $B \mapsto B'$ và $C \mapsto C'$, nhờ cùng ba bước đó chạy từ $ABC$ đến $A'B'C'$.

::: figure fig:ipl-three-reflections {fig=g2-ipl-three-reflections width=1}
Ba phép phản xạ dời tam giác $ABC$ lên tam giác bằng nó $A'B'C'$. Gương thứ nhất $m_1$ là đường trung trực của $AA'$. Gương thứ hai $m_2$ đi qua $A'$ và dời ảnh của $B$ đến $B'$. Gương thứ ba $m_3$ là đường thẳng $A'B'$, và nó dời ảnh của $C$ đến $C'$.
:::

::: corollary cor:ipl-triangles (Các tam giác bằng nhau) {lean="none: chứng minh cần định lý ba phép phản xạ, mà thư viện này chưa phát biểu"}
Cho $ABC$ và $A'B'C'$ là các tam giác với $|AB| = |A'B'|$, $|BC| = |B'C'|$ và $|CA| = |C'A'|$. Khi đó có đúng một phép đẳng cự $f$ với $f(A) = A'$, $f(B) = B'$ và $f(C) = C'$.
:::

::: proof
Chạy các bước của chứng minh của @thm:ipl-three-reflections với $A'$, $B'$, $C'$ thay cho $f(A)$, $f(B)$, $f(C)$. Bước 2 cần $|A'B'| = |AB|$, và bước 3 cần rằng $C$ và điểm $C'$ đã được dời có cùng khoảng cách đến $A$ và đến $B$. Dữ kiện cho cả hai điều đó. Tích của các phép phản xạ biến $A'$, $B'$, $C'$ thành $A$, $B$, $C$, và nghịch đảo của nó là $f$. Nó là phép duy nhất theo @thm:ipl-three-point.
:::

Vậy trường hợp c.c.c của hình học phổ thông, và của Chương 1, có một nghĩa thứ hai. Hai tam giác có các cạnh bằng nhau thì bằng nhau theo nghĩa có một phép đẳng cự biến tam giác này thành tam giác kia.

::: check chk:ipl-reflections
1. Viết phép phản xạ qua đường thẳng $y = 1$ dưới dạng một công thức $(x, y) \mapsto (\ldots, \ldots)$.
2. Tìm gương của phép phản xạ biến $(0, 0)$ thành $(2, 2)$.
3. Trong chứng minh của @thm:ipl-three-reflections, vì sao gương thứ hai đi qua $A$?
:::
