---
title: "Bài tập"
source: content/C8-classical-mechanics/05-symmetry-noether/exercises.md
source_hash: "5e84fd3a"
translator: agent
reviewed_by: ""
---

::: exercise exr:symn-charge {level=1}
Với điện tích của @pit:symn-momentum và $z = 0$, dùng $p_y$ để chứng tỏ rằng $x'' = -\nu^2(x - x_0)$ với $\nu = eB/m$ và một hằng số $x_0$.
:::

::: exercise exr:symn-lifts {level=1}
Những ánh xạ nào là đối xứng của $L = \frac12(x'^2 + y'^2) - x^2y^2$: ánh xạ $(x, y) \mapsto (y, x)$, ánh xạ $(-x, y)$, phép quay $90$ độ, ánh xạ $(2x, \frac12y)$? Định lý Noether có cho một tích phân không?
:::

::: exercise exr:symn-screw-chart {level=1}
Viết $L$ của @ex:symn-screw trong tọa độ trụ $(r, \theta, z)$ với $U = f(r, \theta - z/\beta)$. Hãy tìm tích phân trong các tọa độ này. Thay $\theta$ bằng $w = \theta - z/\beta$. $z$ có là cyclic trong bản đồ $(r, w, z)$ không?
:::

::: exercise exr:symn-polar {level=1}
Với $L = \frac12m(r'^2 + r^2\theta'^2) - U(r, \theta)$, khi nào $\theta$ là cyclic? Hãy tìm $dp_\theta/dt$ với trọng trường $U = mgr\sin\theta$ và đọc nó như một mômen lực.
:::

::: exercise exr:symn-cyclic {level=2}
Suy ra phần thứ nhất của @prop:symn-cyclic từ @thm:symn-noether.
:::

::: exercise exr:symn-clairaut {level=2}
Một điểm chuyển động tự do trên một mặt tròn xoay. Cho $r$ là khoảng cách từ nó đến trục và $\alpha$ là góc giữa vận tốc của nó và vĩ tuyến. Chứng tỏ rằng $r\cos\alpha$ không đổi. Chứng tỏ rằng một điểm xuất phát dọc theo một vĩ tuyến bán kính $r_0$ không bao giờ đến gần trục hơn $r_0$.
:::

::: exercise exr:symn-so2 {level=2}
Cho $L = \frac12m\lvert\mathbf{v}\rvert^2 + \frac12eB(x_1v_2 - x_2v_1)$ trên mặt phẳng. Chứng tỏ rằng $SO(2)$ giữ nguyên $L$ và tìm ánh xạ động lượng. Mômen động lượng có không đổi không?
:::

::: exercise exr:symn-oscillator {level=2}
Dùng @prop:symn-similarity để tìm xem chu kỳ của $x'' = -x^{2n-1}$, $n \ge 1$, phụ thuộc vào biên độ thế nào. Với $n$ nào thì nó không phụ thuộc vào biên độ?
:::

::: exercise exr:symn-virial {level=2}
Chứng minh @prop:symn-virial.
:::

::: exercise exr:symn-spherical {level=2}
Suy ra @eq:symn-spherical-r. Với $c \ne 0$ hãy tìm góc $\theta_0$ mà tại đó $U_{\mathrm{eff}}$ nhỏ nhất, và chứng tỏ rằng các dao động nhỏ của $\theta$ quanh nó có tần số góc $\nu$ với $\nu^2 = \frac g\ell(1 + 3\cos^2\theta_0)/\cos\theta_0$.
:::

::: exercise exr:symn-lean {level=2 lean=true}
Chứng minh trong Lean đồng nhất thức Jacobi của tích có hướng, và công thức móc đứng sau @prop:symn-so3. Mathlib có `jacobi_cross`, `lie_lie` và thể hiện `Cross.lieRing`.

```lean
example (a b c : Fin 3 → ℝ) :
    crossProduct a (crossProduct b c) + crossProduct b (crossProduct c a)
      + crossProduct c (crossProduct a b) = 0 := by
  sorry

attribute [local instance] Cross.lieRing

example (a b c : Fin 3 → ℝ) :
    ⁅⁅a, b⁆, c⁆ = crossProduct a (crossProduct b c) - crossProduct b (crossProduct a c) := by
  sorry
```
:::

::: lean exr:symn-lean
:::

::: exercise exr:symn-three-bodies {level=2 compute=true}
Tính chuyển động của @ex:symn-three-bodies với $0 \le t \le 5$ bằng phương pháp Runge-Kutta và các bước $h = 0.02$, $0.01$, $0.005$. Ghi lại các sai số lớn nhất của $\mathbf{P}$, $\mathbf{K}$, $\mathbf{M}$ và $E$. Sai số nào trong chúng giảm như $h^4$?
:::

