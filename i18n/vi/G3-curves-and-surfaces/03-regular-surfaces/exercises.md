---
title: Bài tập
source: content/G3-curves-and-surfaces/03-regular-surfaces/exercises.md
source_hash: "c1fa7e05"
translator: agent
reviewed_by: ""
---

::: exercise exr:rsf-ellipsoid {level=1}
Cho $a, b, c > 0$ và cho $E$ là ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$.

1. Cho $\mathbf{x}(u, v) = (a\cos v\cos u, \ b\cos v\sin u, \ c\sin v)$ trên tập $U$ của @eq:rsf-spherical. Chứng tỏ rằng $\mathbf{x}_u \times \mathbf{x}_v = \cos v\,(bc\cos v\cos u, \ ac\cos v\sin u, \ ab\sin v)$, và nó khác $\mathbf{0}$ trên $U$.
2. Cho $L(x, y, z) = (ax, by, cz)$. Chứng tỏ rằng $L \circ \mathbf{y}$ là một bản đồ của $E$ với mọi bản đồ $\mathbf{y}$ của $S^2$. Tìm hai bản đồ phủ $E$.
:::

::: exercise exr:rsf-graph-tangent {level=1}
Mặt yên ngựa khỉ là đồ thị của $f(x, y) = x^3 - 3xy^2$. Tìm mặt phẳng tiếp xúc và hai pháp tuyến đơn vị tại điểm $(1, 1, -2)$, và mặt phẳng tiếp xúc tại gốc tọa độ.
:::

::: exercise exr:rsf-level-normal {level=1}
Cho $A > R > 0$ và cho $T$ là mặt xuyến với bản đồ $\mathbf{x}(u, v) = \big( (A + R\cos v)\cos u, \ (A + R\cos v)\sin u, \ R\sin v \big)$ của @sec:rsf-gallery. Nó là tập mức $F = R^2$ của $F = \big( \sqrt{x^2 + y^2} - A \big)^2 + z^2$.

1. Chứng tỏ rằng $\nabla F = 2R\,(\cos v\cos u, \ \cos v\sin u, \ \sin v)$ tại điểm $\mathbf{x}(u, v)$.
2. Chứng tỏ rằng $\mathbf{x}_u \times \mathbf{x}_v = R(A + R\cos v)\,\nabla F / \lVert \nabla F \rVert$. Vậy pháp tuyến bản đồ và pháp tuyến của @prop:rsf-level-orientable bằng nhau.
:::

::: exercise exr:rsf-cylinder {level=2}
Cho $C$ là mặt trụ $x^2 + y^2 = 1$, với các ánh xạ $\mathbf{x}(u, v) = (\cos u, \sin u, v)$ trên $(0, 2\pi) \times \mathbb{R}$ và $\mathbf{y}(\bar u, \bar v) = (\cos\bar u, \sin\bar u, \bar v)$ trên $(-\pi, \pi) \times \mathbb{R}$.

1. Chứng tỏ rằng $\mathbf{x}$ và $\mathbf{y}$ là các bản đồ và chúng phủ $C$.
2. Tìm phép đổi tham số. Miền của nó có hai mảnh. Chứng tỏ rằng định thức Jacobi của nó bằng $1$ trên cả hai.
3. Tìm pháp tuyến bản đồ của $\mathbf{x}$, và so sánh nó với pháp tuyến của @prop:rsf-level-orientable.
:::

::: exercise exr:rsf-cone-tangent {level=2}
Cho $\mathbf{a}$ là một điểm và $\mathbf{w}$ là một đường cong trơn với $\mathbf{w} \times \mathbf{w}' \ne \mathbf{0}$ trên một khoảng $I$. Đặt $\mathbf{x}(t, v) = \mathbf{a} + v\,\mathbf{w}(t)$ với $t \in I$ và $v > 0$.

