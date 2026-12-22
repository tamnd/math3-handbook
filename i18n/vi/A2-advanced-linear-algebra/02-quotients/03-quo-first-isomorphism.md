---
title: Định lý đẳng cấu thứ nhất
source: content/A2-advanced-linear-algebra/02-quotients/03-quo-first-isomorphism.md
source_hash: "d1a7487a"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính bằng không trên $W$ không thể phân biệt hai vectơ của cùng một lớp kề của $W$. Vậy nó cho một ánh xạ trên $V/W$. Mục này làm cho điều đó trở nên chính xác và dùng nó để chứng minh rằng mọi ảnh đều là một không gian thương.

## Ánh xạ đi ra từ một không gian thương

::: theorem thm:quo-universal (Ánh xạ đi ra từ một không gian thương)
Cho $W$ là một không gian con của $V$, và cho $T \colon V \to U$ là một ánh xạ tuyến tính với $W \subseteq \ker T$. Khi đó có đúng một ánh xạ tuyến tính $\bar{T} \colon V/W \to U$ với $\bar{T} \circ q = T$, tức là $\bar{T}(v + W) = T(v)$ với mọi $v$ thuộc $V$.
:::

::: proof
Đặt $\bar{T}(v + W) = T(v)$. Giá trị này không phụ thuộc vào đại diện: nếu $v + W = v' + W$, thì $v - v'$ thuộc $W$, nên $T(v) - T(v') = T(v - v') = 0$. Đây là lập luận của @prop:well-defined-quotient-map. Ánh xạ $\bar{T}$ là tuyến tính, vì $\bar{T}((u + W) + (v + W)) = \bar{T}((u + v) + W) = T(u + v) = T(u) + T(v)$, và tương tự cho phép nhân với vô hướng. Nó là ánh xạ duy nhất như vậy, vì $\bar{T} \circ q = T$ xác định giá trị của nó trên mọi lớp kề $q(v)$, và $q$ là toàn ánh.
:::

::: lean thm:quo-universal
:::

Ta nói rằng $T$ [phân tích qua]{.idx} $V/W$: ánh xạ $T$ là ánh xạ thương $q$ theo sau bởi $\bar{T}$. Không thể bỏ điều kiện $W \subseteq \ker T$. Nếu $T(w) \neq 0$ với một $w$ nào đó thuộc $W$, thì $0 + W = w + W$ sẽ cần hai giá trị $T(0) = 0$ và $T(w)$.

Mọi ánh xạ tuyến tính đi ra từ $V/W$ đều xuất hiện theo cách này. Nếu $S \colon V/W \to U$ là tuyến tính, thì $T = S \circ q$ là tuyến tính và bằng không trên $W$, và $\bar{T} = S$. Vậy các ánh xạ tuyến tính $V/W \to U$ tương ứng với các ánh xạ tuyến tính $V \to U$ triệt tiêu trên $W$.

## Định lý đẳng cấu thứ nhất

