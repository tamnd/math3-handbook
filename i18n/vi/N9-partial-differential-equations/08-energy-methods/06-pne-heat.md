---
title: "Nhiệt mất năng lượng"
source: content/N9-partial-differential-equations/08-energy-methods/06-pne-heat.md
source_hash: "a0541f1b"
translator: agent
reviewed_by: ""
---

Với nhiệt, ta dùng $\frac12 \int u^2 \, dx$. Đây không phải là nhiệt lượng, vốn bằng $\int u \, dx$. Cùng với bất đẳng thức Poincaré, đại lượng này cho một tốc độ suy giảm.

::: proposition prop:pne-heat-decay (Suy giảm và làm trơn) {lean="none: needs the energy identity for the heat equation on a bounded domain with the Poincare inequality, which Mathlib does not have"}
Cho $U$ bị chặn với biên trơn, và cho $\lambda_1$ là trị riêng Dirichlet thứ nhất của nó. Cho $u$ liên tục trên $\bar U \times [0, T]$ và thuộc lớp $C^2$ trên $\bar U \times (0, T]$, với $u_t = \Delta u$ trong $U \times (0, T]$, $u = 0$ trên $\partial U \times [0, T]$ và $u = g$ tại $t = 0$. Khi đó với $0 < t \le T$
$$ \lVert u(\cdot, t) \rVert \le e^{-\lambda_1 t} \lVert g \rVert , \qquad \int_U |\nabla u(x, t)|^2 \, dx \le \frac{\lVert g \rVert^2}{2t} . $$ {#eq:pne-heat-bounds}
:::

Vậy $\lVert u \rVert^2$ giảm với tốc độ ít nhất là $2\lambda_1$. Nói riêng, $g = 0$ cho $u = 0$: hai nghiệm thuộc lớp này với cùng nguồn, cùng giá trị biên và cùng giá trị ban đầu thì bằng nhau. Nguyên lý cực đại chứng minh điều này cho nhiều hàm hơn (@cor:pht-uniqueness-bounded), nhưng nó không nói gì về tốc độ hay gradient. @exr:pne-heat-decay yêu cầu chứng minh, và đây là ý tưởng. Đặt $y(t) = \lVert u(\cdot, t) \rVert^2$ và $D(t) = D(u(\cdot, t))$. Theo @eq:pne-heat-energy và bất đẳng thức Poincaré ở dạng sắc $D(v) \ge \lambda_1 \lVert v \rVert^2$ (@thm:psv-eigenfunctions), ta có $y' = -2D \le -2\lambda_1 y$ khi $t > 0$. Tại $t = 0$ đạo hàm có thể không tồn tại, vì $g$ có thể chỉ liên tục. Vì vậy ta làm việc trên $[\varepsilon, t]$ rồi cho $\varepsilon \to 0$, và việc này chỉ cần $y$ liên tục. Với chặn thứ hai, @eq:pne-by-ut cho thấy $D$ không tăng, và
$$ y(\varepsilon) - y(t) = 2 \int_\varepsilon^t D(s) \, ds \ge 2 (t - \varepsilon) D(t) . $$ {#eq:pne-heat-balance}

Vế phải của chặn thứ hai không chứa đạo hàm nào của $g$. Một giá trị ban đầu gồ ghề với năng lượng $\lVert g \rVert^2$ có gradient trong $L^2(U)$ tại mọi thời điểm về sau, và chặn này cho biết gradient đó có thể lớn đến đâu. Với chuỗi các hàm riêng, @prop:psv-heat-general có hằng số tốt hơn là $\frac{1}{2et}$. Chứng minh bằng năng lượng mất thừa số $e$, nhưng nó không cần đến hàm riêng.

::: example ex:pne-rod (Thanh có chiều dài một)
Với $U = (0, 1)$ ta có $\lambda_1 = \pi^2$, nên $\lVert u \rVert^2$ giảm với tốc độ $2\pi^2 = 19.74$. Lấy $g(x) = 4x(1 - x)$ như trong @ex:psv-ice. Khi đó $\lVert g \rVert^2 = 16 \int_0^1 x^2 (1 - x)^2 \, dx = \frac{8}{15}$. Tại $t = 0.1$, các chặn là $\lVert u \rVert^2 \le \frac{8}{15} e^{-0.2\pi^2} = 0.0741$ và $\int_0^1 u_x^2 \, dx \le \frac{8}{15} \cdot 5 = 2.67$. Trong chuỗi chỉ có số hạng đầu là đáng kể: $\lVert u \rVert^2 = \frac12 \big( \frac{32}{\pi^3} \big)^2 e^{-0.2\pi^2} = 0.0740$, và $\int_0^1 u_x^2 \, dx = \pi^2 \cdot 0.0740 = 0.730$. Chặn thứ nhất gần như sắc, vì $g$ gần như là một bội của $\sin \pi x$. Chặn thứ hai an toàn, với một thừa số dư $3.7$.
:::

Với thành cách nhiệt, $\partial_\nu u = 0$, giá trị trung bình của $u$ là hằng số. Vậy năng lượng chỉ giảm về $0$ nếu giá trị trung bình này bằng $0$ (@exr:pne-insulated).

::: check chk:pne-heat
1. Một khối lập phương cạnh $a$ có bề mặt ở nhiệt độ $0$. Tốc độ suy giảm của $\lVert u \rVert^2$ bằng bao nhiêu? Tốc độ đó thay đổi thế nào nếu $a$ tăng gấp đôi?
2. Cho $u_t = \Delta u + 3u$ trên $U$ với $u = 0$ trên $\partial U$. Với những $\lambda_1$ nào thì phương pháp năng lượng chứng minh được $u \to 0$ trong $L^2(U)$?
3. Trong @eq:pne-heat-balance, tính chất $D$ không tăng được dùng ở đâu?
:::
