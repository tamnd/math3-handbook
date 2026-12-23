---
title: Đường cong tham số hóa
source: content/N2-multivariable-calculus/03-curves/01-cur-parametrized.md
source_hash: "c5467c37"
translator: agent
reviewed_by: ""
---

::: definition def:parametrized-curve (Đường cong tham số hóa)
Một **đường cong tham số hóa** trong $\mathbb{R}^n$ là một ánh xạ liên tục $\boldsymbol{\gamma} \colon I \to \mathbb{R}^n$ trên một khoảng $I$ của $\mathbb{R}$. Các tọa độ của nó là các hàm $\gamma_1, \dots, \gamma_n \colon I \to \mathbb{R}$ với $\boldsymbol{\gamma}(t) = (\gamma_1(t), \dots, \gamma_n(t))$. Tập $\boldsymbol{\gamma}(I)$ là [vết]{.idx} của đường cong.
:::

::: lean def:parametrized-curve
:::

Khi $I = [0, 1]$ một đường cong tham số hóa là một đường đi theo nghĩa của @def:path-connected. Ta gọi tắt là đường cong. Biến $t$ là tham số; trong nhiều ví dụ nó là thời gian.

Một đường cong không chỉ là vết của nó. Các đường cong $(\cos t, \sin t)$ và $(\cos 2t, \sin 2t)$ với $0 \le t \le 2\pi$ có cùng vết, đường tròn đơn vị, nhưng đường thứ hai đi vòng hai lần và nhanh gấp đôi. Đường cong $(\cos t, -\sin t)$ đi vòng theo chiều ngược lại.

## Vận tốc

Theo @prop:coordinatewise-convergence, giới hạn của các điểm của $\mathbb{R}^n$ được lấy theo từng tọa độ. Vậy đạo hàm của một đường cong là đạo hàm của N1 (@def:derivative) theo mỗi tọa độ.

::: definition def:cur-velocity (Vận tốc)
Đường cong $\boldsymbol{\gamma}$ khả vi tại $t \in I$ nếu mỗi tọa độ $\gamma_i$ khả vi tại $t$. Khi đó **vận tốc** của $\boldsymbol{\gamma}$ tại $t$ là vectơ
$$ \boldsymbol{\gamma}'(t) = \lim_{h \to 0} \frac{\boldsymbol{\gamma}(t + h) - \boldsymbol{\gamma}(t)}{h} = \big( \gamma_1'(t), \dots, \gamma_n'(t) \big) , $$
và chuẩn $\lVert \boldsymbol{\gamma}'(t) \rVert$ của nó là tốc độ. Đường cong thuộc lớp $C^k$ nếu mỗi tọa độ thuộc lớp $C^k$ (@def:class-ck).
:::

::: lean def:cur-velocity
:::

