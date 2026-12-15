---
title: Lời giải
source: content/N2-multivariable-calculus/03-curves/solutions.md
source_hash: "f92cd9a7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cur-parametrized
1. $\boldsymbol{\gamma}'(t) = e^t(\cos t - \sin t, \, \sin t + \cos t)$. Bình phương của tốc độ là $e^{2t}\big((\cos t - \sin t)^2 + (\sin t + \cos t)^2\big) = 2e^{2t}$, nên tốc độ là $\sqrt{2}\,e^t > 0$, và đường cong chính quy.
2. Tại $t = \pi/2$ điểm là $(0, 1, \pi/2)$ và vận tốc là $(-1, 0, 1)$. Tiếp tuyến là $\{(0, 1, \pi/2) + u(-1, 0, 1) : u \in \mathbb{R}\}$.
:::

::: answer chk:cur-arc-length
1. Theo câu tự kiểm tra thứ nhất của @sec:cur-parametrized tốc độ là $\sqrt{2}\,e^t$, nên độ dài là $\int_0^1 \sqrt{2}\,e^t \, dt = \sqrt{2}(e - 1) \approx 2.43$.
2. Với đoạn thẳng $\mathbf{p} + t(\mathbf{q} - \mathbf{p})$ mỗi cạnh của một đường gấp khúc có độ dài $(t_i - t_{i-1})\lVert \mathbf{q} - \mathbf{p} \rVert$, và tổng là $\lVert \mathbf{q} - \mathbf{p} \rVert = L$ với mọi $P$. Với một phần tư đường tròn $(\cos t, \sin t)$, $0 \le t \le \pi/2$, phân hoạch $\{0, \pi/2\}$ cho $\sqrt{2} < \pi/2$.
:::

::: answer chk:cur-arc-parameter
1. Tốc độ là $\sqrt{9\sin^2 t + 9\cos^2 t + 16} = 5$, nên $s = 5t$ và $\boldsymbol{\beta}(s) = (3\cos(s/5), \, 3\sin(s/5), \, 4s/5)$.
2. Ở đây $\boldsymbol{\gamma} = \mathbf{c} \circ \varphi$ với $\varphi(t) = t^2$, một song ánh lớp $C^1$ của $[0, \infty)$. Nhưng $\varphi'(0) = 0$, nên nó không phải là một tham số hóa lại theo nghĩa của @def:reparametrization trên $[0, \infty)$; nó là một tham số hóa lại trên $(0, \infty)$. Vận tốc $2t(-\sin t^2, \cos t^2)$ bằng $\mathbf{0}$ tại $t = 0$, nên $\boldsymbol{\gamma}$ không chính quy.
:::

::: answer chk:cur-curvature
1. Với $f = \ln$, $f'(1) = 1$ và $f''(1) = -1$, nên $\kappa = 1/2^{3/2} = 1/(2\sqrt{2})$ và $\rho = 2\sqrt{2}$. Đồ thị uốn sang phải, xuống dưới, nên $\mathbf{N} = (1, -1)/\sqrt{2}$, và đường tròn mật tiếp có tâm $(1, 0) + 2\sqrt{2}\,(1, -1)/\sqrt{2} = (3, -2)$ và bán kính $2\sqrt{2}$.
2. $\boldsymbol{\gamma}' = (-\sin t, \cos t, 1)$, $\boldsymbol{\gamma}'' = (-\cos t, -\sin t, 0)$ và $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (\sin t, -\cos t, 1)$, có chuẩn $\sqrt{2}$. Vậy $\kappa = \sqrt{2}/(\sqrt{2})^3 = 1/2$, như trong @ex:cur-helix-frenet với $r = c = 1$.
:::

::: answer chk:cur-frenet
1. Với $r = c = 1$ và $w = \sqrt{2}$ trong @ex:cur-helix-frenet, tại $t = 0$: $\mathbf{T} = (0, 1, 1)/\sqrt{2}$, $\mathbf{N} = (-1, 0, 0)$, $\mathbf{B} = (0, -1, 1)/\sqrt{2}$, và $\kappa = \tau = 1/2$.
2. Theo các phương trình Frenet $\mathbf{N}' = -\kappa\mathbf{T} + \tau\mathbf{B}$, nên $\tau\mathbf{B} = \mathbf{0}$ và $\tau = 0$. Theo @prop:cur-torsion-zero-planar đường cong nằm trong một mặt phẳng.
:::