1. Chứng tỏ rằng $\mathbf{x}$ chính quy, và mặt phẳng tiếp xúc của nó tại $\mathbf{x}(t, v)$ không phụ thuộc vào $v$.
2. Chứng tỏ rằng mặt phẳng tiếp xúc afin $\mathbf{p} + T_{\mathbf{p}}S$ chứa đỉnh $\mathbf{a}$.
3. Kiểm tra cả hai điều trên mặt nón $x^2 + y^2 = z^2$, $z > 0$, bằng @cor:rsf-level-tangent.
:::

::: exercise exr:rsf-saddle-ruled {level=2}
Cho $S$ là mặt $z = xy$.

1. Cho $\mathbf{p} = (a, b, ab)$. Tìm mọi phương $\mathbf{d}$ sao cho đường thẳng $\mathbf{p} + s\mathbf{d}$ nằm trong $S$. Chứng tỏ rằng có hai phương như vậy, nên $S$ là mặt kẻ kép.
2. Viết $S$ dưới dạng mặt kẻ @eq:rsf-ruled theo hai cách, và kiểm tra @eq:rsf-ruled-normal.
:::

::: exercise exr:rsf-helix-tube {level=2}
Cho $a > 0$, $b \in \mathbb{R}$ và cho $\boldsymbol{\beta}$ là đường đinh ốc $(a\cos t, a\sin t, bt)$. Tìm độ cong và độ xoắn của nó. Với những bán kính $r$ nào thì ánh xạ @eq:rsf-tube của mặt ống quanh $\boldsymbol{\beta}$ chính quy tại mọi điểm? So sánh với mặt xuyến khi $b = 0$.
:::

::: exercise exr:rsf-torus-height {level=2}
Cho $h(x, y, z) = x$ trên mặt xuyến $T$ của @exr:rsf-level-normal.

1. Viết $h$ trong bản đồ, và tìm các điểm nơi $dh_{\mathbf{p}} = 0$.
2. Chứng tỏ rằng đó là các điểm nơi pháp tuyến là $\pm\mathbf{e}_1$, và tìm các giá trị của $h$ tại đó. Giá trị nào trong số đó là giá trị lớn nhất và giá trị nhỏ nhất của $h$?
:::

::: exercise exr:rsf-stereo-diffeo {level=2}
Cho $P$ là mặt phẳng $z = 0$, một mặt chính quy.

1. Chứng tỏ rằng $\pi_{\mathbf{n}}$ của @eq:rsf-stereo là một vi phôi từ $S^2 \setminus \{\mathbf{n}\}$ lên $P$.
2. Cho $\mathbf{s} = (0, 0, -1)$. Chứng tỏ rằng $d(\pi_{\mathbf{n}})_{\mathbf{s}}(\mathbf{w}) = \frac12\mathbf{w}$ với $\mathbf{w} \in T_{\mathbf{s}}S^2$, và so sánh với @eq:rsf-stereo-metric.
:::

::: exercise exr:rsf-enneper {level=2 compute=true}
Cho $\mathbf{x}$ là mảnh Enneper @eq:rsf-enneper.

1. Chứng tỏ rằng $\mathbf{x}_u \cdot \mathbf{x}_v = 0$ và $\lVert \mathbf{x}_u \rVert = \lVert \mathbf{x}_v \rVert = 1 + u^2 + v^2$. Vậy phần tử diện tích là $(1 + u^2 + v^2)^2$.
2. Chứng tỏ rằng $\mathbf{x}(u, v) = \mathbf{x}(-u, v)$ khi $u^2 = 3(1 + v^2)$. Vậy $\mathbf{x}$ không đơn ánh trên một đĩa bán kính lớn hơn $\sqrt3$.
3. Dùng `MinSeparation` với một lưới $80 \times 80$ và $\delta = 0.5$ trên các hình vuông $[-s, s]^2$ với $s = 1.5, 1.6, 1.7, 1.75, 2$. Giá trị giảm mạnh ở đâu, và vì sao ở đó?
:::

::: exercise exr:rsf-lean {level=2 lean=true}
Bản đồ chiếu nổi @eq:rsf-stereo-inverse ánh xạ vào $S^2$, và mặt kẻ $(\cos t - w\sin t, \ \sin t + w\cos t, \ w)$ nằm trên hyperboloid $x^2 + y^2 - z^2 = 1$. Hoàn thành chứng minh của cả hai điều. Chiến thuật `field_simp` khử các mẫu số khác $0$.