::: exercise exr:symn-noether {level=3}
Chứng minh @prop:symn-up-to-derivative. Suy ra rằng $I_X$ không đổi dọc theo các chuyển động nếu $X$ giữ nguyên $L$. Sau đó lấy $L = \frac12m\lvert\mathbf{v}\rvert^2 - mgz$ và $X = \mathbf{e}_3$, và tìm $f$ và tích phân.
:::

::: exercise exr:symn-equivariance {level=3}
Viết $\Phi_g(p) = g \cdot p$. Chứng tỏ rằng $\xi_Q(g \cdot p) = d(\Phi_g)_p\bigl( (\mathrm{Ad}_{g^{-1}}\xi)_Q(p) \bigr)$. Sau đó chứng minh @prop:symn-equivariance.
:::

::: exercise exr:symn-ten-integrals {level=3}
Chứng minh @prop:symn-ten-integrals. Với phần 1, trước hết chứng tỏ rằng $U(R\mathbf{x} + \mathbf{b}) - U(\mathbf{x})$ không phụ thuộc vào $\mathbf{x}$.
:::

::: exercise exr:symn-boost {level=3}
Chứng minh @prop:symn-boost.
:::

::: exercise exr:symn-noether1918 {level=4 source=noether1918}
Noether nghiên cứu các tích phân mà một nhóm các phép biến đổi giữ nguyên. Định lý thứ nhất của bà nói về một nhóm có $\rho$ tham số, và định lý thứ hai nói về một nhóm phụ thuộc vào $\rho$ hàm tùy ý. Viết $\mathcal{E}_i = \frac{d}{dt}\frac{\partial L}{\partial v^i} - \frac{\partial L}{\partial q^i}$ dọc theo một đường cong.

1. Cho các trường $X_1, \dots, X_\rho$ giữ nguyên $L$. Chứng tỏ rằng dọc theo mọi đường cong trơn, là chuyển động hay không, $\sum_i \mathcal{E}_iX_a^i$ là đạo hàm của một hàm của trạng thái, với mỗi $a$.
2. Với $\hat{L}$ của @eq:symn-extended chứng tỏ rằng $\hat{L}(q, t, \kappa w, \kappa u) = \kappa\hat{L}(q, t, w, u)$ với $\kappa > 0$. Kết luận rằng $\int\hat{L}\,d\tau$ không thay đổi dưới mọi phép đổi tham số có đạo hàm dương.
3. Cho $\hat{\mathcal{E}}_i$, $\hat{\mathcal{E}}_t$ ứng với $\hat{L}$. Chứng tỏ rằng $\sum_i \hat{\mathcal{E}}_iw^i + \hat{\mathcal{E}}_tu = 0$ dọc theo mọi đường cong.
4. Chứng tỏ rằng ma trận các đạo hàm cấp hai của $\hat{L}$ theo $(w, u)$ không bao giờ khả nghịch.
:::

::: exercise exr:symn-jacobi {level=4 source=jacobi1836}
Hai vật có khối lượng $1 - \mu$ và $\mu$, $0 < \mu < 1$, chuyển động trên các đường tròn quanh khối tâm của chúng, cách nhau một khoảng $1$ và với tốc độ góc $1$, với $G = 1$. Một vật thứ ba, quá nhẹ để tác dụng lên chúng, chuyển động trong mặt phẳng của chúng. Trong hệ quy chiếu quay cùng với chúng, chúng ở yên tại $(-\mu, 0)$ và $(1 - \mu, 0)$. Cho $r_1$ và $r_2$ là các khoảng cách từ $\mathbf{y} = (y_1, y_2)$ đến chúng, và
$$ V(\mathbf{y}) = -\frac{1 - \mu}{r_1} - \frac{\mu}{r_2} - \tfrac12\lvert\mathbf{y}\rvert^2 . $$

1. Chứng tỏ rằng $\frac12\lvert\mathbf{y}'\rvert^2 + V(\mathbf{y})$ không đổi. (Nhiều cuốn sách dùng $-2$ lần số này.)
2. Chứng tỏ rằng có đúng hai vị trí cân bằng có $y_2 \ne 0$, và chúng có $r_1 = r_2 = 1$.
3. Chứng tỏ rằng có đúng ba vị trí cân bằng có $y_2 = 0$, mỗi khoảng mà hai vật để lại trên đường thẳng có một vị trí.
4. Hãy tính cả năm vị trí và các giá trị của $V$ với $\mu = 0.01$.
:::
