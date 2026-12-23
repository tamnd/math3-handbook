---
title: Bài tập
source: content/N2-multivariable-calculus/03-curves/exercises.md
source_hash: "ba1061ff"
translator: agent
reviewed_by: ""
---

::: exercise exr:cur-lengths-practice {level=1}
Tìm độ dài của mỗi đường cong.

1. Đường đinh ốc $(2\cos t, 2\sin t, t)$ với $0 \le t \le 4\pi$.
2. Đường cong $(t^2, t^3)$ với $0 \le t \le 1$.
3. Đồ thị của $y = \cosh x$ với $0 \le x \le 1$.
:::

::: exercise exr:cur-velocity-practice {level=1}
1. Tìm vận tốc và tốc độ của [đường bậc ba xoắn]{.idx} $(t, t^2, t^3)$, chứng minh rằng nó chính quy, và tìm tiếp tuyến của nó tại $t = 1$.
2. [Đường astroid]{.idx} là đường cong $(\cos^3 t, \sin^3 t)$ với $0 \le t \le 2\pi$. Tìm tốc độ của nó, các thời điểm mà tại đó nó không chính quy, và độ dài của nó.
:::

::: exercise exr:cur-curvature-practice {level=1}
Tìm độ cong của:

1. đồ thị của $y = e^x$ tại $x = 0$;
2. elip $x^2/9 + y^2/4 = 1$ tại các điểm $(3, 0)$ và $(0, 2)$;
3. đường bậc ba xoắn $(t, t^2, t^3)$ tại $t = 0$.
:::

::: exercise exr:cur-reparam-practice {level=1}
Tìm hàm độ dài cung của đường cong $(e^t\cos t, \, e^t\sin t, \, e^t)$ tính từ $t = 0$, và tham số hóa lại theo độ dài cung của nó.
:::

::: exercise exr:cur-regular-graph {level=2}
Cho $\boldsymbol{\gamma} = (x, y)$ là một đường cong phẳng chính quy lớp $C^1$ trên một khoảng mở $I$, và cho $t_0 \in I$ với $x'(t_0) \ne 0$. Chứng minh rằng có một khoảng mở $J \ni t_0$ trên đó $x$ đơn điệu thực sự. Chứng minh rằng vết của $\boldsymbol{\gamma}$ trên $J$ là đồ thị của một hàm $g$ lớp $C^1$ trên khoảng $x(J)$. Điều gì xảy ra khi $x'(t_0) = 0$?
:::

::: exercise exr:cur-unit-speed-unique {level=2}
Cho $\boldsymbol{\beta}_1$ là một đường cong tốc độ đơn vị và cho $\boldsymbol{\beta}_2 = \boldsymbol{\beta}_1 \circ \varphi$ là một tham số hóa lại của nó cũng có tốc độ đơn vị. Chứng minh rằng $\varphi(u) = u + c$ với mọi $u$ hoặc $\varphi(u) = -u + c$ với mọi $u$, với một hằng số $c$.
:::

::: exercise exr:cur-constant-curvature {level=2}
Cho $\boldsymbol{\beta}$ là một đường cong phẳng tốc độ đơn vị lớp $C^2$ trên một khoảng, với độ cong không đổi $\kappa_0 > 0$. Cho $k$ là độ cong có dấu @eq:cur-signed-curvature của nó và đặt $\mathbf{N} = J\mathbf{T}$.

1. Chứng minh rằng $\mathbf{N}' = -k\mathbf{T}$, và $k$ không đổi.
2. Chứng minh rằng $\mathbf{c} = \boldsymbol{\beta} + \mathbf{N}/k$ không đổi, và suy ra rằng $\boldsymbol{\beta}$ nằm trên một đường tròn bán kính $1/\kappa_0$.
:::

::: exercise exr:cur-graph-curvature {level=2}
Tìm độ cong của đồ thị của $y = \ln x$ như một hàm của $x > 0$. Tìm điểm mà tại đó độ cong lớn nhất, và các giới hạn của nó khi $x \to 0$ và khi $x \to \infty$.
:::

::: exercise exr:cur-polar-length {level=2}
Một đường cong ở [dạng cực]{.idx} là $\boldsymbol{\gamma}(\theta) = (f(\theta)\cos\theta, \, f(\theta)\sin\theta)$ với một hàm $f \ge 0$ lớp $C^1$.

