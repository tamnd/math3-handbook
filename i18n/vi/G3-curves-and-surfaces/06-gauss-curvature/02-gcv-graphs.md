---
title: Đồ thị và hình dạng địa phương
source: content/G3-curves-and-surfaces/06-gauss-curvature/02-gcv-graphs.md
source_hash: "0d325618"
translator: agent
reviewed_by: ""
---

Gần mỗi điểm, một mặt là một đồ thị trên mặt phẳng tiếp xúc của nó (@prop:rsf-local-graph). Vậy các công thức cho một đồ thị mô tả mọi mặt gần một điểm, và tại một điểm tới hạn của độ cao chúng có một dạng ngắn gọn.

## Các độ cong của một đồ thị

::: proposition prop:gcv-graph (Các độ cong của một đồ thị)
Cho $h$ là một hàm trơn trên một tập mở của $\mathbb{R}^2$, và cho $\mathbf{x}(u, v) = (u, v, h(u, v))$ với pháp tuyến bản đồ $\mathbf{N} = (-h_u, -h_v, 1)/w$, trong đó $w = \sqrt{1 + h_u^2 + h_v^2}$. Khi đó
$$ K = \frac{h_{uu}h_{vv} - h_{uv}^2}{w^4} , \qquad H = \frac{(1 + h_v^2)\,h_{uu} - 2h_uh_v\,h_{uv} + (1 + h_u^2)\,h_{vv}}{2w^3} . $$ {#eq:gcv-graph}
Tại một [[critical-point-rn|điểm tới hạn]] của $h$, $K$ là [[determinant|định thức]] của [[hessian-matrix|ma trận Hesse]] của $h$, và $H$ là một nửa vết của nó.
:::

::: proof
Từ $\mathbf{x}_u = (1, 0, h_u)$ và $\mathbf{x}_v = (0, 1, h_v)$ ta được $E = 1 + h_u^2$, $F = h_uh_v$, $G = 1 + h_v^2$, và $EG - F^2 = 1 + h_u^2 + h_v^2 = w^2$. Theo @exr:gmap-graph, $e = h_{uu}/w$, $f = h_{uv}/w$ và $g = h_{vv}/w$. Thay chúng vào @eq:gcv-formulas. Tại một điểm tới hạn $h_u = h_v = 0$ và $w = 1$.
:::

::: lean prop:gcv-graph
:::

@fig:gcv-graph cho thấy đồ thị của $h(x, y) = x^2/2 - y^2/2 + x^3/3$. Ma trận Hesse của nó là $\operatorname{diag}(1 + 2x, -1)$, nên $K = -(1 + 2x)/w^4$. Gốc tọa độ là một điểm tới hạn với $K = -1$. Mặt cắt mặt phẳng tiếp xúc $z = 0$ của nó tại đó, và gần gốc tọa độ các đường mức của $h$ trông giống các đường mức của phần bậc hai của nó.

::: figure fig:gcv-graph {fig=g3-gcv-graph width=1.0}
Bên trái: đồ thị của $h(x, y) = x^2/2 - y^2/2 + x^3/3$, và đường cong nơi nó gặp mặt phẳng tiếp xúc $z = 0$ tại gốc tọa độ (nét đậm). Bên phải: các đường mức $h = c$ (nét liền) và các đường mức của phần bậc hai $x^2/2 - y^2/2$ (nét đứt), với $c = 0, \pm 0.15, \pm 0.3$. Gần điểm tới hạn chúng khớp nhau tới cấp hai.
:::

## Hình dạng địa phương

Dấu của $K$ quyết định mặt nằm ở phía nào của mặt phẳng tiếp xúc gần một điểm. @fig:gcv-three-shapes cho thấy ba trường hợp.

::: figure fig:gcv-three-shapes {fig=g3-gcv-three-shapes width=1.0}
Ba đồ thị với mặt phẳng tiếp xúc $z = 0$ tại gốc tọa độ. Bên trái: paraboloid $z = (x^2 + y^2)/2$, với $K = 1$, nằm về một phía. Ở giữa: mặt yên ngựa $z = (x^2 - y^2)/2$, với $K = -1$, nằm về cả hai phía. Bên phải: mặt trụ $z = x^2/2$, với $K = 0$, tiếp xúc với mặt phẳng dọc theo một đường thẳng.
:::

::: theorem thm:gcv-local-shape (Dấu của K và mặt phẳng tiếp xúc)
Cho $\mathbf{p}$ là một điểm của $S$, và cho $P = \mathbf{p} + T_{\mathbf{p}}S$ là mặt phẳng tiếp xúc tại $\mathbf{p}$.

1. Nếu $K(\mathbf{p}) > 0$, thì $\mathbf{p}$ có một lân cận $V$ trong $S$ sao cho mọi điểm của $V$ khác $\mathbf{p}$ nằm hẳn về một phía của $P$. Đó là phía mà $\mathbf{N}(\mathbf{p})$ hướng tới khi $H(\mathbf{p}) > 0$, và phía kia khi $H(\mathbf{p}) < 0$.
2. Nếu $K(\mathbf{p}) < 0$, thì mỗi lân cận của $\mathbf{p}$ trong $S$ có những điểm nằm hẳn về cả hai phía của $P$.
:::

::: proof
Chọn tọa độ như trong @prop:gmap-height, với $\mathbf{p} = \mathbf{0}$, $T_{\mathbf{p}}S$ là mặt phẳng $xy$ và $\mathbf{N}(\mathbf{p}) = (0, 0, 1)$. Gần $\mathbf{p}$ mặt là một đồ thị $z = h(x, y)$ với $h(0, 0) = 0$ và $\nabla h(0, 0) = \mathbf{0}$. Một điểm $(x, y, h(x, y))$ nằm về phía của $\mathbf{N}(\mathbf{p})$ khi $h(x, y) > 0$. Theo @prop:gcv-graph, ma trận Hesse $\operatorname{Hess} h(0, 0)$ có định thức $K(\mathbf{p})$ và vết $2H(\mathbf{p})$.

Nếu $K(\mathbf{p}) > 0$, cả hai trị riêng của ma trận Hesse cùng dấu, là dấu của $H(\mathbf{p})$. Vậy ma trận Hesse xác định dương khi $H(\mathbf{p}) > 0$, và $h$ có một cực tiểu địa phương ngặt bằng $0$ tại gốc tọa độ theo @thm:second-derivative-test-rn. Khi đó $h > 0$ gần gốc tọa độ, trừ tại gốc tọa độ. Khi $H(\mathbf{p}) < 0$ ma trận Hesse xác định âm, và tương tự $h < 0$ gần gốc tọa độ.

Nếu $K(\mathbf{p}) < 0$, các trị riêng trái dấu và ma trận Hesse không xác định dấu. Theo phần 3 của @thm:second-derivative-test-rn có những hướng theo đó $h > 0$ và những hướng theo đó $h < 0$, tại các điểm gần gốc tọa độ bao nhiêu tùy ý.
:::

Định lý không nói gì khi $K(\mathbf{p}) = 0$, và mọi trường hợp đều xảy ra. Mặt $z = x^4 + y^4$ có một điểm dẹt tại gốc tọa độ và nằm phía trên mặt phẳng tiếp xúc của nó. Mặt $z = y^2 + x^3$ có một điểm parabolic tại đó, và nó nhận cả hai dấu trên trục $x$. Mặt yên ngựa khỉ $z = x^3 - 3xy^2$ của @fig:gmap-monkey có một điểm dẹt và nhận cả hai dấu trong sáu hình quạt. Mặt trụ của @fig:gcv-three-shapes nằm về một phía và tiếp xúc với mặt phẳng tiếp xúc của nó dọc theo cả một đường thẳng.

Một điểm của $S$ tại đó $K > 0$ là eliptic, và gần điểm đó $S$ trông giống một cái chỏm. Vậy một mặt có $K > 0$ tại mọi điểm uốn cong cùng một chiều tại mỗi điểm, giống một mặt cầu. Một mặt có $K < 0$ tại mọi điểm là một mặt yên ngựa tại mỗi điểm. Nó không chứa cái chỏm nào, và do đó nó không thể tiếp xúc với một mặt phẳng từ một phía tại bất kỳ điểm nào.

::: check chk:gcv-graphs
1. Tìm $K$ và $H$ của đồ thị $z = x^2 + xy + 2y^2$ tại gốc tọa độ, và xác định xem gần gốc tọa độ nó nằm về phía nào của mặt phẳng tiếp xúc.
2. Chứng tỏ rằng $(\pi/2, \pi/2)$ và $(0, 0)$ là các điểm tới hạn của $h(x, y) = \sin x \sin y$, và tìm $K$ tại hai điểm tương ứng trên đồ thị của nó.
:::
