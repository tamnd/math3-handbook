---
title: Các quy tắc của tích vô hướng
source: content/S23-vectors-and-complex-numbers/03-dot-product/02-rules.md
source_hash: "a8d07f00"
translator: agent
reviewed_by: ""
---

Ta tính toán với tổng và bội theo các quy tắc của Chương 1. Tích vô hướng có những quy tắc riêng. Phần lớn trông giống các quy tắc của phép nhân các số, nhưng không phải tất cả.

::: proposition prop:dot-rules (Các quy tắc của tích vô hướng)
Cho $\mathbf{u}$, $\mathbf{v}$ và $\mathbf{w}$ là các vectơ và $t$ là một số. Khi đó

(a) $\mathbf{u} \cdot \mathbf{v} = \mathbf{v} \cdot \mathbf{u}$;

(b) $\mathbf{u} \cdot (\mathbf{v} + \mathbf{w}) = \mathbf{u} \cdot \mathbf{v} + \mathbf{u} \cdot \mathbf{w}$;

(c) $(t\mathbf{u}) \cdot \mathbf{v} = t(\mathbf{u} \cdot \mathbf{v}) = \mathbf{u} \cdot (t\mathbf{v})$;

(d) $\mathbf{v} \cdot \mathbf{v} \ge 0$, và $\mathbf{v} \cdot \mathbf{v} = 0$ chỉ khi $\mathbf{v} = \mathbf{0}$.
:::

::: proof
Mỗi quy tắc suy ra từ @eq:dot-coordinates và một quy tắc của các số. Với (a), $u_1 v_1 + u_2 v_2 = v_1 u_1 + v_2 u_2$. Với (b),
$$ u_1(v_1 + w_1) + u_2(v_2 + w_2) = (u_1 v_1 + u_2 v_2) + (u_1 w_1 + u_2 w_2). $$
Với (c), $(t u_1) v_1 + (t u_2) v_2 = t(u_1 v_1 + u_2 v_2)$, và tương tự với $u_1 (t v_1) + u_2 (t v_2)$. Với (d), $v_1^2 + v_2^2$ là tổng của hai bình phương. Tổng này bằng 0 chỉ khi $v_1 = 0$ và $v_2 = 0$.
:::

::: lean prop:dot-rules
:::

Nhờ (a) và (b), tích vô hướng của hai tổng được khai triển như tích của hai dấu ngoặc chứa các số. Mỗi số hạng của ngoặc thứ nhất nhân với mỗi số hạng của ngoặc thứ hai.