1. Chứng minh rằng tốc độ của nó là $\sqrt{f(\theta)^2 + f'(\theta)^2}$.
2. Tìm độ dài của [đường hình tim]{.idx} $f(\theta) = 1 + \cos\theta$, $0 \le \theta \le 2\pi$.
:::

::: exercise exr:cur-circle-lean {level=2 lean=true}
Trong Mathlib, `HasDerivAt f f' t` nói rằng hàm `f` của một biến thực có đạo hàm `f'` tại `t`, và mặt phẳng có thể là kiểu tích `ℝ × ℝ`. Hãy chứng minh trong Lean rằng đường cong $t \mapsto (\cos t, \sin t)$ trong `ℝ × ℝ` có đạo hàm $(-\sin t, \cos t)$ tại mỗi $t$. Sau đó chứng minh rằng $(-\sin t)^2 + (\cos t)^2 = 1$, để tốc độ Euclid bằng 1.
:::

::: lean exr:cur-circle-lean
:::

::: exercise exr:cur-lipschitz-rectifiable {level=3}
Cho $f(t) = t^2\sin(1/t)$ với $t > 0$ và $f(0) = 0$, và cho $\boldsymbol{\gamma}(t) = (t, f(t))$ trên $[0, 1]$.

1. Chứng minh rằng $f$ khả vi trên $[0, 1]$ với $|f'| \le 3$, nhưng $f'$ không liên tục tại 0.
2. Chứng minh rằng $\boldsymbol{\gamma}$ khả trường với $L(\boldsymbol{\gamma}) \le \sqrt{10}$.
3. Giải thích vì sao cùng lập luận đó không áp dụng được cho đường cong của @ex:cur-non-rectifiable.
:::

::: exercise exr:cur-planar-torsion {level=3}
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị trong $\mathbb{R}^3$ lớp $C^3$ với $\kappa > 0$ nằm trong một mặt phẳng có vectơ pháp tuyến đơn vị $\mathbf{n}$. Chứng minh rằng $\mathbf{B} = \pm\mathbf{n}$ với cùng một dấu dọc theo cả đường cong, và suy ra rằng $\tau = 0$.
:::

::: exercise exr:cur-torsion-formula {level=3}
Cho $\boldsymbol{\gamma}$ là một đường cong chính quy trong $\mathbb{R}^3$ lớp $C^3$ với $\kappa > 0$, và cho $v$ là tốc độ của nó. Chứng minh rằng
$$ \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = v^3 \kappa \, \mathbf{B} \quad \text{và} \quad (\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'') \cdot \boldsymbol{\gamma}''' = v^6 \kappa^2 \tau , $$
và suy ra công thức @eq:cur-torsion-formula. Dùng nó để tìm độ xoắn của đường bậc ba xoắn $(t, t^2, t^3)$ tại $t = 0$.
:::

::: exercise exr:cur-osculating-contact {level=3}
Cho $\boldsymbol{\beta}$ là một đường cong phẳng tốc độ đơn vị lớp $C^3$ với $\kappa(0) > 0$. Với $\rho > 0$ cho $C_\rho$ là đường tròn bán kính $\rho$ với tâm $\mathbf{c} = \boldsymbol{\beta}(0) + \rho\mathbf{N}(0)$. Nó tiếp xúc với đường cong tại $\boldsymbol{\beta}(0)$. Đặt $g(s) = \lVert \boldsymbol{\beta}(s) - \mathbf{c} \rVert^2 - \rho^2$.

1. Chứng minh rằng $g(s) = (1 - \rho\kappa(0)) s^2 + O(s^3)$ khi $s \to 0$.
2. Suy ra rằng khoảng cách từ $\boldsymbol{\beta}(s)$ tới $C_\rho$ có cấp $s^3$ hoặc nhỏ hơn với đường tròn mật tiếp $\rho = 1/\kappa(0)$, và có cấp đúng bằng $s^2$ với mọi $\rho$ khác.
:::

::: exercise exr:cur-polygon-error {level=3 compute=true}
Cho $p_n = 2n\sin(\pi/n)$ là chu vi của $n$-giác đều nội tiếp đường tròn đơn vị.

1. Chứng minh rằng $2\pi - p_n = \pi^3/(3n^2) + O(n^{-4})$.
2. Chạy @alg:arc-length cho đường tròn đơn vị với $m = 8, 16, 32, 64$, và kiểm tra rằng $m^2$ nhân với sai số của độ dài đường gấp khúc dần tới $\pi^3/3 \approx 10.34$.
3. Làm tương tự với bảng cho elip trong @sec:cur-arc-length. Ở đó $m^2$ nhân với sai số có xấp xỉ không đổi không?
:::

::: exercise exr:cur-four-vertex {level=4 source=mukhopadhyaya1909}
Một [đỉnh]{.idx} của một đường cong phẳng lớp $C^3$ là một điểm mà tại đó đạo hàm của độ cong có dấu bằng 0.

1. Chứng minh rằng một elip không phải là đường tròn có đúng bốn đỉnh, là các đầu mút của các trục của nó.
2. Cho $\boldsymbol{\beta}$ là một đường cong phẳng đóng tốc độ đơn vị có độ dài $L$ với $k > 0$, có vết bao một miền lồi. Chứng minh rằng $\int_0^L k'(s) \, ds = 0$ và $\int_0^L k'(s) \, \boldsymbol{\beta}(s) \, ds = \mathbf{0}$.
3. Hãy chứng minh [định lý bốn đỉnh]{.idx}: một đường cong như vậy có ít nhất bốn đỉnh.
:::
