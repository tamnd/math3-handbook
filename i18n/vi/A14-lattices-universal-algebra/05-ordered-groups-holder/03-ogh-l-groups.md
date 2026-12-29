---
title: "Nhóm sắp thứ tự dàn"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/03-ogh-l-groups.md
source_hash: "dc53ca4e"
translator: agent
reviewed_by: ""
---

::: definition def:ogh-l-group (Nhóm sắp thứ tự dàn) {lean="none: Mathlib states this with Lattice, MulLeftMono and MulRightMono at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Một **nhóm sắp thứ tự dàn**, hay **nhóm-l**, là một nhóm sắp thứ tự bộ phận có thứ tự là một thứ tự dàn. Như vậy hai phần tử bất kỳ $x, y$ có một cận trên nhỏ nhất $x \vee y$ và một cận dưới lớn nhất $x \wedge y$.
:::

Mỗi nhóm sắp thứ tự là một nhóm-l, với $x \vee y = \max(x, y)$ và $x \wedge y = \min(x, y)$. Nhóm $\mathbb{Z}^n$ với thứ tự theo tọa độ là một nhóm-l, và $C(X)$ cũng vậy, với giá trị lớn nhất và giá trị nhỏ nhất lấy tại từng điểm.

Trong một nhóm sắp thứ tự bộ phận, các ánh xạ $x \mapsto cx$ và $x \mapsto xc$ là các song ánh bảo toàn thứ tự, và các ánh xạ ngược $x \mapsto c^{-1} x$ và $x \mapsto x c^{-1}$ của chúng cũng vậy. Vì thế chúng bảo toàn các cận trên nhỏ nhất và các cận dưới lớn nhất. Trong một nhóm-l, điều này cho
$$ c (x \vee y) = cx \vee cy , \qquad (x \vee y) c = xc \vee yc , $$ {#eq:ogh-translate}
và các quy tắc giống như vậy cho $\wedge$.

::: theorem thm:ogh-l-group-distributive (Các nhóm-l là phân phối) {lean="none: Mathlib has inf_mul_sup and CommGroup.toDistribLattice for abelian groups at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $G$ là một nhóm-l và $x, y \in G$.

1. $x \wedge y = x (x \vee y)^{-1} y$.
2. Dàn $(G, \vee, \wedge)$ là dàn phân phối.
:::

::: proof
(1) Đặt $m = x \vee y$. Từ $y \le m$ ta được $m^{-1} y \le 1$, nên $x m^{-1} y \le x$. Từ $x \le m$ ta được $x m^{-1} \le 1$, nên $x m^{-1} y \le y$. Vậy $x m^{-1} y$ là một cận dưới của $x$ và $y$.

Cho $z \le x$ và $z \le y$. Từ $z \le y$ ta được $1 \le y z^{-1}$, nên $x \le y z^{-1} x$. Từ $z \le x$ ta được $1 \le z^{-1} x$, nên $y \le y z^{-1} x$. Do đó $m \le y z^{-1} x$. Nhân ở bên trái với $m^{-1}$, rồi nhân ở bên phải với $x^{-1} z$: điều này cho $x^{-1} z \le m^{-1} y$. Nhân ở bên trái với $x$: $z \le x m^{-1} y$. Vậy $x m^{-1} y$ là cận dưới lớn nhất.

(2) Ta dùng @prop:mdi-cancellation. Theo (1), mỗi $y$ thỏa mãn
$$ y = (x \vee y) \, x^{-1} \, (x \wedge y) . $$ {#eq:ogh-recover}
Cho $x \wedge y = x \wedge z$ và $x \vee y = x \vee z$. Khi đó @eq:ogh-recover cho $y$ và cho $z$ có cùng một vế phải, nên $y = z$. Do đó dàn này là dàn phân phối.
:::

::: example ex:ogh-functions (Các hàm liên tục)
Trong $C([0, 1])$, đồng nhất thức (1) có dạng $x \wedge y = x - (x \vee y) + y$. Tại mỗi điểm, nó nói rằng $\min(a, b) = a + b - \max(a, b)$ với các số thực $a$ và $b$. Lấy $x(t) = t$ và $y(t) = 1 - t$. Khi đó $(x \vee y)(t) = \max(t, 1 - t)$, và tại $t = 1/4$ vế phải là $1/4 - 3/4 + 3/4 = 1/4 = \min(1/4, 3/4)$. Trong $\mathbb{Z}^2$ với thứ tự theo tọa độ, @fig:ogh-l-group cho thấy đồng nhất thức này với $x = (1, 3)$ và $y = (4, 1)$.
:::

::: figure fig:ogh-l-group {fig=a14-ogh-l-group width=0.6}
Trong $\mathbb{Z}^2$ với thứ tự theo tọa độ, $x = (1, 3)$ và $y = (4, 1)$ cho $x \vee y = (4, 3)$ và $x \wedge y = (1, 1)$. Bốn điểm này là các đỉnh của một hình chữ nhật, và $x - (x \vee y) + y = (1, 1)$.
:::

::: example ex:ogh-increasing (Các song ánh tăng của ℝ)
Cho $A$ là tập các song ánh tăng ngặt $\mathbb{R} \to \mathbb{R}$, với $(fg)(t) = f(g(t))$. Ánh xạ ngược của một ánh xạ như thế cũng tăng ngặt, nên $A$ là một nhóm. Đặt $f \le g$ khi $f(t) \le g(t)$ với mọi $t \in \mathbb{R}$. Cho $f \le g$ và $h \in A$. Khi đó $f(h(t)) \le g(h(t))$ và $h(f(t)) \le h(g(t))$ với mỗi $t$, nên $fh \le gh$ và $hf \le hg$. Vậy $A$ là một nhóm sắp thứ tự bộ phận.

Cho $u(t) = \max(f(t), g(t))$. Khi đó $u$ tăng ngặt. Nó cũng là toàn ánh. Với $y \in \mathbb{R}$, cho $s$ là số nhỏ hơn trong hai số $f^{-1}(y)$ và $g^{-1}(y)$, chẳng hạn $s = f^{-1}(y)$. Khi đó $g(s) \le g(g^{-1}(y)) = y = f(s)$, nên $u(s) = y$. Do đó $u \in A$. Mỗi $h \in A$ thỏa mãn $f \le h$ và $g \le h$ đều có $u(t) \le h(t)$ với mọi $t$, nên $u = f \vee g$. Cũng như vậy, giá trị nhỏ nhất theo từng điểm là $f \wedge g$, và $A$ là một nhóm-l.

Nhóm $A$ không abel. Với $f(t) = t + 1$ và $g(t) = 2t$, ta được $(fg)(t) = 2t + 1$ và $(gf)(t) = 2t + 2$. Ở đây $(f \vee g)(t)$ bằng $t + 1$ khi $t \le 1$ và bằng $2t$ khi $t \ge 1$. Ta kiểm tra phần (1) của @thm:ogh-l-group-distributive, phần này nói rằng $f (f \vee g)^{-1} g = f \wedge g$. Tại $t = 3$ ta có $g(3) = 6$, ánh xạ $f \vee g$ nhận giá trị $6$ tại $3$, và $f(3) = 4 = \min(4, 6)$. Tại $t = 0$ ta có $g(0) = 0$, ánh xạ $f \vee g$ nhận giá trị $0$ tại $-1$, và $f(-1) = 0 = \min(1, 0)$.
:::

::: proposition prop:ogh-torsion-free (Không có phần tử có cấp hữu hạn) {lean="none: for linearly ordered groups Mathlib gives IsMulTorsionFree through HasUniqueRoots at commit fc4f59e577f; this book found no form for l-groups; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $G$ là một nhóm-l, $a \in G$ và $n \ge 1$ thỏa mãn $a^n = 1$. Khi đó $a = 1$.
:::

::: proof
Cho $c = 1 \vee a \vee a^2 \vee \dots \vee a^{n-1}$. Theo @eq:ogh-translate và bằng quy nạp theo số phần tử của phép hợp,
$$ a c = a \vee a^2 \vee \dots \vee a^{n} = a \vee \dots \vee a^{n-1} \vee 1 = c . $$ {#eq:ogh-shift}
Nhân ở bên phải với $c^{-1}$: $a = 1$.
:::

Lập luận này nằm trong mục đầu tiên của bài báo năm 1913 của Levi, bằng ngôn ngữ của các ước chung lớn nhất [@levi1913, Section 1, p. 226]. Mỗi nhóm sắp thứ tự là một nhóm-l, nên một nhóm sắp thứ tự cũng không có phần tử có cấp hữu hạn nào khác $1$.

Với $g$ trong một nhóm-l, phần dương và phần âm của $g$ là
$$ g^+ = g \vee 1 , \qquad g^- = g^{-1} \vee 1 . $$ {#eq:ogh-parts}
Trong $C(X)$, chúng là $f^+ = \max(f, 0)$ và $f^- = \max(-f, 0)$, và $f = f^+ - f^-$. @exr:ogh-parts chứng minh dạng tổng quát $g = g^+ (g^-)^{-1}$.

::: check chk:ogh-l-groups

1. Trong $\mathbb{Z}^2$ với thứ tự theo tọa độ, hãy tính $u^+$ và $u^-$ với $u = (2, -3)$.
2. Chứng tỏ rằng thứ tự bộ phận duy nhất trên $\mathbb{Z}/3\mathbb{Z}$ được phép cộng bảo toàn là quan hệ bằng nhau. Vì sao điều này phù hợp với @prop:ogh-torsion-free?
:::