::: example ex:dot-expand
Với mọi vectơ $\mathbf{u}$ và $\mathbf{v}$:
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 = (\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} + \mathbf{v}) = \mathbf{u} \cdot \mathbf{u} + \mathbf{u} \cdot \mathbf{v} + \mathbf{v} \cdot \mathbf{u} + \mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert^2 + 2\,\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2. $$ {#eq:dot-square-sum}
Tương tự,
$$ \lVert \mathbf{u} - \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 - 2\,\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2, \qquad (\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v}) = \lVert \mathbf{u} \rVert^2 - \lVert \mathbf{v} \rVert^2. $$ {#eq:dot-square-difference}
Đây chính là các hằng đẳng thức $(a + b)^2$, $(a - b)^2$ và $(a + b)(a - b)$ của đại số, với tích vô hướng thay cho tích của các số.
:::

Các đẳng thức này cho ta những tính chất hình học mà không cần vẽ góc. Sau đây là một tính chất của hình bình hành.

::: example ex:dot-diagonals
Trong một hình bình hành có hai cạnh là $\mathbf{u}$ và $\mathbf{v}$, hai đường chéo là $\mathbf{u} + \mathbf{v}$ và $\mathbf{u} - \mathbf{v}$ (@fig:dot-diagonals). Cộng hai đẳng thức đầu tiên:
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 + \lVert \mathbf{u} - \mathbf{v} \rVert^2 = 2\lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{v} \rVert^2. $$
Vậy tổng bình phương hai đường chéo bằng tổng bình phương bốn cạnh. Với hình chữ nhật có các cạnh 3 và 4, cả hai đường chéo đều bằng 5, và $25 + 25 = 2 \cdot 9 + 2 \cdot 16$.
:::

::: figure fig:dot-diagonals {fig=s23-dot-diagonals width=0.6}
Một hình bình hành có hai cạnh $\mathbf{u} = (4, 1)$ và $\mathbf{v} = (1, 3)$. Hai đường chéo của nó là $\mathbf{u} + \mathbf{v} = (5, 4)$ và $\mathbf{u} - \mathbf{v} = (3, -2)$, và $41 + 13 = 2 \cdot 17 + 2 \cdot 10$.
:::

## Những quy tắc không còn đúng

Hai quy tắc của các số không có bản sao cho tích vô hướng.

Với các số, $ab = ac$ và $a \ne 0$ cho ta $b = c$. Với vectơ, điều này sai. Cho $\mathbf{u} = (2, 1)$, $\mathbf{v} = (3, 0)$ và $\mathbf{w} = (1, 4)$. Khi đó $\mathbf{u} \cdot \mathbf{v} = 6$ và $\mathbf{u} \cdot \mathbf{w} = 2 + 4 = 6$, nhưng $\mathbf{v} \ne \mathbf{w}$. @fig:dot-no-cancel cho thấy lý do: tích vô hướng với $\mathbf{u}$ chỉ đo xem một vectơ đi được bao xa theo hướng của $\mathbf{u}$. Mục 4 làm cho điều này chính xác.

::: figure fig:dot-no-cancel {fig=s23-dot-no-cancel width=0.55}
Hai vectơ $\mathbf{v} = (3, 0)$ và $\mathbf{w} = (1, 4)$ có cùng tích vô hướng 6 với $\mathbf{u} = (2, 1)$. Các mũi tên của chúng vẽ từ $O$ có điểm cuối trên cùng một đường thẳng vuông góc với $\mathbf{u}$. Mọi vectơ có điểm cuối trên đường thẳng này đều có tích vô hướng 6 với $\mathbf{u}$.
:::

::: pitfall pit:dot-no-cancel (Không được giản ước trong tích vô hướng)
Từ $\mathbf{u} \cdot \mathbf{v} = \mathbf{u} \cdot \mathbf{w}$, bạn không được kết luận $\mathbf{v} = \mathbf{w}$, kể cả khi $\mathbf{u} \ne \mathbf{0}$. Bạn chỉ được kết luận $\mathbf{u} \cdot (\mathbf{v} - \mathbf{w}) = 0$, theo quy tắc (b). Cũng không có phép chia cho một vectơ: từ $\mathbf{u} \cdot \mathbf{v} = 6$ không suy ra được $\mathbf{v} = 6 / \mathbf{u}$.
:::

Quy tắc thứ hai không còn đúng là luật $(ab)c = a(bc)$. Với vectơ, $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{w}$ là một bội của $\mathbf{w}$, còn $\mathbf{u}\,(\mathbf{v} \cdot \mathbf{w})$ là một bội của $\mathbf{u}$. Nói chung đây là hai vectơ khác nhau. Với $\mathbf{u} = \mathbf{e}_1$, $\mathbf{v} = \mathbf{e}_1$ và $\mathbf{w} = \mathbf{e}_2$, vectơ thứ nhất là $\mathbf{e}_2$ còn vectơ thứ hai là $\mathbf{0}$.

::: check chk:dot-rules
1. Cho $\lVert \mathbf{u} \rVert = 2$, $\lVert \mathbf{v} \rVert = 5$ và $\mathbf{u} \cdot \mathbf{v} = 3$. Tính $\lVert \mathbf{u} + \mathbf{v} \rVert^2$ và $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v})$.
2. Khai triển $(2\mathbf{u} - \mathbf{v}) \cdot \mathbf{w}$.
3. Tìm một vectơ $\mathbf{w} \ne (0, 5)$ sao cho $(1, 1) \cdot \mathbf{w} = (1, 1) \cdot (0, 5)$.
:::
