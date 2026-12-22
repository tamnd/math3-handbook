---
title: "Lời giải"
source: content/C8-classical-mechanics/05-symmetry-noether/solutions.md
source_hash: "9561f609"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:symn-opening
1. Trong bản đồ Descartes chỉ có $z$. Trong tọa độ trụ $L = \frac12m(r'^2 + r^2\theta'^2 + z'^2) - U(r^2)$, nên $\theta$ và $z$ là cyclic.
2. Tọa độ $q_2$ là cyclic, với $p_2 = (1 + q_1^2)v_2$. Nó không đổi, nhưng $v_2 = p_2/(1 + q_1^2)$ thay đổi theo $q_1$ trừ khi $p_2 = 0$.
3. Không, vì $\partial L/\partial z = -mg \ne 0$. Theo @eq:symn-p-rate, $p_z = mz'$ giảm với tốc độ không đổi $mg$.
:::

::: answer chk:symn-actions
1. $Dh = \begin{pmatrix} 1 & 2y \\ 0 & 1 \end{pmatrix}$. Tại $(0, 1)$ điểm ảnh là $(1, 1)$ và vận tốc ảnh là $(1 + 2, 1) = (3, 1)$.
2. $L(ax, av) = a^2L(x, v)$, nên chỉ với $a = 1$ và $a = -1$.
3. Ở đây $X^1 = -y$ và $X^2 = x$. Tổng thứ nhất là $-y \cdot (-2xU') + x \cdot (-2yU') = 0$. Trong tổng thứ hai $\partial X^1/\partial y = -1$ và $\partial X^2/\partial x = 1$, nên nó là $-y'x' + x'y' = 0$.
:::

::: answer chk:symn-noether
1. Các phép tịnh tiến $h_s(x, y) = (x + s, y + s)$ giữ nguyên $x - y$ và các vận tốc. Phần tử sinh là $(1, 1)$ và tích phân là $x' + y'$.
2. Các phép quay quanh trục giữ nguyên mặt nón và thế năng $mgz$. Tích phân là $M_z = mr^2\varphi'$, với khoảng cách $r$ đến trục.
3. Khi đó $\gamma_s = h_s \circ \gamma$, và tác dụng không phụ thuộc vào $s$. Phép lấy tích phân từng phần bây giờ có các số hạng biên: $0 = [I_X]_a^b - \int_a^b \sum_i \mathcal{E}_iX^i\,dt$. Trên một chuyển động $\mathcal{E}_i = 0$, nên $I_X$ có cùng giá trị tại $a$ và $b$. Đây là một chứng minh ngắn khác.
:::

::: answer chk:symn-momentum-map
1. Đại số Lie là $\mathbb{R}^2$ với $\exp(s\xi) = s\xi$, nên $\xi_Q = \xi$ và $\langle J, \xi\rangle = m\mathbf{v} \cdot \xi$. Vậy $J = m\mathbf{v}$, là động lượng.
2. Theo @eq:symn-so3, $\mathbf{M}$ mới là $R(0, 0, 2)$. Phép quay biến $\mathbf{e}_2$ thành $\mathbf{e}_3$ và $\mathbf{e}_3$ thành $-\mathbf{e}_2$, nên $\mathbf{M} = (0, -2, 0)$.
3. Các phép quay quanh gốc tọa độ và phép tịnh tiến thời gian giữ nguyên $L$. Vậy $\mathbf{M}$ và $E$ không đổi, tức là bốn số. Các phép tịnh tiến dời các vật ra xa mặt trời, nên nói chung $\mathbf{P}$ và $\mathbf{K}$ thay đổi.
:::

::: answer chk:symn-time
1. $\hat{L} = \frac{mw^2}{2u} - U(q)u$ và $\partial\hat{L}/\partial u = -\frac{mw^2}{2u^2} - U = -\bigl( \frac12mv^2 + U \bigr)$ với $v = w/u$.
2. Theo @eq:lagm-frame-energy hàm năng lượng là $\frac12m\lvert\mathbf{y}'\rvert^2 + U$ trừ đi phần ly tâm, và nó không đổi, vì $L$ trong tọa độ của vòng không phụ thuộc vào $t$. Nó không phải là $T + U$, vì phần ly tâm của $T$ có dấu ngược lại. Động cơ thực hiện công lên hạt cườm.
3. $K = m(x_0 + v_0t) - tmv_0 = mx_0$.
:::

::: answer chk:symn-routh
1. $U_{\mathrm{eff}}' = \sin\theta - c^2\cos\theta/\sin^3\theta$, bằng $0$ khi $c^2 = \sin^4\theta/\cos\theta$. Tại $60$ độ giá trị này là $\frac{9}{16} \cdot 2 = \frac98$, nên $c = \pm\frac{3}{2\sqrt2}$. Vì $U_{\mathrm{eff}} \to \infty$ ở cả hai đầu và đây là điểm tới hạn duy nhất của nó, nên nó là điểm cực tiểu.
2. $p_1 = v^1 + v^2 = c$ cho $\psi = c - v^2$. Vậy $R = \frac12\psi^2 + \psi v^2 + (v^2)^2 - U - c\psi = \frac12(v^2)^2 + cv^2 - \frac12c^2 - U(q^2)$. Phương trình là $(q^2)'' = -U'(q^2)$. Số hạng tuyến tính $cv^2$ là một đạo hàm theo thời gian và không cho lực nào.
3. Ở đây $p_1 = q^2$ không chứa $v^1$, nên $\partial^2L/\partial(v^1)^2 = 0$ và không thể giải $p_1 = c$ để tìm $v^1$.
:::

::: answer chk:symn-similarity
1. $k = 4$, nên chu kỳ nhận thừa số $4^{1 - 2} = \frac14$.
2. $\langle T\rangle/E = k/(k + 2) = \frac23$.
3. Các kích thước có tỉ số $27^{2/3} = 9$. Các năng lượng có tỉ số $9^{-1} = \frac19$, của quỹ đạo lớn hơn so với quỹ đạo nhỏ hơn.
:::

::: answer chk:symn-hidden
1. Có, $\mathbf{M} \cdot \mathbf{w} = m\mathbf{v} \cdot (\mathbf{w} \times \mathbf{x})$. Trường này là $\mathbf{w} \times \mathbf{x}$, phần tử sinh của các phép quay quanh $\mathbf{w}$.
2. Có. Năng lượng trên mỗi đơn vị khối lượng là như nhau, nên $a$ là như nhau. Theo @prop:nwtn-third-law chu kỳ chỉ phụ thuộc vào $a$ và khối lượng của hành tinh.
3. $\lvert\mathbf{M}\rvert^2 = 1.44$ và $\lvert\mathbf{D}\rvert^2 = 0.44^2/0.56 = 0.345714$. Tổng là $1.785714 = 1/0.56$, như @eq:symn-spheres nói.
:::

## Lời giải

::: solution exr:symn-charge
$p_y = my' + eBx$ không đổi. Gọi nó là $eBx_0$, nên $my' = -eB(x - x_0)$. Phương trình Lagrange cho $x$ là $mx'' = eBy'$. Kết hợp lại, $x'' = -(eB/m)^2(x - x_0)$. Vậy $x$ dao động quanh $x_0$, và $x_0$ được xác định bởi hằng số $p_y$.
:::

::: solution exr:symn-lifts
Cả bốn ánh xạ giữ nguyên $U = x^2y^2$. Theo @prop:symn-natural một đối xứng còn phải là một phép đẳng cự. Ba ánh xạ đầu là tuyến tính và trực giao, nên chúng là các đối xứng. Ánh xạ thứ tư làm thay đổi độ dài của $(1, 0)$, nên nó không là đối xứng. Thế năng không là hằng số trên đường thẳng hay đường tròn nào của mặt phẳng, trừ trên các trục, nên không nhóm một tham số các phép đẳng cự nào của mặt phẳng giữ nguyên nó. Định lý Noether không cho tích phân nào từ các ánh xạ của $Q$. (Năng lượng vẫn không đổi.)

Chi tiết như sau. Một nhóm một tham số các phép đẳng cự của mặt phẳng là tầm thường, hoặc gồm các phép tịnh tiến, hoặc gồm các phép quay quanh một điểm. Các quỹ đạo của các phép tịnh tiến là mọi đường thẳng có một hướng, và các quỹ đạo của các phép quay là mọi đường tròn quanh một điểm. Trên một đường thẳng không là một trục, $x^2y^2$ là một đa thức bậc $2$ hoặc $4$ theo tham số, nên nó không là hằng số. Nó cũng không là hằng số trên một đường tròn, vì không đường tròn nào nằm trong hai trục hay trong một đường hypebol $xy = c$.
:::

::: solution exr:symn-screw-chart
$L = \frac12m(r'^2 + r^2\theta'^2 + z'^2) - f(r, \theta - z/\beta)$. Các ánh xạ là $(r, \theta + s, z + \beta s)$, với phần tử sinh $(0, 1, \beta)$, nên $I = mr^2\theta' + \beta mz'$.

Với $\theta' = w' + z'/\beta$,
$$ L = \tfrac12m\Bigl( r'^2 + r^2\bigl( w' + \tfrac1\beta z' \bigr)^2 + z'^2 \Bigr) - f(r, w) . $$
Vậy $z$ là cyclic. Động lượng của nó là $p_z = \frac{m}{\beta}r^2\theta' + mz' = I/\beta$, không phải là $mz'$ của bản đồ cũ. Trong bản đồ mới, đối xứng tịnh tiến một tọa độ.
:::

::: solution exr:symn-polar
Góc là cyclic khi $\partial U/\partial\theta = 0$, tức là khi $U$ chỉ phụ thuộc vào $r$. Với trọng trường, $\frac{d}{dt}p_\theta = -\partial U/\partial\theta = -mgr\cos\theta = -mgx$. Đây là $xF_y - yF_x$ với $\mathbf{F} = (0, -mg)$, là mômen của trọng lực đối với gốc tọa độ.
:::

::: solution exr:symn-cyclic
Cho $q^1$ là cyclic trong một bản đồ. Trường $X = \partial/\partial q^1$ trên bản đồ có các thành phần $(1, 0, \dots, 0)$, là các hằng số. Vậy vế trái của @eq:symn-infinitesimal là $\partial L/\partial q^1 = 0$, và $X$ giữ nguyên $L$. Theo @thm:symn-noether, với dòng địa phương $q^1 \mapsto q^1 + s$, hàm $I_X = \partial L/\partial v^1 = p_1$ không đổi dọc theo mỗi chuyển động trong bản đồ.
:::

::: solution exr:symn-clairaut
Ở đây $L = \frac12m\lvert v\rvert^2$ và các phép quay quanh trục là các phép đẳng cự của mặt. Tích phân là $mr^2\varphi'$, như trong @ex:symn-shift-rotation. Phần của vận tốc dọc theo vĩ tuyến là $r\varphi'$, và nó bằng $\lvert v\rvert\cos\alpha$. Vậy $r\lvert v\rvert\cos\alpha$ không đổi. Theo năng lượng, $\lvert v\rvert$ cũng không đổi, nên $r\cos\alpha$ không đổi.

Khi xuất phát dọc theo một vĩ tuyến ta có $\cos\alpha = 1$ và $r = r_0$ (hoặc $\cos\alpha = -1$, với cùng lập luận). Vậy $r\cos\alpha = r_0$ tại mọi thời điểm, và $r = r_0/\cos\alpha \ge r_0$.
:::

::: solution exr:symn-so2
Một phép quay giữ nguyên $\lvert\mathbf{v}\rvert$ và định thức $x_1v_2 - x_2v_1$, nên nó giữ nguyên $L$. Với $\partial L/\partial\mathbf{v} = m\mathbf{v} + \frac12eB(-x_2, x_1)$ và $\xi_Q = \xi(-x_2, x_1)$,
$$ J = m(x_1v_2 - x_2v_1) + \tfrac12eB\lvert\mathbf{x}\rvert^2 . $$
$J$ không đổi theo @thm:symn-momentum-map. Vậy mômen động lượng $m(x_1v_2 - x_2v_1)$ thay đổi khi $\lvert\mathbf{x}\rvert$ thay đổi. Với $eB \ne 0$ nó chỉ không đổi trên các đường tròn quanh gốc tọa độ và với điểm đứng yên.
:::

::: solution exr:symn-oscillator
Ở đây $U = x^{2n}/(2n)$ với $k = 2n$. Với $A > 0$ đặt $x(t)$ là chuyển động xuất phát từ trạng thái nghỉ tại $x = 1$. Nó tuần hoàn, vì $U$ có điểm tới hạn duy nhất tại $0$ và là hàm chẵn; gọi chu kỳ của nó là $T_1$. Theo @prop:symn-similarity với $c = A$, chuyển động $Ax(t/\lambda)$, $\lambda = A^{1 - n}$, xuất phát từ trạng thái nghỉ tại $A$. Vậy $T(A) = A^{1 - n}T_1$. Nó không phụ thuộc vào $A$ khi và chỉ khi $n = 1$. Với $n = 2$ chu kỳ tỉ lệ với $1/A$.
:::

::: solution exr:symn-virial
Lấy đạo hàm @eq:symn-homogeneous theo $c$ tại $c = 1$. Đây là hệ thức Euler $\sum_i \mathbf{x}_i \cdot \partial U/\partial\mathbf{x}_i = kU$. Đặt $G = \sum_i m_i\mathbf{x}_i \cdot \mathbf{x}_i'$. Khi đó
$$ G' = \sum_i m_i\lvert\mathbf{x}_i'\rvert^2 + \sum_i \mathbf{x}_i \cdot m_i\mathbf{x}_i'' = 2T - \sum_i \mathbf{x}_i \cdot \frac{\partial U}{\partial\mathbf{x}_i} = 2T - kU . $$
Lấy tích phân từ $0$ đến $\tau$ và chia cho $\tau$:
$$ 2\langle T\rangle_\tau - k\langle U\rangle_\tau = \frac{G(\tau) - G(0)}{\tau} . $$
Nếu $\lvert\mathbf{x}_i\rvert \le a$ và $\lvert\mathbf{x}_i'\rvert \le b$ với mọi $i$ và $t$, thì $\lvert G\rvert \le mab$ với $m = \sum_i m_i$. Vậy vế phải không quá $C/\tau$ với $C = 2mab$, và nó tiến đến $0$.

Năng lượng $E = T + U$ không đổi, nên $\langle U\rangle_\tau = E - \langle T\rangle_\tau$. Khi đó vế trái là $(k + 2)\langle T\rangle_\tau - kE$. Với $k \ne -2$ ta được $\langle T\rangle_\tau \to kE/(k + 2)$ và $\langle U\rangle_\tau \to E - kE/(k + 2) = 2E/(k + 2)$.
:::

::: solution exr:symn-spherical
Trong @eq:lagm-spherical-l đặt $\varphi' = \psi = c/(m\ell^2\sin^2\theta)$ và trừ đi $c\psi$:
$$ R = \tfrac12m\ell^2\theta'^2 + \frac{c^2}{2m\ell^2\sin^2\theta} + mg\ell\cos\theta - \frac{c^2}{m\ell^2\sin^2\theta} . $$
Đây là @eq:symn-spherical-r. Thế năng của nó có
$$ U_{\mathrm{eff}}'(\theta) = -\frac{c^2\cos\theta}{m\ell^2\sin^3\theta} + mg\ell\sin\theta . $$
Nó bằng $0$ khi và chỉ khi $\cos\theta > 0$ và $\sin^4\theta/\cos\theta = c^2/(m^2g\ell^3)$. Vế trái tăng từ $0$ đến $\infty$ trên $(0, \pi/2)$, nên có đúng một $\theta_0$ như vậy. Vì $U_{\mathrm{eff}} \to \infty$ tại $0$ và $\pi$, giá trị nhỏ nhất đạt ở đó.

Đạo hàm cấp hai tại $\theta_0$ là, với $c^2/(m\ell^2) = mg\ell\sin^4\theta_0/\cos\theta_0$,
$$ \frac{c^2}{m\ell^2}\Bigl( \frac{1}{\sin^2\theta_0} + \frac{3\cos^2\theta_0}{\sin^4\theta_0} \Bigr) + mg\ell\cos\theta_0 = mg\ell\,\frac{1 + 3\cos^2\theta_0}{\cos\theta_0} . $$
Gần $\theta_0$ phương trình $m\ell^2\theta'' = -U_{\mathrm{eff}}'(\theta)$ có phần tuyến tính $\theta'' = -\nu^2(\theta - \theta_0)$ với $\nu$ đã cho. Với $\theta_0$ nhỏ, giá trị này là $\nu \approx 2\sqrt{g/\ell}$. Một chuyển động nhỏ là một đường elip, và khoảng cách từ tâm của nó dao động hai lần trong một vòng.
:::

::: solution exr:symn-lean
Cả hai phát biểu đều có trong Mathlib. Phát biểu thứ hai khai triển móc của một móc, rồi móc là tích có hướng theo định nghĩa.

```lean
example (a b c : Fin 3 → ℝ) :
    crossProduct a (crossProduct b c) + crossProduct b (crossProduct c a)
      + crossProduct c (crossProduct a b) = 0 := by
  exact jacobi_cross a b c

attribute [local instance] Cross.lieRing

example (a b c : Fin 3 → ℝ) :
    ⁅⁅a, b⁆, c⁆ = crossProduct a (crossProduct b c) - crossProduct b (crossProduct a c) := by
  rw [lie_lie]
  rfl
```

Phát biểu thứ hai nói rằng $\widehat{\mathbf{a} \times \mathbf{b}} = \hat{\mathbf{a}}\hat{\mathbf{b}} - \hat{\mathbf{b}}\hat{\mathbf{a}}$, áp dụng vào $\mathbf{c}$.
:::

::: solution exr:symn-three-bodies
Phép kiểm thử `TestThreeBodies` của gói `examples/C8/noether` tính các giá trị này.

| $h$ | sai số của $\mathbf{M}$ | sai số của $E$ |
| --- | --- | --- |
| $0.02$ | $8.83 \times 10^{-9}$ | $1.76 \times 10^{-8}$ |
| $0.01$ | $4.84 \times 10^{-10}$ | $1.21 \times 10^{-9}$ |
| $0.005$ | $2.86 \times 10^{-11}$ | $7.91 \times 10^{-11}$ |

Các sai số của $\mathbf{P}$ và $\mathbf{K}$ ở dưới $10^{-12}$ với mỗi bước, vì các tích phân này tuyến tính theo trạng thái. Hai sai số kia giảm theo các thừa số $18.2$ và $16.9$ với $\mathbf{M}$, và $14.6$ và $15.3$ với $E$. Điều này gần với $2^4 = 16$. Đừng chờ đợi thừa số này trên mọi khoảng. Với $0 \le t \le 10$ sai số của $\mathbf{M}$ giảm $28.3$ lần từ bước thứ nhất sang bước thứ hai, nên ở đó $h$ chưa đủ nhỏ để cho thấy bậc.
:::

::: solution exr:symn-noether
Dọc theo một chuyển động $\frac{d}{dt}\frac{\partial L}{\partial v^i} = \frac{\partial L}{\partial q^i}$. Vậy quy tắc tích và @eq:symn-quasi cho
$$ \frac{d}{dt}\sum_i \frac{\partial L}{\partial v^i}X^i = \sum_i \Bigl( \frac{\partial L}{\partial q^i}X^i + \frac{\partial L}{\partial v^i}\frac{d}{dt}X^i \Bigr) = \frac{d}{dt}f(q(t), t) . $$
Vậy $\sum_i \frac{\partial L}{\partial v^i}X^i - f$ có đạo hàm bằng $0$ trong mỗi bản đồ. Theo @eq:symn-fiber nó không phụ thuộc vào bản đồ, nên nó không đổi dọc theo cả chuyển động.

Nếu $X$ không phụ thuộc vào $t$, thì $\frac{d}{dt}X^i = \sum_j \frac{\partial X^i}{\partial q^j}(q^j)'$. Nếu $X$ giữ nguyên $L$, thì @eq:symn-infinitesimal là @eq:symn-quasi với $f = 0$. Vậy $I_X$ không đổi.

Với trọng trường và $X = \mathbf{e}_3$ vế trái của @eq:symn-quasi là $\partial L/\partial z = -mg = \frac{d}{dt}(-mgt)$. Vậy $f = -mgt$, và tích phân là $mz' + mgt$. Các phép tịnh tiến dọc theo $z$ không giữ nguyên $L$, nhưng chúng làm nó thay đổi một đạo hàm theo thời gian.
:::

::: solution exr:symn-equivariance
Với $\zeta \in \mathfrak{g}$ đường cong $s \mapsto g\exp(s\zeta)g^{-1}$ là một nhóm con một tham số có đạo hàm $\mathrm{Ad}_g\zeta$ tại $0$. Theo @thm:lgp-exponential nó là $\exp(s\,\mathrm{Ad}_g\zeta)$. Vậy
$$ \Phi_g(\exp(s\zeta) \cdot p) = g\exp(s\zeta)g^{-1} \cdot (g \cdot p) = \exp(s\,\mathrm{Ad}_g\zeta) \cdot (g \cdot p) . $$
Đạo hàm tại $s = 0$ là $d(\Phi_g)_p(\zeta_Q(p)) = (\mathrm{Ad}_g\zeta)_Q(g \cdot p)$. Đặt $\zeta = \mathrm{Ad}_{g^{-1}}\xi$. Vì $\mathrm{Ad}_g\mathrm{Ad}_{g^{-1}}$ là đạo hàm của ánh xạ đồng nhất, $\mathrm{Ad}_g\zeta = \xi$, và đây là khẳng định thứ nhất.

Vì $\Phi_g$ là một đối xứng và $d(\Phi_g)_p$ là tuyến tính,
$$ L\bigl( g \cdot p, d(\Phi_g)_p(v) + s\,d(\Phi_g)_p(w) \bigr) = L(p, v + sw) , \qquad v, w \in T_pQ . $$
Đạo hàm tại $s = 0$ là
$$ \Bigl\langle\frac{\partial L}{\partial v}(g \cdot (p, v)), d(\Phi_g)_p(w)\Bigr\rangle = \Bigl\langle\frac{\partial L}{\partial v}(p, v), w\Bigr\rangle . $$
Lấy $w = (\mathrm{Ad}_{g^{-1}}\xi)_Q(p)$. Theo khẳng định thứ nhất, vế trái là $\langle\frac{\partial L}{\partial v}(g \cdot (p, v)), \xi_Q(g \cdot p)\rangle = \langle J(g \cdot (p, v)), \xi\rangle$. Vế phải là $\langle J(p, v), \mathrm{Ad}_{g^{-1}}\xi\rangle$.
:::

::: solution exr:symn-ten-integrals
Phần 1. Trước hết, $Q$ liên thông. Cho $\mathbf{x}, \mathbf{y} \in Q$. Với một cặp $i < j$ đặt $\mathbf{d} = \mathbf{x}_i - \mathbf{x}_j \ne \mathbf{0}$. Đoạn thẳng từ $\mathbf{x}$ đến $\mathbf{z}$ có một va chạm của $i$ và $j$ chỉ khi $\mathbf{z}_i - \mathbf{z}_j$ nằm trên tia $\{-s\mathbf{d} : s \ge 0\}$. Điều tương tự đúng với $\mathbf{y}$. Hữu hạn điều kiện “$\mathbf{z}_i - \mathbf{z}_j$ nằm trên một trong hai tia” xác định các tập đóng không có điểm trong, và hợp của chúng cũng không có điểm trong. Vậy ta có thể chọn $\mathbf{z}$ ngoài tất cả các tập đó, và đường đi từ $\mathbf{x}$ đến $\mathbf{z}$ đến $\mathbf{y}$ ở trong $Q$.

Với $g = (R, \mathbf{b})$ viết $g\mathbf{x} = (R\mathbf{x}_i + \mathbf{b})_i$. Theo @prop:nwtn-galilean-invariance, $\mathbf{F}_i(g\mathbf{x}) = R\mathbf{F}_i(\mathbf{x})$. Vậy hàm $U(g\mathbf{x})$ có gradient $R^{\mathsf T}\frac{\partial U}{\partial\mathbf{x}_i}(g\mathbf{x}) = \frac{\partial U}{\partial\mathbf{x}_i}(\mathbf{x})$. Vì $Q$ liên thông, $U(g\mathbf{x}) - U(\mathbf{x}) = c(g)$ là một hằng số. Từ $U(gg'\mathbf{x}) - U(\mathbf{x}) = [U(gg'\mathbf{x}) - U(g'\mathbf{x})] + [U(g'\mathbf{x}) - U(\mathbf{x})]$ ta được $c(gg') = c(g) + c(g')$. Vậy $c(g^{-1}) = -c(g)$ và $c(ghg^{-1}) = c(h)$.

Với một phép tịnh tiến $h = (I, \mathbf{b})$ chọn một phép quay $R$ một góc $180$ độ quanh một trục trực giao với $\mathbf{b}$. Khi đó $RhR^{-1}$ là phép tịnh tiến theo $R\mathbf{b} = -\mathbf{b}$, tức là $h^{-1}$. Vậy $c(h) = -c(h)$ và $c(h) = 0$. Với một phép quay $R$ lấy các lũy thừa $R^n$. Khi đó $c(R^n) = nc(R)$. Nhưng $c$ liên tục trên nhóm compact $SO(3)$, nên nó bị chặn ở đó, và $c(R) = 0$. Vì $(R, \mathbf{b})$ là một phép quay rồi đến một phép tịnh tiến, $c = 0$.

Phần 2. Cho $U$ có tính chất này. Các phép tịnh tiến theo $s\mathbf{b}$ và các phép quay quanh mỗi trục giữ nguyên $Q$ và $L = T - U$. Theo @ex:symn-shift-rotation, $\mathbf{P} \cdot \mathbf{b}$ và $\mathbf{M} \cdot \mathbf{n}$ không đổi với mọi $\mathbf{b}$ và $\mathbf{n}$. $L$ không phụ thuộc vào $t$, nên $E = T + U$ không đổi theo @thm:lagm-energy.

Phần 3. Ta có $m\mathbf{X}' = \mathbf{P}$ và $\mathbf{P}' = \mathbf{0}$. Vậy $\mathbf{K}' = \mathbf{P} - \mathbf{P} - t\mathbf{P}' = \mathbf{0}$, và giá trị tại $t = 0$ là $m\mathbf{X}(0)$.
:::

::: solution exr:symn-boost
Các vận tốc mới là $\mathbf{x}_i' + s\mathbf{u}$. Thế năng không thay đổi, vì tại mỗi thời điểm mọi điểm dời theo cùng một vectơ $st\mathbf{u}$. Động năng thay đổi một lượng
$$ \sum_i m_i\bigl( s\,\mathbf{x}_i' \cdot \mathbf{u} + \tfrac12s^2\lvert\mathbf{u}\rvert^2 \bigr) = s\,m\mathbf{X}' \cdot \mathbf{u} + \tfrac12s^2m\lvert\mathbf{u}\rvert^2 , $$
là đạo hàm theo thời gian @eq:symn-boost.

Bây giờ lấy $X = (t\mathbf{u}, \dots, t\mathbf{u})$ trong @prop:symn-up-to-derivative. Đạo hàm của $U(\mathbf{x}_i + s\mathbf{u}) = U(\mathbf{x}_i)$ tại $s = 0$ là $\sum_i \frac{\partial U}{\partial\mathbf{x}_i} \cdot \mathbf{u} = 0$. Vậy vế trái của @eq:symn-quasi là $\sum_i m_i\mathbf{x}_i' \cdot \mathbf{u} = \frac{d}{dt}(m\mathbf{X} \cdot \mathbf{u})$, và $f = m\mathbf{X} \cdot \mathbf{u}$. Tích phân là $\sum_i m_i\mathbf{x}_i' \cdot t\mathbf{u} - m\mathbf{X} \cdot \mathbf{u} = (t\mathbf{P} - m\mathbf{X}) \cdot \mathbf{u} = -\mathbf{K} \cdot \mathbf{u}$.
:::

::: solution exr:symn-noether1918
1. Mỗi $X_a$ giữ nguyên $L$, nên ngoặc trong @eq:symn-identity bằng $0$, và $\sum_i \mathcal{E}_iX_a^i = \frac{d}{dt}I_{X_a}$ dọc theo mọi đường cong. Noether gọi một biểu thức như vậy là một phân kỳ. Trong một biến nó là một đạo hàm. Trên một chuyển động vế trái bằng $0$, và đây là @thm:symn-noether.
2. $\hat{L}(q, t, \kappa w, \kappa u) = L(q, \frac{\kappa w}{\kappa u}, t)\kappa u = \kappa\hat{L}(q, t, w, u)$. Cho $\tau = \phi(\sigma)$ với $\phi' > 0$. Các vận tốc theo $\sigma$ bằng $\phi'$ lần các vận tốc theo $\tau$, nên $\hat{L}$ nhận thừa số $\phi'(\sigma)$. Vì $d\tau = \phi'(\sigma)\,d\sigma$, hai tích phân bằng nhau. Nhóm này phụ thuộc vào một hàm tùy ý $\phi$.
3. Đặt $\hat{E} = \sum_i w^i\frac{\partial\hat{L}}{\partial w^i} + u\frac{\partial\hat{L}}{\partial u} - \hat{L}$ là hàm năng lượng của $\hat{L}$. Đạo hàm của phần 2 theo $\kappa$ tại $\kappa = 1$ nói rằng $\hat{E} = 0$ tại mọi trạng thái. Mặt khác, quy tắc tích và quy tắc dây chuyền cho, dọc theo mọi đường cong,
$$ \frac{d\hat{E}}{d\tau} = \sum_i w^i\hat{\mathcal{E}}_i + u\hat{\mathcal{E}}_t , $$
vì $\hat{L}$ không phụ thuộc vào $\tau$ và các số hạng có $dw^i/d\tau$ và $du/d\tau$ triệt tiêu lẫn nhau. Vậy vế phải bằng $0$. Các $n + 1$ phương trình của $\hat{L}$ thỏa mãn một đồng nhất thức, và đó là lý do phương trình cho $t$ không thêm điều gì mới.
4. Viết $y = (w, u)$. Hệ thức $\sum_j y^j\,\partial\hat{L}/\partial y^j = \hat{L}$ đúng với mọi $y$ có $u > 0$. Đạo hàm của nó theo $y^i$ là $\sum_j y^j\,\partial^2\hat{L}/\partial y^i\partial y^j = 0$. Vậy ma trận biến vectơ $y \ne 0$ thành $0$.
:::

::: solution exr:symn-jacobi
1. Trong hệ quy chiếu quay, các lực của hai vật đến từ thế năng $-(1 - \mu)/r_1 - \mu/r_2$ với một khối lượng đơn vị, không phụ thuộc vào $t$. Theo @eq:lagm-frame-energy với $\Omega = 1$ và $y_3 = 0$ hàm năng lượng là $\frac12\lvert\mathbf{y}'\rvert^2 + V(\mathbf{y})$, và @thm:lagm-energy nói rằng nó không đổi. Theo @eq:symn-turning nó là $E - M_z$ trong hệ quy chiếu đứng yên.
2. Các phương trình trong hệ quy chiếu này là $\mathbf{y}'' + 2\mathbf{e}_3 \times \mathbf{y}' = -\nabla V$, nên các vị trí cân bằng là các điểm tới hạn của $V$. Đặt $S = (1 - \mu)/r_1^3 + \mu/r_2^3$. Khi đó
$$ \frac{\partial V}{\partial y_2} = y_2(S - 1) , \qquad \frac{\partial V}{\partial y_1} = y_1(S - 1) + \mu(1 - \mu)\Bigl( \frac{1}{r_1^3} - \frac{1}{r_2^3} \Bigr) . $$
Nếu $y_2 \ne 0$, thì đạo hàm thứ nhất cho $S = 1$, đạo hàm thứ hai cho $r_1 = r_2$, rồi $S = 1/r_1^3 = 1$ cho $r_1 = 1$. Có hai điểm như vậy, $(\frac12 - \mu, \pm\frac12\sqrt3)$. Chúng lập thành các tam giác đều với hai vật.
3. Trên đường thẳng $y_2 = 0$ phương trình thứ nhất đúng. Hàm $V(y_1, 0)$ có đạo hàm cấp hai
$$ -\frac{2(1 - \mu)}{r_1^3} - \frac{2\mu}{r_2^3} - 1 < 0 . $$
Vậy $\partial V/\partial y_1$ giảm ngặt trên mỗi khoảng trong ba khoảng. Nó tiến đến $+\infty$ ở đầu trái của mỗi khoảng và đến $-\infty$ ở đầu phải. Vậy nó có đúng một không điểm trong mỗi khoảng.
4. Phép chia đôi tìm ra các không điểm. Hàm `effectiveGradient` trả về hai đạo hàm của $V$.

```go file=examples/C8/noether/noether.go region=equilibria
root := func(lo, hi float64) float64 { // V' falls from +inf to -inf
    for i := 0; i < 200; i++ {
        mid := (lo + hi) / 2
        if g, _ := effectiveGradient(mu, mid, 0); g > 0 {
            lo = mid
        } else {
            hi = mid
        }
    }
    return (lo + hi) / 2
}
h := math.Sqrt(3) / 2
return [5][2]float64{
    {root(-mu, 1-mu), 0}, {root(1-mu, 3), 0}, {root(-3, -mu), 0},
    {0.5 - mu, h}, {0.5 - mu, -h},
}
```

Các không điểm nằm trong $(-3, 3)$, vì $\lvert\partial V/\partial y_1 + y_1\rvert \le 1$ ở nơi cả $r_1 \ge 1$ và $r_2 \ge 1$. Với $\mu = 0.01$:

| $y_1$ | $y_2$ | $V$ |
| --- | --- | --- |
| $0.848079$ | $0$ | $-1.583821$ |
| $1.146765$ | $0$ | $-1.577160$ |
| $-1.004167$ | $0$ | $-1.504999$ |
| $0.49$ | $\pm0.866025$ | $-1.495050$ |
:::
