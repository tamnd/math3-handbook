---
title: "Bài tập"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/exercises.md
source_hash: "de0edfeb"
translator: agent
reviewed_by: ""
---

::: exercise exr:lagm-cart {level=1}
Một chiếc xe có khối lượng $m_0$ lăn trên một đường ray nằm ngang không ma sát. Một con lắc có độ dài $\ell$ với một quả nặng có khối lượng $m$ treo vào nó. Viết $L$ theo vị trí $x$ của xe và góc $q$, và các phương trình Lagrange. Đại lượng nào là hằng số?
:::

::: exercise exr:lagm-torus {level=1}
Chứng tỏ rằng $(\theta_1, \theta_2) \mapsto (\mathbf{X}_1, \mathbf{X}_2)$ của @eq:lagm-pendulum-charts cho một song ánh từ mặt xuyến $S^1 \times S^1$ lên không gian cấu hình của con lắc kép, trơn với nghịch đảo trơn.
:::

::: exercise exr:lagm-parabola {level=1}
Một hạt cườm có khối lượng $m$ trượt không ma sát trên sợi dây thép $y = kx^2$ trong một mặt phẳng thẳng đứng, với $y$ hướng lên trên. Viết $L$ trong tọa độ $x$ và tìm phương trình chuyển động.
:::

::: exercise exr:lagm-count {level=1}
Tìm số chiều của không gian cấu hình và chọn các tọa độ suy rộng.

1. Một thanh có độ dài cố định trong một mặt phẳng.
2. Một hạt cườm trên một sợi dây thép thẳng quay trong một mặt phẳng nằm ngang với một tốc độ quay cho trước.
3. Ba điểm trong không gian được nối bằng ba thanh.
:::

::: exercise exr:lagm-spherical {level=2}
Với con lắc cầu cho $\kappa = \sin^2\theta\,\varphi'$, một hằng số theo @eq:lagm-spherical, và cho $\kappa \ne 0$. Chứng tỏ rằng $\theta'' = -V'(\theta)$ với $V(\theta) = \frac{\kappa^2}{2\sin^2\theta} - \frac{g}{\ell}\cos\theta$. Tìm tốc độ quay $\varphi'$ của chuyển động có góc $\theta_0$ không đổi. Vì sao chuyển động này cần $\theta_0 < \pi/2$?
:::

::: exercise exr:lagm-atwood {level=2}
Hai khối lượng $m_1$ và $m_2$ treo ở hai đầu một sợi dây vắt qua một ròng rọc nhẹ không ma sát. Tìm gia tốc từ phương trình Lagrange. Rồi dùng @prop:lagm-constraint-force để tìm lực căng của sợi dây.
:::

::: exercise exr:lagm-gauge {level=2}
Chứng minh @prop:lagm-gauge.
:::

::: exercise exr:lagm-hoop {level=2}
Chứng minh @prop:lagm-hoop. Dùng @thm:phpl-energy cho các vị trí cân bằng không ổn định và @thm:lyap-stability cho các vị trí cân bằng ổn định. Xét cẩn thận trường hợp $\Omega^2 = g/R$.
:::