::: answer chk:cur-circle
1. Cung là một phần tư của đường tròn bán kính 3, nên độ dài của nó là $3 \cdot \pi/2 = 3\pi/2 \approx 4.71$.
2. $p_4 = 8\sin(\pi/4) = 4\sqrt{2} \approx 5.66$, nhỏ hơn $2\pi \approx 6.28$.
:::

## Bài tập

::: solution exr:cur-lengths-practice
1. Tốc độ là $\sqrt{4\sin^2 t + 4\cos^2 t + 1} = \sqrt{5}$, nên độ dài là $4\pi\sqrt{5} \approx 28.1$.
2. Vận tốc là $(2t, 3t^2)$ và tốc độ là $\sqrt{4t^2 + 9t^4} = t\sqrt{4 + 9t^2}$ với $t \ge 0$. Với phép đổi biến $u = 4 + 9t^2$,
$$ \int_0^1 t\sqrt{4 + 9t^2} \, dt = \Big[ \tfrac{1}{27}(4 + 9t^2)^{3/2} \Big]_0^1 = \frac{13\sqrt{13} - 8}{27} \approx 1.44 . $$
3. Tốc độ của $(x, \cosh x)$ là $\sqrt{1 + \sinh^2 x} = \cosh x$, nên độ dài là $\sinh 1 \approx 1.18$.
:::

::: solution exr:cur-velocity-practice
1. Vận tốc là $(1, 2t, 3t^2)$ và tốc độ là $\sqrt{1 + 4t^2 + 9t^4}$. Tọa độ thứ nhất của vận tốc bằng 1, nên đường cong chính quy. Tại $t = 1$ tiếp tuyến là $\{(1, 1, 1) + u(1, 2, 3) : u \in \mathbb{R}\}$.
2. Vận tốc là $(-3\cos^2 t \sin t, \, 3\sin^2 t\cos t) = 3\sin t\cos t \, (-\cos t, \sin t)$, nên tốc độ là $3|\sin t\cos t| = \tfrac{3}{2}|\sin 2t|$. Nó bằng 0 với $t = 0, \pi/2, \pi, 3\pi/2, 2\pi$, tại bốn điểm $(\pm 1, 0)$ và $(0, \pm 1)$. Tại đó đường cong không chính quy, và vết của nó có các điểm lùi. Độ dài là
$$ \int_0^{2\pi} \tfrac{3}{2}|\sin 2t| \, dt = 4\int_0^{\pi/2} \tfrac{3}{2}\sin 2t \, dt = 4 \cdot \tfrac{3}{2} = 6 . $$
:::

::: solution exr:cur-curvature-practice
1. Với $f = \exp$, $f'(0) = f''(0) = 1$, nên theo @eq:cur-curvature-graph $\kappa = 1/2^{3/2} = \sqrt{2}/4 \approx 0.354$.
2. Với $a = 3$ và $b = 2$ trong @ex:cur-curvature-examples, độ cong là $a/b^2 = 3/4$ tại $(3, 0)$ và $b/a^2 = 2/9$ tại $(0, 2)$.
3. $\boldsymbol{\gamma}'(0) = (1, 0, 0)$ và $\boldsymbol{\gamma}''(0) = (0, 2, 0)$, với tích có hướng $(0, 0, 2)$. Theo @eq:cur-curvature-space, $\kappa = 2/1^3 = 2$.
:::

::: solution exr:cur-reparam-practice
Vận tốc là $e^t(\cos t - \sin t, \, \sin t + \cos t, \, 1)$, và bình phương của tốc độ là $e^{2t}(2 + 1)$, nên tốc độ là $\sqrt{3}\,e^t$. Hàm độ dài cung là $s(t) = \int_0^t \sqrt{3}\,e^u \, du = \sqrt{3}(e^t - 1)$, với hàm ngược $t = \ln(1 + s/\sqrt{3})$ với $s > -\sqrt{3}$. Đặt $q = 1 + s/\sqrt{3}$. Khi đó
$$ \boldsymbol{\beta}(s) = \big( q\cos\ln q, \ q\sin\ln q, \ q \big) . $$
:::

