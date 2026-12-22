---
title: "Bài tập"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/exercises.md
source_hash: "1425d7d3"
translator: agent
reviewed_by: ""
---

::: exercise exr:rgeo-cone {level=1}
Một mặt nón trong $\mathbb{R}^3$ bỏ đi đỉnh là một hình quạt phẳng có góc $\beta < 2\pi$ với hai cạnh được dán vào nhau.

1. Mô tả các đường trắc địa không đi vào đỉnh. Chứng minh rằng phần của hình quạt mà một đường trắc địa như vậy đi qua có tổng góc là $\pi$.
2. Nó tự cắt bao nhiêu lần với $\beta = 200^\circ$, $90^\circ$ và $50^\circ$?
:::

::: exercise exr:rgeo-half-circle {level=1}
Tìm đường trắc địa của nửa mặt phẳng từ $(0, 1)$ đến $(1, 1)$ và độ dài của nó.
:::

::: exercise exr:rgeo-parallels {level=1}
Những đường tròn $r = \text{const}$ nào là đường trắc địa đối với mêtric $dr^2 + f(r)^2 d\theta^2$? Hãy liệt kê chúng với mặt xuyến có $f = 2 + \cos r$ và với mặt dây xích có $f = \sqrt{1 + r^2}$.
:::

::: exercise exr:rgeo-product {level=1}
Chứng minh rằng các đường trắc địa của một tích $M \times N$ là các cặp gồm một đường trắc địa của $M$ và một đường trắc địa của $N$. Các đường trắc địa của $S^2 \times \mathbb{R}$ là gì? Những đường nào trong số đó là đóng?
:::

::: exercise exr:rgeo-cylinder {level=2}
1. Chứng minh rằng mặt trụ $x^2 + y^2 = \rho^2$ trong $\mathbb{R}^3$ có bán kính đơn ánh $\pi\rho$.
2. Cho $M = \mathbb{R} \times S^1$ với mêtric $dr^2 + e^{-2r} d\theta^2$. Chứng minh rằng mọi đường trắc địa xác định với mọi thời gian, và rằng $\operatorname{inj}(r, \theta) \le \pi e^{-r}$. Vậy $\operatorname{inj}(M) = 0$.

Gợi ý cho câu 2: phép phản xạ $\theta \mapsto -\theta$ cố định $(r, 0)$ và $(r, \pi)$.
:::

::: exercise exr:rgeo-reparametrize {level=2}
Cho $c \colon I \to M$ là một đường cong với $c' \ne 0$ ở mọi nơi.

1. Chứng minh rằng $c = \gamma \circ \tau$ với một đường trắc địa $\gamma$ và một hàm $\tau$ có $\tau' > 0$ khi và chỉ khi $D_t c' = \lambda c'$ với một hàm $\lambda$ trên $I$.
2. Tìm $\lambda$ cho nửa đường tròn $c(t) = (\cos t, \sin t)$, $0 < t < \pi$, trong nửa mặt phẳng.
:::

::: exercise exr:rgeo-parallel-gradient {level=2}
Cho $f$ là một hàm trơn trên một đa tạp liên thông $M$ có gradient song song.

