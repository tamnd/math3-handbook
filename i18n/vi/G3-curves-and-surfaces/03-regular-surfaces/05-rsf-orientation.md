---
title: Định hướng
source: content/G3-curves-and-surfaces/03-regular-surfaces/05-rsf-orientation.md
source_hash: "3dee7e30"
translator: agent
reviewed_by: ""
---

Tại mỗi điểm của một mặt chính quy có hai pháp tuyến đơn vị, theo @eq:rsf-unit-normal. Một định hướng là một cách chọn một trong hai pháp tuyến đó thay đổi liên tục dọc theo mặt. Trong N2, một [[surface-orientation|định hướng]] của một mặt là một pháp tuyến đơn vị liên tục tại các điểm trơn của nó (@def:orientation-surface). Ở đây ta định nghĩa nó cho một mặt chính quy, và liên hệ nó với các bản đồ của một tập bản đồ.

## Trường pháp tuyến đơn vị

::: definition def:rsf-unit-normal-field (Trường pháp tuyến đơn vị)
Cho $S$ là một mặt chính quy và $A$ là một tập mở của $S$. Một **trường pháp tuyến đơn vị** trên $A$ là một ánh xạ liên tục $\mathbf{N} \colon A \to \mathbb{R}^3$ sao cho $\mathbf{N}(\mathbf{p})$ là một vectơ đơn vị trực giao với $T_{\mathbf{p}}S$ với mọi $\mathbf{p} \in A$.
:::

::: lean def:rsf-unit-normal-field
:::

::: definition def:rsf-orientable (Mặt định hướng được)
Một mặt chính quy $S$ là **định hướng được** khi có một trường pháp tuyến đơn vị trên toàn bộ $S$. Một cách chọn trường như vậy là một [định hướng]{.idx} của $S$, và một mặt cùng với một định hướng là một [mặt đã định hướng]{.idx}.
:::

::: lean def:rsf-orientable
:::