::: exercise exr:lagm-lorentz {level=2}
Chứng minh rằng @eq:lagm-charge-l có các phương trình Lagrange $m\mathbf{x}'' = e(\mathbf{E} + \mathbf{x}' \times \mathbf{B})$.
:::

::: exercise exr:lagm-leave-sphere {level=2}
Một điểm xuất phát gần như từ trạng thái nghỉ ở đỉnh của một quả cầu trơn nhẵn có bán kính $\ell$ và trượt xuống. Quả cầu có thể đẩy nhưng không thể kéo. Dùng @eq:lagm-tension để tìm góc tính từ đỉnh mà tại đó điểm rời quả cầu.
:::

::: exercise exr:lagm-coordinate-free {level=3}
Chứng minh @thm:lagm-coordinate-free. Bắt đầu với $\partial\tilde{v}^j/\partial v^i$ và $\frac{d}{dt}(\partial\tilde{q}^j/\partial q^i)$ cho $\tilde{q} = \tau(q)$, $\tilde{v} = D\tau(q)v$.
:::

::: exercise exr:lagm-rolling-disk {level=3}
Một cái đĩa dựng đứng có bán kính $r$ lăn không trượt trên một mặt phẳng. Vị trí của nó là $(x, y, \varphi, \psi)$ trong $M = \mathbb{R}^2 \times S^1 \times S^1$, với điểm tiếp xúc $(x, y)$, hướng lăn $\varphi$ và góc lăn $\psi$. Vậy $x' = r\psi'\cos\varphi$ và $y' = r\psi'\sin\varphi$.

1. Viết các vận tốc được phép thành một phân bố $\mathcal{D}$ có hạng $2$, và dùng @thm:frb-frobenius để chứng tỏ rằng nó không khả tích.
2. Chứng tỏ rằng một hàm trơn $f$ trên $M$ không đổi dọc theo mọi chuyển động được phép là hàm hằng. Vậy không phương trình nào giữa các vị trí suy ra từ sự lăn.
:::

::: exercise exr:lagm-foucault {level=3}
Suy ra @eq:lagm-foucault từ @eq:lagm-frame-equation. Rồi giải nó với $z = y_1 + iy_2$, và chứng tỏ rằng mặt phẳng dao động quay với tốc độ $-\Omega\sin\beta$.
:::

::: exercise exr:lagm-time-energy {level=3}
Cho $0 < \gamma < 2$ và $L = e^{\gamma t}\bigl( \frac12v^2 - \frac12q^2 \bigr)$ trên $\mathbb{R}$. Tìm phương trình chuyển động. Chứng tỏ rằng $E$ không là hằng số dọc theo một chuyển động nào ngoài $q = 0$. Rồi chứng tỏ rằng $E + \frac{\gamma}{2}e^{\gamma t}qq'$ là hằng số.
:::

::: exercise exr:lagm-lagrange1788 {level=4 source=lagrange1788}
Trong cuốn Méchanique analitique Lagrange thu được động lực học của mọi hệ từ một công thức. Trong ký hiệu của ta nó nói rằng
$$ \sum_{i=1}^N\bigl( m_i\mathbf{x}_i'' - \mathbf{F}_i \bigr) \cdot \delta\mathbf{x}_i = 0 $$
với mọi dịch chuyển $\delta\mathbf{x}_i$ mà các ràng buộc cho phép.

1. Chứng tỏ rằng đây là @eq:lagm-dalembert.
2. Cho $\delta$ là đạo hàm theo $s$ tại $s = 0$ của một họ đường cong $q(t, s)$, và cho $\delta T$ và $\delta U$ là các biến đổi của $T$ và $U$. Chứng minh
$$ \sum_i m_i\mathbf{x}_i'' \cdot \delta\mathbf{x}_i = \frac{d}{dt}\Bigl( \sum_i m_i\mathbf{x}_i' \cdot \delta\mathbf{x}_i \Bigr) - \delta T . $$
3. Biểu diễn cả hai vế trong các tọa độ suy rộng, và thu được các phương trình Lagrange.
:::

::: exercise exr:lagm-cycloid {level=4 source=huygens1673}
Huygens đã chứng tỏ rằng một quả nặng trên một đường xicloit dao động trong cùng thời gian với mỗi biên độ. Cho một điểm trượt không ma sát trên $x = a(s + \sin s)$, $y = a(1 - \cos s)$, $-\pi < s < \pi$, với $y$ hướng lên trên.

1. Viết $L$. Dùng độ dài cung $\sigma = 4a\sin(s/2)$ làm tọa độ, và tìm chu kỳ.
2. Treo một quả nặng trên một sợi dây có độ dài $4a$ từ điểm lùi $(0, 4a)$, giữa hai má có hình dạng $\bigl( \pm a(u - \sin u), \, a(3 + \cos u) \bigr)$, $0 \le u \le \pi$. Sợi dây áp dọc theo một má và rời nó theo tiếp tuyến. Chứng tỏ rằng quả nặng chuyển động trên đường xicloit ở trên.
:::

::: exercise exr:lagm-compute {level=2 compute=true}
Cho hai con lắc kép xuất phát từ trạng thái nghỉ tại $(\theta_1, \theta_2) = (2.5, 2)$ và $(2.5 + 10^{-8}, 2)$. Dùng `RK4` và `DoublePendulum` để tìm thời điểm đầu tiên mà khoảng cách của các góc của chúng lớn hơn $10^{-2}$, với các bước $0.01$, $0.005$ và $0.001$. Làm như vậy với các điểm xuất phát $(1, 1)$ và $(1 + 10^{-8}, 1)$ cho đến $t = 40$.
:::

::: exercise exr:lagm-lean {level=2 lean=true}
Chứng minh sự bảo toàn năng lượng cho $x'' = -U'(x)$ trong Lean. Các sự kiện hữu ích là `HasDerivAt.add`, `HasDerivAt.pow` và `HasDerivAt.comp`.

```lean
example (U U' x v : ℝ → ℝ) (hU : ∀ q, HasDerivAt U (U' q) q)
    (hx : ∀ t, HasDerivAt x (v t) t) (hv : ∀ t, HasDerivAt v (-U' (x t)) t) (t : ℝ) :
    HasDerivAt (fun s => v s ^ 2 / 2 + U (x s)) 0 t := by
  sorry
```
:::

::: lean exr:lagm-lean
:::