1. Chứng minh rằng $f(\gamma(t)) = f(\gamma(0)) + t \, df(\gamma'(0))$ với mỗi đường trắc địa $\gamma$.
2. Cho $f$ không phải là hàm hằng. Chứng minh rằng mỗi tập mức của $f$ là một đa tạp con hoàn toàn trắc địa.
3. Chứng minh rằng $f$ là hàm hằng nếu $M$ compact.
:::

::: exercise exr:rgeo-nearest {level=2}
Cho $S \subset M$ là một đa tạp con nhúng và $p \notin S$. Giả sử $q \in S$ là một điểm gần $p$ nhất, và $d(p, q) < \operatorname{inj}(p)$.

1. Chứng minh rằng đường trắc địa ngắn nhất từ $p$ đến $q$ vuông góc với $S$ tại $q$.
2. Tìm mọi điểm của parabol $y = x^2$ gần $(0, 1)$ nhất, và mọi đường thẳng từ $(0, 1)$ gặp parabol theo góc vuông.
:::

::: exercise exr:rgeo-one-parameter {level=2}
Chứng minh @prop:rgeo-lie-group lần thứ hai, không dùng công thức nào cho $\nabla$.

1. Cho $X$ là một trường Killing có độ dài $|X|$ không đổi. Chứng minh rằng các đường cong tích phân của $X$ là các đường trắc địa.
2. Chứng minh rằng một trường bất biến trái trên $G$ với một mêtric song bất biến là một trường như vậy.
:::

::: exercise exr:rgeo-affine {level=3}
Cho $\varphi \colon M \to N$ là một vi phôi giữa các đa tạp liên thông, biến liên thông Levi-Civita của $M$ thành liên thông của $N$: $d\varphi(\nabla_X Y) = \nabla_{d\varphi X} (d\varphi Y)$. Giả sử $d\varphi_p$ bảo toàn tích trong tại một điểm $p$. Chứng minh rằng $\varphi$ là một phép đẳng cự. Cho một ví dụ trong đó điều kiện cuối cùng không đúng và $\varphi$ không phải là phép đẳng cự.
:::

::: exercise exr:rgeo-isometry-groups {level=3}
Dùng @thm:rgeo-isometry-rigidity để tìm mọi phép đẳng cự.

1. Mỗi phép đẳng cự của $\mathbb{R}^n$ là $x \mapsto Ax + b$ với $A \in \mathrm{O}(n)$.
2. Mỗi phép đẳng cự của $S^n$ là thu hẹp của một phần tử của $\mathrm{O}(n + 1)$.
3. Mỗi phép đẳng cự của $\mathbb{H}^n$ là thu hẹp của một ánh xạ tuyến tính của $\mathbb{R}^{n,1}$ bảo toàn dạng Lorentz và tầng $\mathbb{H}^n$.
:::

::: exercise exr:rgeo-point-symmetry {level=3}
Cho $p$ là một điểm của $S^n$ hoặc của $\mathbb{CP}^n$.

1. Tìm một phép đẳng cự $s_p$ với $s_p(p) = p$ và đạo hàm $-1$ tại $p$. Vì sao chỉ có một phép như vậy?
2. Tìm các điểm bất động của $s_p$ và số chiều của các thành phần của tập này.
3. Giả sử một đa tạp liên thông $M$ có một phép đẳng cự như vậy tại mỗi điểm của nó. Chứng minh rằng $\mathcal{E} = TM$: mỗi đường trắc địa xác định với mọi thời gian.
:::

::: exercise exr:rgeo-euler {level=3}
Cho $E_1, E_2, E_3$ là các trường bất biến trái trên $\mathrm{SO}(3)$ với $[E_1, E_2] = E_3$, $[E_2, E_3] = E_1$ và $[E_3, E_1] = E_2$. Với các số $I_1, I_2, I_3 > 0$, lấy mêtric mà theo đó chúng vuông góc với nhau và $|E_i|^2 = I_i$. Cho $\gamma' = \sum_i \omega_i(t) E_i$ dọc theo một đường cong $\gamma$.

1. Chứng minh rằng $\langle \nabla_X X, Y \rangle = \langle [Y, X], X \rangle$ với $X$ và $Y$ bất biến trái.
2. Chứng minh rằng $\gamma$ là một đường trắc địa khi và chỉ khi
$$ I_1 \omega_1' = (I_2 - I_3) \, \omega_2 \omega_3 , \qquad I_2 \omega_2' = (I_3 - I_1) \, \omega_3 \omega_1 , \qquad I_3 \omega_3' = (I_1 - I_2) \, \omega_1 \omega_2 . $$
Đây là các phương trình Euler cho một vật rắn quay mà không có mômen lực bên ngoài. Các số $I_i$ là các mômen quán tính của nó.
3. Chứng minh rằng $\sum I_i \omega_i^2$ và $\sum I_i^2 \omega_i^2$ không đổi. Với những $X$ nào thì $\exp(tX)$ là một đường trắc địa, nếu ba số $I_i$ khác nhau?
:::

::: exercise exr:rgeo-distance {level=3}
Khoảng cách $d$ xác định mêtric.

1. Cho $c$ là một đường cong với $c(0) = p$ và $c'(0) = v$. Chứng minh trong tọa độ chuẩn tắc rằng $d(p, c(t))/|t| \to |v|$ khi $t \to 0$.
2. Chứng minh rằng $f(q) = \frac12 d(p, q)^2$ trơn gần $p$ và $\operatorname{Hess} f$ tại $p$ là tích trong của $T_pM$.
:::

::: exercise exr:rgeo-ellipsoid-jacobi {level=4 source=jacobi1866}
Định lý Jacobi [@jacobi1866]: các đường trắc địa của một ellipsoid có thể được tìm bằng các tích phân. Cho $a > b > c > 0$. Trên ellipsoid $\frac{x^2}{a} + \frac{y^2}{b} + \frac{z^2}{c} = 1$, dùng các tọa độ $u \in (b, a)$ và $v \in (c, b)$ với
$$ x^2 = \frac{a (a - u)(a - v)}{(a - b)(a - c)} , \qquad y^2 = \frac{b (u - b)(b - v)}{(a - b)(b - c)} , \qquad z^2 = \frac{c (u - c)(v - c)}{(a - c)(b - c)} . $$

1. Chứng minh rằng mêtric là $(u - v)\big( A(u) \, du^2 + B(v) \, dv^2 \big)$ với
$$ A(u) = \frac{u}{4 (a - u)(u - b)(u - c)} , \qquad B(v) = \frac{v}{4 (a - v)(b - v)(v - c)} . $$
2. Cho $\gamma$ là một đường trắc địa có tốc độ đơn vị của một mêtric như vậy với $u > v$. Chứng minh rằng $\kappa = u - (u - v)^2 A \, u'^2$ không đổi, và $\kappa = v + (u - v)^2 B \, v'^2$.
3. Chứng minh rằng $\sqrt{A/(u - \kappa)} \, du = \pm \sqrt{B/(\kappa - v)} \, dv$ dọc theo $\gamma$, ở nơi $u' \ne 0$ và $v' \ne 0$. Vậy các biến tách được.
:::

::: exercise exr:rgeo-all-closed {level=4 source=besse1978}
Đây là một mặt cầu không tròn mà mọi đường trắc địa đều đóng [@besse1978]. Cho $h \colon [-1, 1] \to (-1, 1)$ trơn và lẻ với $h(1) = 0$. Trên $S^2$, với $0 < r < \pi$, lấy
$$ g = (1 + h(\cos r))^2 dr^2 + \sin^2 r \, d\theta^2 . $$

1. Chứng minh rằng $g$ mở rộng được thành một mêtric trơn trên $S^2$.
2. Chứng minh rằng $c = \sin^2 r \, \theta'$ không đổi dọc theo một đường trắc địa. Cho $0 < |c| < 1$ với tốc độ $1$. Khi đó $r$ tăng và giảm giữa những giá trị nào?
3. Tính độ thay đổi của $\theta$ và độ dài giữa một giá trị nhỏ nhất và giá trị lớn nhất kế tiếp của $r$. Kết luận rằng mọi đường trắc địa đều đóng với độ dài $2\pi$.
4. Tính độ cong Gauss tại xích đạo và tại một cực với $h(x) = \frac12 (x - x^3)$.
:::

::: exercise exr:rgeo-twenty-pairs {level=2 compute=true}
Lấy ellipsoid với các bán trục $1$, $1.5$ và $2$, với trục thứ ba đi qua các cực. Với $i = 1, \dots, 20$, gọi $\{t\}$ là phần lẻ của $t$, và lấy các điểm có tọa độ
$$ p = \Big( \frac{\pi}{3} \big( 1 + \{i \sqrt2 + \tfrac12\} \big) , \, 2\pi \{i \sqrt3 + \tfrac12\} \Big) , \qquad q = \Big( \frac{\pi}{3} \big( 1 + \{i \sqrt5 + \tfrac12\} \big) , \, \theta(p) + \pi \{i \sqrt7 + \tfrac12\} \Big) . $$
Gói chương trình có `Ellipsoid`, `Shoot` và `Shortest`.

1. Tìm đường trắc địa ngắn nhất từ $p$ đến $q$ mà phương pháp bắn cho với mười hướng xuất phát. Dùng $q$ cả với $\theta - 2\pi$. Vì sao?
2. Chương trình chứng minh điều gì về $d(p, q)$, và nó không chứng minh điều gì?
:::

::: exercise exr:rgeo-lean {level=2 lean=true}
Trong $\mathbb{R}^n$, cho $v$ là vận tốc của một đường cong và $a$ là gia tốc của nó. Chứng minh trong Lean: nếu $a(t)$ vuông góc với $v(t)$ với mọi $t$, thì $|v|$ không đổi.

```lean
example {n : ℕ} (v a : ℝ → EuclideanSpace ℝ (Fin n)) (hv : ∀ t, HasDerivAt v (a t) t)
    (h : ∀ t, inner ℝ (v t) (a t) = 0) (t : ℝ) : ‖v t‖ = ‖v 0‖ := by
  sorry
```
:::
