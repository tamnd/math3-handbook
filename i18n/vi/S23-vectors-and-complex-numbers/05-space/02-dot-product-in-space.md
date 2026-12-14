---
title: Tích vô hướng trong không gian
source: content/S23-vectors-and-complex-numbers/05-space/02-dot-product-in-space.md
source_hash: "61c133fc"
translator: agent
reviewed_by: ""
---

Sợi dây trong @fig:space-opening lên cao 2 m trong khi băng qua căn phòng. Nó dốc hay gần như nằm ngang? Để trả lời, ta cần góc giữa hai vectơ trong không gian. Trong mặt phẳng, Chương 3 đã tìm góc bằng tích vô hướng. Trong không gian, cách làm ấy vẫn dùng được, chỉ thêm một số hạng.

## Tích vô hướng với ba thành phần

Với $\mathbf{u} = (u_1, u_2, u_3)$ và $\mathbf{v} = (v_1, v_2, v_3)$, [[dot-product>|tích vô hướng]] là
$$ \mathbf{u} \cdot \mathbf{v} = u_1 v_1 + u_2 v_2 + u_3 v_3. $$ {#eq:space-dot}
Chẳng hạn, $(1, 2, 3) \cdot (4, -5, 6) = 4 - 10 + 18 = 12$. Các quy tắc của Chương 3 vẫn đúng với cùng các chứng minh: $\mathbf{u} \cdot \mathbf{v} = \mathbf{v} \cdot \mathbf{u}$, $\mathbf{u} \cdot (\mathbf{v} + \mathbf{w}) = \mathbf{u} \cdot \mathbf{v} + \mathbf{u} \cdot \mathbf{w}$, $(t\mathbf{u}) \cdot \mathbf{v} = t(\mathbf{u} \cdot \mathbf{v})$, và
$$ \mathbf{v} \cdot \mathbf{v} = v_1^2 + v_2^2 + v_3^2 = \lVert \mathbf{v} \rVert^2 $$
theo @thm:space-length.

## Góc giữa hai vectơ

[[angle>|Góc]] giữa hai vectơ khác vectơ không trong không gian là góc giữa hai mũi tên của chúng vẽ từ cùng một điểm, từ $0^\circ$ đến $180^\circ$. Hai mũi tên vẽ từ cùng một điểm nằm trong một mặt phẳng, nên đây là một góc của hình học phẳng.

::: proposition prop:space-angle (Góc trong không gian)
Cho $\mathbf{u}$ và $\mathbf{v}$ là hai vectơ khác vectơ không trong không gian, và gọi $\theta$ là góc giữa chúng. Khi đó
$$ \cos\theta = \frac{\mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert}. $$ {#eq:space-angle}
Đặc biệt, $\mathbf{u}$ và $\mathbf{v}$ vuông góc với nhau khi và chỉ khi $\mathbf{u} \cdot \mathbf{v} = 0$.
:::

::: proof
Đặt $\overrightarrow{OU} = \mathbf{u}$ và $\overrightarrow{OV} = \mathbf{v}$. Nếu $O$, $U$ và $V$ không thẳng hàng, chúng nằm trong một mặt phẳng và tạo thành một tam giác có góc $\theta$ tại $O$. Định lý côsin của hình học cho
$$ UV^2 = OU^2 + OV^2 - 2 \cdot OU \cdot OV \cos\theta. $$
Theo các quy tắc của tích vô hướng, $UV^2 = \lVert \mathbf{v} - \mathbf{u} \rVert^2 = (\mathbf{v} - \mathbf{u}) \cdot (\mathbf{v} - \mathbf{u}) = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2 - 2\,\mathbf{u} \cdot \mathbf{v}$. So sánh hai đẳng thức, ta được $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$. Nếu $O$, $U$ và $V$ thẳng hàng thì $\mathbf{v} = k\mathbf{u}$ với $k \ne 0$, và $\theta$ bằng $0^\circ$ khi $k > 0$, bằng $180^\circ$ khi $k < 0$. Khi đó cả hai vế của @eq:space-angle đều bằng $k / |k| = \pm 1$. Cuối cùng, $\theta = 90^\circ$ khi và chỉ khi $\cos\theta = 0$, tức là khi $\mathbf{u} \cdot \mathbf{v} = 0$.
:::

::: lean prop:space-angle
:::

Vậy cách kiểm tra hai vectơ vuông góc vẫn giống như trong mặt phẳng. Chẳng hạn, $(1, 2, 2) \cdot (2, 1, -2) = 2 + 2 - 4 = 0$, nên hai vectơ này vuông góc với nhau, dù không có thành phần nào bằng $0$. Hình vẽ hai mũi tên có thể che giấu điều này, vì một hình vẽ phẳng làm thay đổi các góc.

::: example ex:space-cube-diagonal
Một đường chéo của hình lập phương tạo với một cạnh một góc bằng bao nhiêu? Xét hình lập phương đơn vị có hai đỉnh $(0, 0, 0)$ và $(1, 1, 1)$. Tại đỉnh $V = (1, 0, 0)$, cạnh đi theo $\mathbf{e}_2 = (0, 1, 0)$, còn đường chéo của hình lập phương đi đến $(0, 1, 1)$, theo $\mathbf{w} = (-1, 1, 1)$ (@fig:space-cube-angle). Theo @eq:space-angle,
$$ \cos\theta = \frac{(0, 1, 0) \cdot (-1, 1, 1)}{1 \cdot \sqrt{3}} = \frac{1}{\sqrt{3}}, $$
nên $\theta \approx 54.7^\circ$. Mọi hình lập phương đều cho cùng góc này, vì một hình lập phương lớn hơn là bản phóng to của hình này.
:::

::: figure fig:space-cube-angle {fig=s23-space-cube-angle width=0.5}
Một đường chéo và một cạnh của hình lập phương gặp nhau tại đỉnh $V$ dưới một góc khoảng $54.7^\circ$, với $\cos\theta = 1 / \sqrt{3}$.
:::

## Góc của sợi dây

Góc giữa một đường thẳng và sàn nhà là góc giữa đường thẳng đó và bóng của nó trên sàn, khi ánh sáng chiếu thẳng từ trên xuống. Bóng của vectơ $(x, y, z)$ trên sàn là $(x, y, 0)$.

::: example ex:space-string-angle
Sợi dây của @ex:space-string đi theo $\mathbf{v} = (-3, 6, 2)$, có độ dài 7. Bóng của nó là $\mathbf{s} = (-3, 6, 0)$, có độ dài $\sqrt{45}$. Theo @eq:space-angle,
$$ \cos\varphi = \frac{9 + 36 + 0}{7\sqrt{45}} = \frac{\sqrt{45}}{7} \approx 0.958, $$
nên sợi dây tạo với sàn nhà một góc $\varphi \approx 16.6^\circ$. Nó gần như nằm ngang. Góc với phương thẳng đứng $\mathbf{e}_3$ có $\cos = 2/7$, tức là khoảng $73.4^\circ = 90^\circ - 16.6^\circ$, đúng như mong đợi.
:::

[[vector-projection|Hình chiếu]] của Chương 3 vẫn dùng được trong không gian với cùng công thức, $\operatorname{proj}_{\mathbf{v}} \mathbf{u} = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\mathbf{v}$. Bóng $\mathbf{s}$ ở trên là một hình chiếu thuộc loại khác, lên một mặt phẳng, và @exr:space-shadow nối hai loại này với nhau.

::: pitfall pit:space-many-perpendicular (Trong không gian, có nhiều phương vuông góc với một vectơ)
Trong mặt phẳng, mọi vectơ vuông góc với một vectơ $\mathbf{n}$ khác vectơ không đều là bội của một vectơ; Chương 4 đã dùng điều này. Trong không gian, điều đó sai. Hai vectơ $(1, 0, 0)$ và $(0, 1, 0)$ đều vuông góc với $\mathbf{e}_3$, nhưng chúng không cùng phương. Mọi vectơ vuông góc với $\mathbf{e}_3$ đều nằm dọc theo sàn nhà. Vì vậy, một đường thẳng trong không gian không có một phương pháp tuyến duy nhất, và vectơ pháp tuyến thuộc về mặt phẳng, như @sec:planes cho thấy.
:::

::: check chk:dot-product-in-space
1. Tính $(2, -1, 3) \cdot (1, 4, 1)$. Hai vectơ này có vuông góc với nhau không?
2. Tìm số $k$ sao cho $(1, k, 2) \cdot (3, 1, -1) = 0$.
3. Tìm góc giữa $(1, 1, 0)$ và $(1, 0, 1)$.
:::