```lean
example (u v : ℝ) :
    (2 * u / (u ^ 2 + v ^ 2 + 1)) ^ 2 + (2 * v / (u ^ 2 + v ^ 2 + 1)) ^ 2
      + ((u ^ 2 + v ^ 2 - 1) / (u ^ 2 + v ^ 2 + 1)) ^ 2 = 1 ∧
    ∀ t w : ℝ, (Real.cos t - w * Real.sin t) ^ 2 + (Real.sin t + w * Real.cos t) ^ 2 - w ^ 2 = 1 := by
  sorry
```

Đường thẳng với $t$ cố định là đường sinh nào của @prop:rsf-hyperboloid-ruled?
:::

::: lean exr:rsf-lean
:::

::: exercise exr:rsf-two-orientations {level=3}
Cho $S$ là một mặt định hướng được liên thông đường với một trường pháp tuyến đơn vị $\mathbf{N}$.

1. Chứng tỏ rằng mỗi trường pháp tuyến đơn vị trên $S$ là $\mathbf{N}$ hoặc $-\mathbf{N}$. Vậy $S$ có đúng hai định hướng.
2. Mặt cầu bỏ đi đường xích đạo có bao nhiêu trường pháp tuyến đơn vị?
:::

::: exercise exr:rsf-abs-not-regular {level=3}
Chứng tỏ rằng tập $S = \{ z = \lvert x \rvert \}$ không phải là một mặt chính quy. Dùng @prop:rsf-local-graph, và kiểm tra ba mặt phẳng tọa độ tại gốc tọa độ.
:::

::: exercise exr:rsf-compact-normals {level=3}
Cho $S$ là một mặt chính quy compact và $\mathbf{w}$ là một vectơ đơn vị. Chứng tỏ rằng $T_{\mathbf{p}}S = \mathbf{w}^\perp$ tại một điểm $\mathbf{p}$ nơi $\mathbf{p} \cdot \mathbf{w}$ lớn nhất. Suy ra rằng mỗi vectơ đơn vị là một pháp tuyến của $S$ tại một điểm nào đó.
:::

::: exercise exr:rsf-mobius-surface {level=3}
Cho $M$ và các ánh xạ $\mathbf{r}$, $\mathbf{x}$ và $\mathbf{y}$ như trong @sec:rsf-orientation.

1. Chứng tỏ rằng $\lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \ge 2 + v\cos\frac{u}{2} \ge \frac32$.
2. Chứng tỏ rằng $\mathbf{x}$ đơn ánh, ảnh của nó mở trong $M$, và nghịch đảo của nó liên tục. Tìm một công thức cho $v$ theo $x$, $y$, $z$ và $u$.
3. Suy ra rằng $M$ là một mặt chính quy.
:::

::: exercise exr:rsf-gauss-tangent {level=4 source=gauss1827}
Đọc Mục 3 và 4 trong *Disquisitiones generales circa superficies curvas* của Gauss [@gauss1827]. Gauss định nghĩa một mặt theo ba cách. Ghép mỗi cách với một kết quả của chương này, và so sánh các công thức pháp tuyến của ông với của chúng ta. Vì sao ông gọi cách thứ ba là một trường hợp riêng của hai cách đầu? Ông loại trừ những điểm nào trong Mục 3, và @prop:rsf-cone xử lý một trong số chúng như thế nào?
:::

::: exercise exr:rsf-gauss-orientation {level=4 source=gauss1827}
Đọc Mục 2 (VII), Mục 5 và phần cuối Mục 6 của cùng bài báo đó [@gauss1827]. Gauss chọn giữa hai pháp tuyến như thế nào trong mỗi cách của ông? Viết quy tắc của ông cho cách thứ hai dưới dạng dấu của một định thức, và so sánh nó với @eq:rsf-chart-normal. Vì sao dấu của độ đo độ cong của ông cần một mặt xác định của mặt cong?
:::