Mỗi bản đồ $\mathbf{x} \colon U \to S$ cho một trường pháp tuyến đơn vị trên $\mathbf{x}(U)$,
$$ \mathbf{N}_{\mathbf{x}} = \frac{\mathbf{x}_u \times \mathbf{x}_v}{\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert} \circ \mathbf{x}^{-1} , $$ {#eq:rsf-chart-normal}
và trường này trơn, vì $\mathbf{x}^{-1}$ là thu hẹp của ánh xạ trơn $\mathbf{G}$ của @lem:rsf-smooth-inverse. Vậy mỗi mặt định hướng được gần mỗi điểm của nó, và câu hỏi là các pháp tuyến địa phương có khớp với nhau không. Nếu $\mathbf{N}$ là một trường pháp tuyến đơn vị trên $\mathbf{x}(U)$ và $U$ [[path-connected|liên thông đường]] thì hàm $\mathbf{N} \cdot \mathbf{N}_{\mathbf{x}}$ liên tục và chỉ nhận các giá trị $\pm 1$. Theo @prop:path-connected-ivt nó là hằng, nên $\mathbf{N} = \mathbf{N}_{\mathbf{x}}$ hoặc $\mathbf{N} = -\mathbf{N}_{\mathbf{x}}$ trên toàn bộ $\mathbf{x}(U)$. Nói riêng, mỗi trường pháp tuyến đơn vị đều trơn.

::: theorem thm:rsf-orientable-atlas (Định hướng và tập bản đồ)
Một mặt chính quy $S$ định hướng được khi và chỉ khi nó có một tập bản đồ trong đó mỗi phép đổi tham số giữa hai bản đồ có định thức Jacobi dương ở mọi nơi nó được xác định.
:::

::: proof
Giả sử tập bản đồ có tính chất này. Trên $\mathbf{x}(U)$ đặt $\mathbf{N} = \mathbf{N}_{\mathbf{x}}$. Nếu $\mathbf{p}$ cũng nằm trong $\mathbf{y}(V)$ thì @eq:rsf-change-normal cho $\mathbf{y}_{\bar u} \times \mathbf{y}_{\bar v} = \det(D\mathbf{h})\,\mathbf{x}_u \times \mathbf{x}_v$ với $\det(D\mathbf{h}) > 0$, nên $\mathbf{N}_{\mathbf{y}}(\mathbf{p}) = \mathbf{N}_{\mathbf{x}}(\mathbf{p})$. Vậy $\mathbf{N}$ được xác định tốt trên $S$, và nó liên tục, vì gần mỗi điểm nó là pháp tuyến của một bản đồ.

Ngược lại, cho $\mathbf{N}$ là một trường pháp tuyến đơn vị trên $S$. Lấy mọi bản đồ $\mathbf{x} \colon U \to S$ có miền $U$ là một đĩa mở. Chúng phủ $S$, vì thu hẹp của một bản đồ lên một đĩa nhỏ là một bản đồ. Một đĩa liên thông đường, nên $\mathbf{N} = \pm\mathbf{N}_{\mathbf{x}}$ trên $\mathbf{x}(U)$. Nếu dấu là $-$, đổi $\mathbf{x}(u, v)$ thành $\mathbf{x}(v, u)$ trên đĩa phản xạ. Điều này đổi dấu của $\mathbf{x}_u \times \mathbf{x}_v$. Bây giờ $\mathbf{N}_{\mathbf{x}} = \mathbf{N}$ với mọi bản đồ của tập bản đồ, và @eq:rsf-change-normal cho thấy $\det(D\mathbf{h}) > 0$ với mọi phép đổi tham số.
:::

Một mặt có một bản đồ là định hướng được, chẳng hạn một đồ thị. Một mặt có hai bản đồ với phần chung liên thông đường cũng vậy. Định thức Jacobi của phép đổi tham số giữa chúng liên tục và khác $0$, nên nó có một dấu, và việc hoán đổi $u$ và $v$ trong một bản đồ làm nó dương. @ex:rsf-sphere-orientation cho thấy điều này với mặt cầu. Mỗi tập mức cũng định hướng được.

::: proposition prop:rsf-level-orientable (Tập mức định hướng được)
Cho $S = F^{-1}(c)$ với $c$ là một giá trị chính quy của một hàm trơn $F$ trên một tập mở của $\mathbb{R}^3$. Khi đó $\mathbf{N} = \nabla F / \lVert \nabla F \rVert$ là một trường pháp tuyến đơn vị trên $S$, nên $S$ định hướng được.
:::

::: proof
Ánh xạ $\mathbf{N}$ liên tục, vì $\nabla F$ liên tục và không triệt tiêu trên $S$. Theo @cor:rsf-level-tangent, $\mathbf{N}(\mathbf{p})$ trực giao với $T_{\mathbf{p}}S$.
:::

::: lean prop:rsf-level-orientable
:::

::: example ex:rsf-sphere-orientation (Hai định hướng của mặt cầu)
Với $F = x^2 + y^2 + z^2$, trường của @prop:rsf-level-orientable là $\mathbf{N}(\mathbf{p}) = \mathbf{p}$, [pháp tuyến hướng ra ngoài]{.idx}. Bản đồ chiếu nổi từ cực bắc, @eq:rsf-stereo-inverse, có pháp tuyến bản đồ $-\mathbf{p}$, còn bản đồ từ cực nam có $+\mathbf{p}$. Tập bản đồ gồm hai bản đồ này không có tính chất của @thm:rsf-orientable-atlas. Phép đổi tham số $\mathbf{h}(\bar u, \bar v) = (\bar u, \bar v)/(\bar u^2 + \bar v^2)$ của nó là một phép nghịch đảo qua đường tròn đơn vị, và định thức Jacobi của nó là $-1/(\bar u^2 + \bar v^2)^2 < 0$. Nếu ta đổi $\bar v$ thành $-\bar v$ trong bản đồ thứ hai thì định thức trở thành dương.
:::

## Dải Möbius

Cho $\mathbf{r}$ là ánh xạ của @eq:surf-mobius, xác định với mọi $u$ thực và với $|v| < \tfrac{1}{2}$, và cho $M$ là ảnh của nó, [[mobius-band|dải Möbius]] mở không có biên. @fig:rsf-orientation so sánh nó với mặt cầu. Ánh xạ thỏa mãn $\mathbf{r}(u + 2\pi, v) = \mathbf{r}(u, -v)$. Các thu hẹp của nó
$$ \mathbf{x} = \mathbf{r}\big|_{(0, 2\pi) \times (-\frac12, \frac12)} , \qquad \mathbf{y} = \mathbf{r}\big|_{(-\pi, \pi) \times (-\frac12, \frac12)} $$
là đơn ánh và chính quy, và chúng là các bản đồ của $M$. Cùng nhau chúng phủ $M$.

Phần chung $\mathbf{x}(U) \cap \mathbf{y}(V)$ có hai mảnh. Trên mảnh nơi $0 < u < \pi$, phép đổi tham số là ánh xạ đồng nhất, với định thức $+1$. Trên mảnh nơi $\pi < u < 2\pi$ trong bản đồ $\mathbf{x}$, một điểm $\mathbf{r}(u, v)$ là $\mathbf{r}(u - 2\pi, -v)$ trong bản đồ $\mathbf{y}$. Vậy phép đổi là $(u, v) \mapsto (u - 2\pi, -v)$, với định thức $-1$. Nếu ta đổi dấu của $v$ trong một bản đồ thì hai định thức đổi chỗ cho nhau, và vấn đề vẫn còn. Đây là dấu của @eq:rsf-change-normal mà @prop:mobius-not-orientable đã tìm thấy dọc theo đường tròn giữa. Mệnh đề đó cho thấy $M$ không có trường pháp tuyến đơn vị nào, nên theo @thm:rsf-orientable-atlas, không tập bản đồ nào của $M$ làm tốt hơn được.

::: figure fig:rsf-orientation {fig=g3-rsf-orientation width=1.0}
Bên trái: trường pháp tuyến đơn vị hướng ra ngoài trên mặt cầu. Bên phải: dải Möbius và pháp tuyến bản đồ dọc theo đường tròn giữa của nó. Sau một vòng, pháp tuyến trở về điểm xuất phát với hướng ngược lại.
:::

Dải Möbius mở không phải là một tập đóng của $\mathbb{R}^3$, và nó không compact. Điều này là cần thiết. Mỗi mặt chính quy compact trong $\mathbb{R}^3$ đều định hướng được [@samelson1969]. Vậy một mặt compact không định hướng được, như mặt phẳng xạ ảnh hay chai Klein, không phải là một mặt chính quy trong $\mathbb{R}^3$. Nó có thể được dìm vào $\mathbb{R}^3$, nhưng khi đó nó tự cắt chính nó.

::: check chk:rsf-orientation
1. Cho một trường pháp tuyến đơn vị trên mặt trụ $x^2 + y^2 = 1$.
2. Chứng tỏ rằng bản đồ $\mathbf{x}(u, v) = (u, v, f(u, v))$ cho pháp tuyến hướng lên trên.
3. Vì sao chứng minh của @thm:rsf-orientable-atlas dùng các bản đồ trên đĩa, mà không dùng trên mọi tập mở?
:::