::: solution exr:cur-regular-graph
Vì $x'$ liên tục và $x'(t_0) \ne 0$, có một khoảng mở $J \ni t_0$ trên đó $x'$ cùng dấu với $x'(t_0)$. Theo định lý giá trị trung bình $x$ đơn điệu thực sự trên $J$, nên nó là một song ánh từ $J$ lên $x(J)$, là một khoảng mở theo định lý giá trị trung gian. Theo @thm:inverse-derivative hàm ngược $x^{-1}$ khả vi với đạo hàm $1/x'(x^{-1}(u))$, là một hàm liên tục. Vậy $g = y \circ x^{-1}$ thuộc lớp $C^1$ trên $x(J)$ theo quy tắc dây chuyền. Với $t \in J$ ta có $\boldsymbol{\gamma}(t) = (x(t), g(x(t)))$, nên vết trên $J$ là đồ thị của $g$.

Nếu $x'(t_0) = 0$, thì $y'(t_0) \ne 0$, vì đường cong chính quy. Cùng lập luận đó với vai trò của $x$ và $y$ đổi cho nhau cho thấy gần $t_0$ vết là một đồ thị $x = h(y)$ của một hàm lớp $C^1$.
:::

::: solution exr:cur-unit-speed-unique
Theo quy tắc dây chuyền, $1 = \lVert \boldsymbol{\beta}_2'(u) \rVert = |\varphi'(u)| \, \lVert \boldsymbol{\beta}_1'(\varphi(u)) \rVert = |\varphi'(u)|$. Vậy $\varphi'(u) = \pm 1$ với mọi $u$. Hàm $\varphi'$ liên tục trên một khoảng và chỉ nhận các giá trị $1$ và $-1$, nên theo định lý giá trị trung gian nó không đổi. Nếu $\varphi' = 1$, thì $\varphi(u) - u$ có đạo hàm bằng 0, và nó là một hằng số $c$ theo @prop:zero-derivative-constant. Nếu $\varphi' = -1$, điều tương tự đúng với $\varphi(u) + u$.
:::

::: solution exr:cur-constant-curvature
1. Ánh xạ $J$ tuyến tính với $J(J\mathbf{v}) = -\mathbf{v}$. Theo @eq:cur-signed-curvature, $\mathbf{N}' = J\mathbf{T}' = J(kJ\mathbf{T}) = -k\mathbf{T}$. Hàm $k = x'y'' - y'x''$ liên tục và $|k| = \kappa_0$, nên $k$ chỉ nhận các giá trị $\pm\kappa_0$. Theo định lý giá trị trung gian nó không đổi.
2. Vì $k$ là một hằng số khác 0, $\mathbf{c}' = \mathbf{T} + \mathbf{N}'/k = \mathbf{T} - \mathbf{T} = \mathbf{0}$, và $\mathbf{c}$ không đổi theo @prop:zero-derivative-constant áp dụng cho từng tọa độ. Khi đó $\lVert \boldsymbol{\beta}(s) - \mathbf{c} \rVert = \lVert \mathbf{N}(s) \rVert / |k| = 1/\kappa_0$ với mọi $s$. Vậy đường cong nằm trên đường tròn tâm $\mathbf{c}$ bán kính $1/\kappa_0$.
:::

::: solution exr:cur-graph-curvature
Với $f = \ln$, $f'(x) = 1/x$ và $f''(x) = -1/x^2$. Theo @eq:cur-curvature-graph,
$$ \kappa(x) = \frac{1/x^2}{(1 + 1/x^2)^{3/2}} = \frac{x}{(1 + x^2)^{3/2}} . $$
Đạo hàm là $\kappa'(x) = (1 + x^2)^{-5/2}\big((1 + x^2) - 3x^2\big) = (1 - 2x^2)(1 + x^2)^{-5/2}$. Nó dương với $x < 1/\sqrt{2}$ và âm với $x > 1/\sqrt{2}$. Vậy độ cong lớn nhất tại điểm $(1/\sqrt{2}, \, -\tfrac{1}{2}\ln 2)$, tại đó $\kappa = 2/(3\sqrt{3}) \approx 0.385$. Khi $x \to 0$ và khi $x \to \infty$ độ cong dần tới 0: gần 0 đồ thị gần như là một đường thẳng đứng, và ở xa nó gần như nằm ngang.
:::