Thương $(\boldsymbol{\gamma}(t + h) - \boldsymbol{\gamma}(t))/h$ là vectơ của một dây cung chia cho thời gian giữa hai đầu của nó. Vậy vận tốc hướng dọc theo đường cong, theo chiều chuyển động, và độ dài của nó là tốc độ di chuyển của điểm. Các quy tắc của N1 đúng theo từng tọa độ: $(\boldsymbol{\gamma} + \boldsymbol{\delta})' = \boldsymbol{\gamma}' + \boldsymbol{\delta}'$, $(c\boldsymbol{\gamma})' = c\boldsymbol{\gamma}'$, và quy tắc dây chuyền $(\boldsymbol{\gamma} \circ \varphi)'(u) = \varphi'(u) \, \boldsymbol{\gamma}'(\varphi(u))$ với một hàm thực khả vi $\varphi$. Quy tắc tích đúng cho tích vô hướng và tích có hướng:
$$ (\boldsymbol{\gamma} \cdot \boldsymbol{\delta})' = \boldsymbol{\gamma}' \cdot \boldsymbol{\delta} + \boldsymbol{\gamma} \cdot \boldsymbol{\delta}' , \qquad (\boldsymbol{\gamma} \times \boldsymbol{\delta})' = \boldsymbol{\gamma}' \times \boldsymbol{\delta} + \boldsymbol{\gamma} \times \boldsymbol{\delta}' . $$ {#eq:cur-product-rules}
Mỗi tọa độ của hai tích là một tổng các tích của các tọa độ, và quy tắc tích của N1 (@thm:derivative-rules) áp dụng cho mỗi số hạng.

Một ứng dụng đầu tiên: nếu $\lVert \boldsymbol{\gamma}(t) \rVert$ không đổi, thì $\boldsymbol{\gamma} \cdot \boldsymbol{\gamma}$ không đổi, nên $2\boldsymbol{\gamma} \cdot \boldsymbol{\gamma}' = 0$. Một điểm di chuyển trên một mặt cầu tâm gốc tọa độ có vận tốc trực giao với vị trí của nó.

::: example ex:cur-examples (Đường thẳng, đường tròn và đường đinh ốc)
1. Đường thẳng $\boldsymbol{\gamma}(t) = \mathbf{a} + t\mathbf{v}$ có vận tốc không đổi $\mathbf{v}$.
2. Đường tròn $\boldsymbol{\gamma}(t) = (r\cos t, r\sin t)$ có vận tốc $(-r\sin t, r\cos t)$ và tốc độ không đổi $r$. Vận tốc trực giao với vị trí, như trên mỗi mặt cầu.
3. Đường đinh ốc $\boldsymbol{\gamma}(t) = (r\cos t, r\sin t, ct)$ quấn quanh trục $z$ và lên cao $2\pi c$ sau mỗi vòng. Vận tốc của nó là $(-r\sin t, r\cos t, c)$ và tốc độ của nó là $\sqrt{r^2 + c^2}$.
4. Đồ thị của một hàm khả vi $f \colon I \to \mathbb{R}$ là vết của $\boldsymbol{\gamma}(t) = (t, f(t))$, với vận tốc $(1, f'(t))$.
:::

::: definition def:regular-curve (Đường cong chính quy)
Một đường cong $\boldsymbol{\gamma} \colon I \to \mathbb{R}^n$ lớp $C^1$ là **chính quy** nếu $\boldsymbol{\gamma}'(t) \ne \mathbf{0}$ với mỗi $t \in I$. Khi đó tiếp tuyến của $\boldsymbol{\gamma}$ tại $t$ là đường thẳng $\{\boldsymbol{\gamma}(t) + u\boldsymbol{\gamma}'(t) : u \in \mathbb{R}\}$, và $\mathbf{T}(t) = \boldsymbol{\gamma}'(t) / \lVert \boldsymbol{\gamma}'(t) \rVert$ là [vectơ tiếp tuyến đơn vị]{.idx}.
:::

::: lean def:regular-curve
:::

Với đồ thị của một hàm, tiếp tuyến là tiếp tuyến của N1 (@def:tangent-line), vì hướng $(1, f'(t))$ của nó có hệ số góc $f'(t)$. Đồ thị, đường thẳng, đường tròn và đường đinh ốc là các đường cong chính quy. Một đường cong có vận tốc bằng $\mathbf{0}$ tại một thời điểm nào đó có thể dừng lại ở đó và đổi hướng.

::: example ex:cur-cycloid (Đường xicloit)
Một bánh xe bán kính 1 lăn dọc trục $x$ không trượt. Một điểm trên vành của nó xuất phát tại gốc tọa độ. Khi bánh xe đã quay một góc $t$, tâm của nó ở $(t, 1)$, và điểm ở
$$ \boldsymbol{\gamma}(t) = (t - \sin t, \ 1 - \cos t) . $$ {#eq:cur-cycloid}
Đường cong này là [đường xicloit]{.idx}, vẽ trong @fig:cur-cycloid. Vận tốc của nó là $(1 - \cos t, \sin t)$, và tốc độ của nó là
$$ \lVert \boldsymbol{\gamma}'(t) \rVert = \sqrt{2 - 2\cos t} = 2 \left| \sin \tfrac{t}{2} \right| , $$
theo $1 - \cos t = 2\sin^2(t/2)$. Tốc độ bằng 0 tại $t = 0, 2\pi, 4\pi, \dots$, khi điểm chạm đất. Tại đó vết có một điểm lùi, một điểm nhọn, và đường xicloit không chính quy. Tốc độ lớn nhất, bằng 2, ở đỉnh, nơi điểm di chuyển về phía trước với tốc độ gấp đôi tốc độ của tâm.
:::

::: figure fig:cur-cycloid {fig=n2-cycloid width=0.9}
Đường xicloit @eq:cur-cycloid với $0 \le t \le 4\pi$: hai vòm với các điểm lùi trên trục $x$. Bánh xe được vẽ tại $t = 2.2$ với tâm $(2.2, 1)$, điểm $\boldsymbol{\gamma}(2.2)$ trên vành của nó, và vận tốc tại điểm đó.
:::

::: pitfall pit:cur-smooth-corner (Một đường cong trơn có thể có góc nhọn)
Đường cong $\boldsymbol{\gamma}(t) = (t^2, t^3)$ là một đa thức theo mỗi tọa độ, nên nó thuộc lớp $C^k$ với mỗi $k$. Vết của nó là tập $y^2 = x^3$, có một điểm lùi tại gốc tọa độ. Không có mâu thuẫn: vận tốc $(2t, 3t^2)$ bằng $\mathbf{0}$ tại $t = 0$, nên đường cong không chính quy. Một đường cong chính quy có tiếp tuyến tại mỗi điểm, và @exr:cur-regular-graph cho thấy gần mỗi thời điểm vết của nó là đồ thị của một hàm $C^1$ theo một trong các tọa độ.
:::

::: check chk:cur-parametrized
1. Tìm vận tốc và tốc độ của $\boldsymbol{\gamma}(t) = (e^t \cos t, e^t \sin t)$. Đường cong có chính quy không?
2. Tìm tiếp tuyến của đường đinh ốc $(\cos t, \sin t, t)$ tại $t = \pi/2$.
:::
