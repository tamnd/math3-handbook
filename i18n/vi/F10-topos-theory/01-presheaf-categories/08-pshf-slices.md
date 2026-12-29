---
title: "Những thế giới bên trong một thế giới"
source: content/F10-topos-theory/01-presheaf-categories/08-pshf-slices.md
source_hash: "8ec90db5"
translator: agent
reviewed_by: ""
---

Một tập $X$ cùng một ánh xạ $p \colon X \to I$ cũng chính là một họ các tập đánh chỉ số bởi $I$: đó là các thớ $X_i = p^{-1}(i)$. Một ánh xạ từ $X$ vào $X'$ trên $I$ là một họ các ánh xạ $X_i \to X'_i$. Vậy phạm trù lát cắt $\mathsf{Set}/I$ tương đương với phạm trù các họ $(X_i)_{i \in I}$, tức là phạm trù các tiền bó trên $I$ xem như một phạm trù rời rạc. Mục này chỉ ra rằng điều tương tự đúng với các tiền bó. Các tiền bó trên một tiền bó cố định $P$ lại là một thế giới các tập biến thiên.

## Phạm trù các phần tử

F6 định nghĩa phạm trù các phần tử $\operatorname{el}(P)$ (@def:yon-elements). Theo ký hiệu của ta, các vật của nó là các cặp $(c, x)$ với $x \in P(c)$, và một mũi tên $f \colon (d, y) \to (c, x)$ là một mũi tên $f \colon d \to c$ với $x \cdot f = y$. Tập $I$ ở trên là trường hợp của phạm trù có một vật và không có mũi tên nào khác.

::: theorem thm:pshf-slice (Phạm trù lát cắt là phạm trù các tiền bó) {lean="none: Mathlib có phép tương đương này cho các tiền bó nhận giá trị trong Type dưới tên CategoryTheory.overEquivPresheafCostructuredArrow, và chương này không có liên kết với Lean"}
Cho $P$ là một tiền bó trên một phạm trù nhỏ $\mathcal{C}$. Khi đó phạm trù lát cắt $\mathsf{PSh}(\mathcal{C})/P$ tương đương với $\mathsf{PSh}(\operatorname{el}(P))$. Phép tương đương đưa $p \colon X \to P$ tới tiền bó các thớ
$$ F(c, x) = \{ z \in X(c) : p_c(z) = x \} . $$
:::

::: proof
Với $f \colon (d, x \cdot f) \to (c, x)$ và $z \in F(c, x)$ ta có $p_d(z \cdot f) = p_c(z) \cdot f = x \cdot f$. Vậy $z \mapsto z \cdot f$ đưa $F(c, x)$ vào $F(d, x \cdot f)$, và $F$ là một tiền bó trên $\operatorname{el}(P)$. Một ánh xạ $u \colon X \to X'$ trên $P$ có $p' u = p$, nên $u_c$ đưa mỗi thớ của $p$ vào thớ của $p'$ trên cùng phần tử. Điều này làm cho $\Phi(X, p) = F$ là một hàm tử.

Theo chiều ngược lại, cho $F$ là một tiền bó trên $\operatorname{el}(P)$. Đặt
$$ X(c) = \{ (x, z) : x \in P(c), \ z \in F(c, x) \} , \qquad (x, z) \cdot f = (x \cdot f, z \cdot f) , $$
trong đó $z \cdot f$ là phép hạn chế trong $F$ theo $f \colon (d, x \cdot f) \to (c, x)$. Các quy tắc của phép hạn chế đúng trong $X$ vì chúng đúng trong $P$ và trong $F$. Ánh xạ $p(x, z) = x$ là một ánh xạ trên $P$. Một ánh xạ $v \colon F \to F'$ cho $(x, z) \mapsto (x, v(z))$. Đây là một hàm tử $\Psi$.

Các thớ của $\Psi F$ là các tập $\{x\} \times F(c, x)$, nên $\Phi \Psi F \cong F$ qua $(x, z) \mapsto z$. Theo chiều ngược lại, $z \mapsto (p_c(z), z)$ là một song ánh từ $X(c)$ lên $(\Psi \Phi X)(c)$ giao hoán với phép hạn chế và với các ánh xạ vào $P$. Cả hai đẳng cấu đều tự nhiên, vì mỗi đẳng cấu chỉ đổi tên các phần tử. Vậy $\Phi$ và $\Psi$ tạo thành một phép tương đương (@def:eqv-equivalence).
:::

Vậy mỗi phép dựng của các mục trước cũng tồn tại trên $P$. Chẳng hạn, phạm trù lát cắt $\mathsf{PSh}(\mathcal{C})/P$ có một vật các giá trị chân lý, đó là tiền bó các sàng trên $\operatorname{el}(P)$. Chương 5 chỉ ra rằng đây là một sự kiện chung về các topos, với một chứng minh không dùng các tiền bó.

## Đồ thị có cạnh tô màu

::: example ex:pshf-colored (Các đồ thị trên một đồ thị có hai khuyên)
Cho $B$ là đồ thị có một đỉnh $\ast$ và hai khuyên $p$ và $q$. Phạm trù $\operatorname{el}(B)$ có ba vật: $(V, \ast)$, $(E, p)$ và $(E, q)$. Vì $p \cdot s = p \cdot t = \ast$, các mũi tên $s$ và $t$ cho hai mũi tên từ $(V, \ast)$ tới $(E, p)$, và tương tự cho hai mũi tên tới $(E, q)$. Một tiền bó trên $\operatorname{el}(B)$ là một tập các đỉnh và hai tập các cạnh, mỗi cạnh có một nguồn và một đích. Vậy nó là một đồ thị mà các cạnh có hai màu. Một ánh xạ đồ thị $X \to B$ cho cùng một thứ như vậy. Nó tô mỗi cạnh của $X$ bằng $p$ hoặc $q$, không có điều kiện nào trên các đỉnh. @fig:pshf-elements cho thấy $B$, phạm trù $\operatorname{el}(B)$ và một đồ thị trên $B$.
:::

::: figure fig:pshf-elements {fig=f10-pshf-elements width=0.95}
(a) Đồ thị $B$ có một đỉnh và hai khuyên $p$ (nét liền) và $q$ (nét đứt). (b) Phạm trù các phần tử của nó, có ba vật và bốn mũi tên ngoài các mũi tên đồng nhất. (c) Một đồ thị $X$ trên $B$, được vẽ như một đồ thị có hai loại cạnh. Chương trình dựng $\operatorname{el}(B)$ từ $B$ và kiểm tra rằng ánh xạ $X \to B$ là một ánh xạ đồ thị.
:::

Tương tự, một đồ thị trên đồ thị có một đỉnh và $k$ khuyên là một đồ thị có $k$ màu cạnh. Một đồ thị trên $\mathsf{y}(E)$ có hai loại đỉnh, và mỗi cạnh đi từ loại thứ nhất tới loại thứ hai. Đây là một đồ thị hai phía với mọi cạnh cùng một hướng.

::: check chk:pshf-slices
1. Hãy mô tả $\operatorname{el}(1)$ với tiền bó cuối $1$, và phép tương đương của @thm:pshf-slice trong trường hợp này.
2. Cho $G$ là một nhóm và cho $P = \mathsf{y}(\ast)$. Hãy chỉ ra rằng $\operatorname{el}(P)$ có đúng một mũi tên giữa hai vật bất kỳ. Các $G$-tập trên $G$ là gì?
3. Hãy mô tả các đồ thị trên đồ thị có hai đỉnh và, theo mỗi hướng, một cạnh nối chúng.
:::