::: solution exr:cur-polar-length
1. Vận tốc là $(f'\cos\theta - f\sin\theta, \ f'\sin\theta + f\cos\theta)$. Khi ta bình phương và cộng lại, các số hạng chéo $\mp 2ff'\sin\theta\cos\theta$ triệt tiêu, và phần còn lại là $f'^2(\cos^2\theta + \sin^2\theta) + f^2(\sin^2\theta + \cos^2\theta) = f^2 + f'^2$.
2. Với $f = 1 + \cos\theta$, $f^2 + f'^2 = 1 + 2\cos\theta + \cos^2\theta + \sin^2\theta = 2 + 2\cos\theta = 4\cos^2(\theta/2)$. Vậy tốc độ là $2|\cos(\theta/2)|$ và độ dài là
$$ \int_0^{2\pi} 2\left|\cos\tfrac{\theta}{2}\right| d\theta = 4\int_0^{\pi} |\cos u| \, du = 8 . $$
:::

::: solution exr:cur-circle-lean
Đạo hàm của một cặp là cặp các đạo hàm, và Mathlib có đạo hàm của cosin và sin:

```lean
example (t : ℝ) :
    HasDerivAt (fun t => (Real.cos t, Real.sin t)) (-Real.sin t, Real.cos t) t :=
  (Real.hasDerivAt_cos t).prod (Real.hasDerivAt_sin t)

example (t : ℝ) : (-Real.sin t) ^ 2 + Real.cos t ^ 2 = 1 := by
  rw [neg_sq]
  exact Real.sin_sq_add_cos_sq t
```

Chứng minh thứ nhất đi theo @def:cur-velocity: `HasDerivAt.prod` ghép các đạo hàm của hai tọa độ. Chứng minh thứ hai là @prop:sin-sq-add-cos-sq sau khi `neg_sq` bỏ dấu trừ. Lưu ý rằng Mathlib cho `ℝ × ℝ` chuẩn max, nên chuẩn của vận tốc ở đó là $\max(|\sin t|, |\cos t|)$ chứ không phải 1. Mặt phẳng Euclid của sách này là `EuclideanSpace ℝ (Fin 2)`.
:::

::: hint exr:cur-lipschitz-rectifiable
1. Tại 0 dùng $|f(t)/t| \le t$. Với $t > 0$, $f'(t) = 2t\sin(1/t) - \cos(1/t)$, và tại $t = 1/(2k\pi)$ giá trị này là $-1$.
2. Theo định lý giá trị trung bình $|f(t) - f(u)| \le 3|t - u|$, nên mỗi cạnh của một đường gấp khúc nội tiếp có độ dài nhiều nhất là $\sqrt{1 + 9}\,(t_i - t_{i-1})$.
3. Với $t\sin(1/t)$ đạo hàm $\sin(1/t) - \cos(1/t)/t$ không bị chặn, và không có cận $|f(t) - f(u)| \le M|t - u|$.
:::

::: hint exr:cur-planar-torsion
Lấy đạo hàm hai lần $(\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)) \cdot \mathbf{n} = 0$ để được $\mathbf{T} \cdot \mathbf{n} = 0$ và $\mathbf{N} \cdot \mathbf{n} = 0$. Khi đó $\mathbf{n}$ trực giao với $\mathbf{T}$ và $\mathbf{N}$, nên $\mathbf{B} \cdot \mathbf{n} = \pm 1$. Đây là một hàm liên tục trên một khoảng, nên nó không đổi, và $\mathbf{B}' = \mathbf{0}$.
:::

