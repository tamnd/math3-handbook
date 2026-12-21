---
title: "Ánh xạ Gauss"
source: content/G3-curves-and-surfaces/05-gauss-map/01-gmap-gauss-map.md
source_hash: "fdebfe75"
translator: agent
reviewed_by: ""
---

Một mặt phẳng có cùng một pháp tuyến đơn vị tại mọi điểm. Trên một mặt cong, pháp tuyến quay khi điểm di chuyển, và tốc độ quay đó đo mức độ uốn cong của mặt. Gauss lấy tốc độ này làm điểm xuất phát của lý thuyết: ông dời mỗi pháp tuyến về gốc tọa độ, để mũi của nó nằm trên mặt cầu đơn vị.

## Định nghĩa

Cho $S$ là một mặt chính quy được định hướng với trường pháp tuyến đơn vị $\mathbf{N}$ (@def:rsf-unit-normal-field, @def:rsf-orientable). Mỗi $\mathbf{N}(\mathbf{p})$ là một vectơ đơn vị, nên nó là một điểm của mặt cầu đơn vị $S^2 = \{ \mathbf{y} \in \mathbb{R}^3 : \lVert \mathbf{y} \rVert = 1 \}$.

::: definition def:gmap-gauss-map (Ánh xạ Gauss)
**Ánh xạ Gauss** của mặt được định hướng $S$ là ánh xạ $\mathbf{N} \colon S \to S^2$ gửi mỗi điểm $\mathbf{p}$ tới pháp tuyến đơn vị $\mathbf{N}(\mathbf{p})$ của nó.
:::

::: lean def:gmap-gauss-map
:::

Ánh xạ Gauss là trơn. Trong một bản đồ $\mathbf{x}$ phù hợp với định hướng, $\mathbf{N} \circ \mathbf{x} = \mathbf{x}_u \times \mathbf{x}_v / \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$ theo @eq:rsf-chart-normal. Tử số trơn, còn mẫu số trơn và dương. Một mặt không định hướng được vẫn có ánh xạ Gauss trên mỗi bản đồ, xác định sai khác một dấu, và mọi kết quả của chương này đều mang tính địa phương. Vì vậy ta làm việc trên ảnh của một bản đồ, với pháp tuyến $\mathbf{N} = \mathbf{x}_u \times \mathbf{x}_v / \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$, mà ta gọi là pháp tuyến bản đồ. Trong một bản đồ, ta viết $\mathbf{N}(u, v)$ thay cho $\mathbf{N}(\mathbf{x}(u, v))$ và $\mathbf{N}_u$, $\mathbf{N}_v$ cho các đạo hàm riêng của nó.

## Năm ví dụ

1. Một mặt phẳng đi qua $\mathbf{p}_0$ với pháp tuyến đơn vị $\mathbf{a}$ có $\mathbf{N} = \mathbf{a}$ tại mọi điểm. Ảnh của ánh xạ Gauss là một điểm.
2. Mặt cầu bán kính $r$ tâm $\mathbf{0}$ có các pháp tuyến đơn vị $\pm\mathbf{p}/r$. Với pháp tuyến hướng ra ngoài $\mathbf{N}(\mathbf{p}) = \mathbf{p}/r$, ánh xạ Gauss là phép co giãn với hệ số $1/r$ lên $S^2$. Với pháp tuyến hướng vào trong, nó là phép co giãn này theo sau bởi ánh xạ xuyên tâm đối.
3. Mặt trụ $x^2 + y^2 = 1$ có pháp tuyến hướng ra ngoài $\mathbf{N}(x, y, z) = (x, y, 0)$. Toàn bộ mặt trụ được ánh xạ lên đường xích đạo của $S^2$, và mỗi đường sinh được ánh xạ tới một điểm.
4. Mặt paraboloid $z = (x^2 + y^2)/2$, với bản đồ $(x, y) \mapsto (x, y, (x^2 + y^2)/2)$, có $\mathbf{x}_x \times \mathbf{x}_y = (-x, -y, 1)$. Vậy $\mathbf{N} = (-x, -y, 1)/\sqrt{1 + x^2 + y^2}$, và ảnh là nửa mặt cầu trên mở $z > 0$ của $S^2$.
5. Mặt yên ngựa $z = xy$ có $\mathbf{x}_x \times \mathbf{x}_y = (-y, -x, 1)$, nên $\mathbf{N} = (-y, -x, 1)/\sqrt{1 + x^2 + y^2}$. Ảnh một lần nữa là nửa mặt cầu trên mở.