::: theorem thm:quo-first-isomorphism (Định lý đẳng cấu thứ nhất)
Cho $T \colon V \to U$ là tuyến tính. Khi đó $\bar{T}(v + \ker T) = T(v)$ là một đẳng cấu
$$ V / \ker T \cong \operatorname{im} T . $$ {#eq:quo-first-iso}
:::

::: proof
Áp dụng @thm:quo-universal với $W = \ker T$, và xem $\bar{T}$ là một ánh xạ lên $\operatorname{im} T$. Nó là toàn ánh, vì mỗi $T(v)$ là $\bar{T}(v + \ker T)$. Nó là đơn ánh: nếu $\bar{T}(v + \ker T) = 0$, thì $T(v) = 0$, nên $v$ thuộc $\ker T$ và $v + \ker T$ là lớp kề không.
:::

::: lean thm:quo-first-isomorphism
:::

Các lớp kề của $\ker T$ là các thớ của $T$: $v + \ker T$ là tập mọi $x$ với $T(x) = T(v)$, theo @thm:solution-structure. Vậy định lý nói rằng thu mỗi thớ về một điểm cho ta một bản sao của ảnh. @fig:quo-first-isomorphism minh họa điều này cho $T(x, y) = x + y$ từ $\mathbb{R}^2$ vào $\mathbb{R}$.

::: figure fig:quo-first-isomorphism {fig=a2-quo-first-isomorphism width=0.95}
Ánh xạ $T(x, y) = x + y$. Bên trái: các thớ của nó là các đường thẳng $x + y = c$, các lớp kề của $\ker T$. Bên phải: mỗi thớ đi tới một điểm $c$ duy nhất của $\mathbb{R}$. Ánh xạ $\bar{T}$ biến mỗi đường thẳng thành điểm của nó, và nó là một đẳng cấu $\mathbb{R}^2/\ker T \cong \mathbb{R}$.
:::

Khi $V$ hữu hạn chiều, @thm:quo-dimension và @eq:quo-first-iso cho $\dim V - \dim \ker T = \dim \operatorname{im} T$. Đây là định lý hạng và số khuyết của A1 (@thm:rank-nullity-maps), với một chứng minh mới. Chứng minh mới cho biết vì sao định lý đúng: ảnh là không gian $V$ với hạt nhân bị thu về một điểm, và thu một không gian con về một điểm làm mất đi đúng số chiều của nó.

::: example ex:quo-polynomials-at-point (Đa thức modulo các đa thức triệt tiêu tại một điểm)
Cho $V = \mathbb{R}[x]$, và cho $T \colon V \to \mathbb{R}$ biến $p$ thành $p(2)$. Ánh xạ $T$ là tuyến tính và toàn ánh, và hạt nhân $W$ của nó là tập các đa thức với $p(2) = 0$. Theo @thm:quo-first-isomorphism, $V/W \cong \mathbb{R}$. Hai đa thức nằm trong cùng một lớp kề khi và chỉ khi chúng nhận cùng một giá trị tại 2. Ở đây $V$ và $W$ đều vô hạn chiều, nên không thể dùng @thm:quo-dimension để tìm $\dim V/W$, nhưng đẳng cấu cho ta số chiều đó: $\dim V/W = 1$.
:::

::: example ex:quo-matrices-trace (Ma trận modulo các ma trận có vết bằng không)
Vết $\operatorname{tr} \colon M_n(F) \to F$ là tuyến tính và toàn ánh. Hạt nhân của nó là không gian $W$ gồm các ma trận có vết bằng 0. Vậy $M_n(F)/W \cong F$, và hai ma trận nằm trong cùng một lớp kề khi và chỉ khi chúng có cùng vết. Theo @thm:quo-dimension, $\dim W = n^2 - 1$.
:::

::: pitfall pit:quo-not-a-subspace-of-v (Không gian thương không phải là không gian con)
Không gian $V/W$ không phải là một không gian con của $V$. Các phần tử của nó là các tập con của $V$, không phải các vectơ của $V$. Một phần bù $C$ của $W$ trong $V$ đẳng cấu với $V/W$ qua $c \mapsto c + W$, nhưng có nhiều phần bù, và $W$ không chọn ra phần bù nào trong số đó. Không gian thương không cần lựa chọn; đó là lý do các chương sau dùng nó.
:::

::: check chk:quo-first-isomorphism
1. Cho $T \colon \mathbb{R}^3 \to \mathbb{R}^2$ là $T(x, y, z) = (x + y, y + z)$. Mô tả các lớp kề của $\ker T$, và cho đẳng cấu của @thm:quo-first-isomorphism.
2. Ánh xạ $T(x, y) = x$ trên $\mathbb{R}^2$ có phân tích qua $\mathbb{R}^2 / W$ không khi $W$ là trục $x$? Khi $W$ là trục $y$?
:::