::: hint exr:cur-torsion-formula
Viết $\boldsymbol{\gamma}' = v\mathbf{T}$ và lấy đạo hàm bằng các phương trình Frenet, trong đó $d/dt = v \, d/ds$: $\boldsymbol{\gamma}'' = v'\mathbf{T} + v^2\kappa\mathbf{N}$, và thành phần theo $\mathbf{B}$ của $\boldsymbol{\gamma}'''$ là $v^3\kappa\tau\mathbf{B}$. Với đường bậc ba xoắn tại 0, $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (0, 0, 2)$ và $\boldsymbol{\gamma}''' = (0, 0, 6)$, nên $\tau = 12/4 = 3$.
:::

::: hint exr:cur-osculating-contact
Định lý Taylor cho từng tọa độ cho $\boldsymbol{\beta}(s) = \boldsymbol{\beta}(0) + s\mathbf{T}(0) + \tfrac{1}{2}s^2\kappa(0)\mathbf{N}(0) + O(s^3)$. Vậy $\boldsymbol{\beta}(s) - \mathbf{c} = s\mathbf{T}(0) + (\tfrac{1}{2}s^2\kappa(0) - \rho)\mathbf{N}(0) + O(s^3)$; hãy tính bình phương chuẩn của nó. Khoảng cách từ một điểm $\mathbf{x}$ tới $C_\rho$ là $\big| \lVert \mathbf{x} - \mathbf{c} \rVert - \rho \big| = |g| / (\lVert \mathbf{x} - \mathbf{c} \rVert + \rho)$, và mẫu số gần bằng $2\rho$.
:::

::: hint exr:cur-polygon-error
1. Dùng $\sin x = x - x^3/6 + O(x^5)$ với $x = \pi/n$.
2. Chạy @alg:arc-length cho $\mathbf{c}(t) = (\cos t, \sin t)$ trên $[0, 2\pi]$. Với $m$ bước bằng nhau đường gấp khúc là $m$-giác đều, và sai số là $2\pi - p_m$.
3. Từ bảng, $m^2$ nhân với sai số xấp xỉ $15.3$, $15.9$, $15.9$ và $15.9$. Quy tắc tổng quát là một dây cung của một mảnh có độ dài cung $\Delta s$ ngắn hơn mảnh đó khoảng $\kappa^2(\Delta s)^3/24$, điều này cho sai số khoảng $\tfrac{h^2}{24}\int_a^b \kappa^2 v^3 \, dt$ với một đường cong lớp $C^3$.
:::

::: hint exr:cur-four-vertex
1. Với @ex:cur-curvature-examples, $\kappa' = 0$ đúng tại những nơi đạo hàm của $a^2\sin^2 t + b^2\cos^2 t$, tức là $2(a^2 - b^2)\sin t\cos t$, bằng 0.
2. Hàm $k$ tuần hoàn, nên tích phân thứ nhất bằng 0. Với tích phân thứ hai hãy tích phân từng phần: $\int_0^L k'\boldsymbol{\beta} \, ds = -\int_0^L k\mathbf{T} \, ds = \int_0^L \mathbf{N}' \, ds = \mathbf{0}$, vì $\mathbf{N}' = -k\mathbf{T}$ như trong @exr:cur-constant-curvature.
3. Hàm liên tục $k$ có giá trị lớn nhất và giá trị nhỏ nhất trên đường cong đóng, nên có ít nhất hai đỉnh. Nếu $k' = 0$ trên cả một cung, có vô số đỉnh. Nếu không, $k'$ đổi dấu một số chẵn lần dọc theo đường cong đóng. Giả sử nó chỉ đổi dấu tại hai điểm. Đường thẳng qua hai điểm đó cắt đường cong lồi thành hai cung, và trên mỗi cung $k'$ có một dấu. Chọn $\mathbf{a}$ và $c$ sao cho $\mathbf{a} \cdot \boldsymbol{\beta}(s) + c$ cùng dấu với $k'(s)$ với mọi $s$. Khi đó tích phân $\int_0^L k'(s)(\mathbf{a} \cdot \boldsymbol{\beta}(s) + c) \, ds$ dương, nhưng phần 2 nói rằng nó bằng 0. Vậy $k'$ đổi dấu ít nhất bốn lần. Mukhopadhyaya đã chứng minh định lý này năm 1909 [@mukhopadhyaya1909].
:::