Mặt paraboloid và mặt yên ngựa có cùng ảnh, nhưng chúng không được ánh xạ theo cùng một cách. Lấy một vòng nhỏ $t \mapsto (\varepsilon\cos t, \varepsilon\sin t)$ quanh gốc tọa độ. Trên mặt paraboloid, hai tọa độ đầu của $\mathbf{N}$ là một bội dương của $(-\cos t, -\sin t)$. Đây là vòng đó quay đi góc $\pi$, và nó chạy ngược chiều kim đồng hồ quanh cực bắc, giống như chính vòng đó. Trên mặt yên ngựa, chúng là một bội dương của $(-\sin t, -\cos t)$, chạy theo chiều kim đồng hồ. Vậy ánh xạ Gauss của mặt paraboloid giữ chiều quay của các vòng nhỏ, còn ánh xạ Gauss của mặt yên ngựa thì đảo ngược nó. @fig:gmap-images cho thấy ba ảnh.

::: figure fig:gmap-images {fig=g3-gmap-images width=1.0}
Hàng trên: một mặt trụ với một vĩ tuyến và một đường sinh, một mặt paraboloid và một mặt yên ngựa, mỗi mặt có một vòng nhỏ quanh gốc tọa độ. Hàng dưới: các ảnh Gauss của chúng. Mặt trụ được ánh xạ lên đường xích đạo, và đường sinh tới một điểm. Đĩa $x^2 + y^2 \le 1$ của mặt paraboloid và của mặt yên ngựa được ánh xạ lên một chỏm cầu, và vòng ảnh quay cùng chiều đối với mặt paraboloid và ngược chiều đối với mặt yên ngựa.
:::

## Vi phân của ánh xạ Gauss

Vi phân $d\mathbf{N}_{\mathbf{p}}$ của @def:rsf-differential ánh xạ $T_{\mathbf{p}}S$ vào mặt phẳng tiếp xúc của $S^2$ tại $\mathbf{N}(\mathbf{p})$. Mặt phẳng tiếp xúc đó là mặt phẳng qua $\mathbf{0}$ trực giao với $\mathbf{N}(\mathbf{p})$, tức lại chính là $T_{\mathbf{p}}S$. Ta có thể thấy điều này mà không cần đến mặt cầu. Cho $\boldsymbol{\alpha}$ là một đường cong trên $S$ với $\boldsymbol{\alpha}(0) = \mathbf{p}$ và $\boldsymbol{\alpha}'(0) = \mathbf{w}$. Khi đó $\langle \mathbf{N}(\boldsymbol{\alpha}(t)), \mathbf{N}(\boldsymbol{\alpha}(t)) \rangle = 1$ với mọi $t$, và đạo hàm tại $t = 0$ cho
$$ 2 \, \langle d\mathbf{N}_{\mathbf{p}}(\mathbf{w}), \mathbf{N}(\mathbf{p}) \rangle = 0 . $$
Vậy $d\mathbf{N}_{\mathbf{p}}(\mathbf{w})$ trực giao với $\mathbf{N}(\mathbf{p})$, và $d\mathbf{N}_{\mathbf{p}}$ là một ánh xạ tuyến tính từ mặt phẳng $T_{\mathbf{p}}S$ vào chính nó. Trong một bản đồ, $d\mathbf{N}_{\mathbf{p}}(\mathbf{x}_u) = \mathbf{N}_u$ và $d\mathbf{N}_{\mathbf{p}}(\mathbf{x}_v) = \mathbf{N}_v$, theo quy tắc dây chuyền dọc theo các đường tọa độ.

Trong các ví dụ, $d\mathbf{N} = 0$ trên mặt phẳng, và $d\mathbf{N} = \frac{1}{r}\,\mathrm{id}$ trên mặt cầu với pháp tuyến hướng ra ngoài. Trên mặt trụ, $d\mathbf{N}$ gửi phương thẳng đứng $(0, 0, 1)$ tới $\mathbf{0}$, vì $\mathbf{N}$ không đổi dọc theo các đường sinh. Nó gửi tiếp vectơ đơn vị nằm ngang $(-y, x, 0)$ tới chính nó, vì dọc theo vĩ tuyến $t \mapsto (\cos t, \sin t, z_0)$ pháp tuyến là $(\cos t, \sin t, 0)$, có cùng vận tốc với điểm. Mặt phẳng không uốn cong, mặt cầu uốn cong như nhau theo mọi phương, còn mặt trụ chỉ uốn cong theo một phương. Ánh xạ tuyến tính $d\mathbf{N}_{\mathbf{p}}$ ghi lại tất cả những điều này.

::: check chk:gmap-gauss-map
1. Tìm ánh xạ Gauss của mặt phẳng $z = 2x - y + 3$ với pháp tuyến có tọa độ $z$ dương.
2. Trên mặt paraboloid của ví dụ 4, tìm ảnh của đường tròn $x^2 + y^2 = 3$ qua ánh xạ Gauss.
:::
