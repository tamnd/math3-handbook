---
title: Vì sao đạo hàm riêng chưa đủ
source: content/N2-multivariable-calculus/04-total-derivative/02-tot-not-enough.md
source_hash: "ebd325b1"
translator: agent
reviewed_by: ""
---

Trong N1 một hàm có đạo hàm tại một điểm thì liên tục tại đó (@thm:differentiable-continuous), và đồ thị của nó có tiếp tuyến tại đó. Ta muốn điều tương tự từ một đạo hàm trong $\mathbb{R}^n$. Các đạo hàm riêng không qua được phép thử này.

::: example ex:tot-bad-function (Có đạo hàm riêng mà không liên tục)
Cho
$$ f(x, y) = \frac{xy}{x^2 + y^2} \quad \text{với } (x, y) \ne (0, 0) , \qquad f(0, 0) = 0 . $$ {#eq:tot-bad-function}
Trên cả hai trục $f$ bằng 0, nên các tỉ sai phân của @eq:tot-partial tại gốc tọa độ đều bằng 0. Do đó $f_x(0, 0) = f_y(0, 0) = 0$.

Bây giờ viết một điểm khác gốc tọa độ dưới dạng $(r\cos\theta, r\sin\theta)$ với $r > 0$. Khi đó
$$ f(r\cos\theta, r\sin\theta) = \cos\theta \sin\theta = \tfrac{1}{2}\sin 2\theta . $$
Vậy $f$ không đổi trên mỗi tia xuất phát từ gốc tọa độ, và giá trị của nó phụ thuộc vào góc của tia. Trên đường thẳng $y = x$ nó bằng $1/2$, nên $f(t, t) \to 1/2 \ne f(0, 0)$ khi $t \to 0$, và $f$ không liên tục tại gốc tọa độ. @fig:tot-bad-function cho thấy đồ thị.

Với một vectơ đơn vị $\mathbf{u} = (\cos\theta, \sin\theta)$ và $t \ne 0$, tỉ sai phân là $f(t\mathbf{u})/t = \sin(2\theta)/(2t)$. Nó không có giới hạn khi $\sin 2\theta \ne 0$. Vậy $f$ có đạo hàm theo hướng tại gốc tọa độ chỉ dọc theo các trục.
:::

::: figure fig:tot-bad-function {fig=n2-bad-function width=0.75}
Đồ thị của $f(x, y) = xy/(x^2 + y^2)$ trên hình tròn bán kính 1, được vẽ bằng các đoạn thẳng trên 32 tia xuất phát từ gốc tọa độ và bằng đường cong của nó trên đường tròn đơn vị. Trên mỗi tia xuất phát từ gốc tọa độ đồ thị là một đoạn thẳng nằm ngang ở độ cao $\tfrac{1}{2}\sin 2\theta$. Các độ cao chạy từ $-1/2$ đến $1/2$, nên gần gốc tọa độ $f$ nhận mọi giá trị trong $[-1/2, 1/2]$. Dọc theo các trục độ cao bằng 0, điều này cho các đạo hàm riêng bằng 0.
:::

Các đạo hàm riêng chỉ nhìn $f$ dọc theo hai đường thẳng qua gốc tọa độ. Ngoài các đường thẳng này $f$ có thể làm bất cứ điều gì. Vậy tự nhiên ta đòi hỏi các đạo hàm theo hướng dọc theo mọi đường thẳng. Ví dụ tiếp theo cho thấy điều này vẫn chưa đủ.

::: example ex:tot-all-directions (Có mọi đạo hàm theo hướng mà không liên tục)
Cho
$$ g(x, y) = \frac{x^2 y}{x^4 + y^2} \quad \text{với } (x, y) \ne (0, 0) , \qquad g(0, 0) = 0 . $$ {#eq:tot-all-directions}
Cho $\mathbf{u} = (u_1, u_2)$ là một vectơ. Nếu $u_2 = 0$, thì $g(t\mathbf{u}) = 0$ với mọi $t$, nên $D_{\mathbf{u}} g(0, 0) = 0$. Nếu $u_2 \ne 0$, thì với $t \ne 0$
$$ \frac{g(t\mathbf{u}) - g(0, 0)}{t} = \frac{t^3 u_1^2 u_2}{t \, (t^4 u_1^4 + t^2 u_2^2)} = \frac{u_1^2 u_2}{t^2 u_1^4 + u_2^2} \to \frac{u_1^2}{u_2} \quad (t \to 0) . $$
Vậy $g$ có đạo hàm theo hướng tại gốc tọa độ dọc theo mọi vectơ. Trên mỗi đường thẳng qua gốc tọa độ, $g$ là một hàm một biến khả vi.

Nhưng trên parabol $y = x^2$ với $x \ne 0$ ta được $g(x, x^2) = x^4/(2x^4) = 1/2$. Parabol đi qua gốc tọa độ, nên $g$ không liên tục tại đó. Parabol cắt mỗi đường thẳng qua gốc tọa độ tại gốc tọa độ và nhiều nhất một điểm nữa, nên không đường thẳng nào nhận ra bước nhảy.
:::

Ánh xạ $\mathbf{u} \mapsto D_{\mathbf{u}} g(0, 0)$ cũng có một khiếm khuyết. Nó bằng $u_1^2/u_2$ với $u_2 \ne 0$, và đây không phải là một hàm tuyến tính của $\mathbf{u}$. Chẳng hạn, $D_{(1, 1)} g = 1$ và $D_{(0, 1)} g = 0$, trong khi $D_{(1, 2)} g = 1/2$. Trong @sec:tot-derivative ta thấy rằng một đạo hàm tốt cho một hàm tuyến tính của hướng.

::: pitfall pit:tot-partials-not-enough (Đạo hàm riêng không cho tính liên tục)
Đừng kết luận từ sự tồn tại của các đạo hàm riêng tại $\mathbf{a}$ rằng $f$ liên tục tại $\mathbf{a}$. Cũng đừng kết luận rằng $f(\mathbf{a} + \mathbf{h}) \approx f(\mathbf{a}) + \sum_i \partial_i f(\mathbf{a}) h_i$ với $\mathbf{h}$ nhỏ. Với hàm $f$ của @ex:tot-bad-function vế phải bằng 0 với mọi $\mathbf{h}$, trong khi $f(t, t) = 1/2$ với mọi $t \ne 0$.
:::

Còn thiếu điều gì? Mỗi đạo hàm theo hướng cho một xấp xỉ dọc theo một đường thẳng, và chất lượng của xấp xỉ có thể tệ hơn trên mỗi đường thẳng mới. Ta cần một xấp xỉ tốt cho mọi $\mathbf{h}$ nhỏ cùng một lúc, bất kể hướng của chúng. Đó là đạo hàm toàn phần của mục tiếp theo.

::: check chk:tot-not-enough
Với hàm $g$ của @ex:tot-all-directions, hãy tính $D_{\mathbf{u}} g(0, 0)$ với $\mathbf{u} = (1, -1)$ và với $\mathbf{u} = (2, 1)$. Hàm $g$ có liên tục trên đường thẳng $y = 0$ không?
:::
