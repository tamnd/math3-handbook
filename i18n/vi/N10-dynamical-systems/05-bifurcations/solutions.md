---
title: Lời giải
source: content/N10-dynamical-systems/05-bifurcations/solutions.md
source_hash: "4c1bab67"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bif-families
1. Nhân tử của nó tại $0$ bằng $\frac12$ với mọi $\mu$, nên điểm bất động là hyperbolic tại $\mu = 0$, và theo @prop:bif-hyperbolic chân dung pha gần $0$ không thay đổi với $\mu$ gần $0$.
2. Với $\mu = 0.1$, các điểm cân bằng là $0$ và $0.1$, với các trị riêng $f_x = \mu - 2x$ bằng $0.1$ và $-0.1$. Ánh xạ thời gian một có các nhân tử $e^{0.1} = 1.105$ tại $0$ và $e^{-0.1} = 0.905$ tại $0.1$.
3. Không. Với $f(x, \mu) = \mu\sin x$ ta có $f(0, \mu) = 0$, $f_x(0, 1) = \cos 0 = 1$ và $f_{x\mu}(0, 1) = 1$, nhưng $f_{xx}(0, 1) = -\sin 0 = 0$, nên điều kiện cuối của @eq:bif-transcritical-test thất bại. Các điểm bất động gần $0$ là $0$ và các nghiệm của $\sin x / x = 1/\mu$, hai điểm đối xứng với $\mu > 1$: một rẽ nhánh chĩa.
:::

::: answer chk:bif-saddle-node
1. $f(0, 0) = 0$, $f_x = 1 - 2x$ bằng $1$ tại $0$, $f_{xx} = -2 \ne 0$ và $f_\mu = 1 \ne 0$. Các điểm bất động thỏa $\mu - x^2 = 0$, nên $\rho(x) = x^2$, và $\rho''(0) = 2 = -f_{xx}/f_\mu$.
2. Các điểm bất động thỏa $\mu = xe^{-x}$; với $\mu = 0.2$ chúng là $0.2592$ và $2.5426$. Nhân tử $\mu e^x$ bằng $x$ tại một điểm bất động, nên $0.2592$ hút với nhân tử $0.2592$, và $2.5426$ đẩy.
3. Ở đây $f_\mu(x, \mu) = x(1 - x)$, nên $f_\mu(0, 1) = 0$: điểm $0$ bất động với mọi $\mu$. Điều kiện cuối của @eq:bif-fold-test thất bại, và rẽ nhánh là xuyên tới hạn (@ex:bif-logistic-transcritical).
:::

::: answer chk:bif-normal-forms
1. Các đơn thức $y^\alpha e_i$ với $\lambda_i = \lambda^\alpha$. Ở bậc $2$, $\lambda^\alpha$ bằng $\frac14$, $\frac18$ hoặc $\frac1{16}$ với $\alpha = (2, 0)$, $(1, 1)$, $(0, 2)$. Chỉ có $\frac14 = \lambda_2$ xuất hiện, nên $y_1^2 e_2$ là cộng hưởng. Ở bậc $3$, các giá trị là $\frac18, \frac1{16}, \frac1{32}, \frac1{64}$, và không đơn thức nào cộng hưởng.
2. Ở đây $a = 1$, $b = 0$, nên $c = a/2 = \frac12$, và ánh xạ mới là $-y + y^3 + O(y^4)$ theo @eq:bif-flip-normal, với hệ số bậc ba $a^2 + b = 1$.
3. $z^p \bar z^q$ là cộng hưởng khi $p = q + 1$. Vậy $z^2 \bar z$ là cộng hưởng, còn $z^3$ thì không.
:::

::: answer chk:bif-hopf
1. $f = -x^3$, $g = -y^3$, nên $f_{xxx} = g_{yyy} = -6$ và mọi đạo hàm cấp hai triệt tiêu. Khi đó $a = -12/16 = -\frac34$.
2. Bán kính là $\sqrt{\alpha'(0)\mu/|a|} = \sqrt\mu$, đó là bán kính chính xác.
3. $r^2 = \frac12 (1 \pm \sqrt{0.6})$, nên $r = 0.3357$ và $r = 0.9420$. Giữa hai giá trị đó $r' = r(\mu + r^2 - r^4) > 0$, vì $\mu + r^2 - r^4 = -0.1 + 0.25 - 0.0625 = 0.0875$ tại $r = 0.5$. Vậy nghiệm đi ra ngoài tới quỹ đạo hút bán kính $0.9420$.
:::

::: answer chk:bif-flip
1. $\lambda(\mu) = -(1 + \mu)$, $\lambda'(0) = -1$, $f_{xx} = 2$, $f_{xxx} = 0$, nên $c = 1 > 0$. Chu trình tồn tại khi $\lambda'(0)\mu/c = -\mu < 0$, tức là với $\mu > 0$, và nó hút.
2. Nếu $f$ tăng thì $f'(p) \ge 0$, nên nhân tử không thể bằng $-1$. Hơn nữa $f$ không thể có điểm có chu kỳ nguyên tố $2$: nếu $x < f(x)$ thì $f(x) \le f^2(x)$, nên $f^2(x) \ne x$, và trường hợp $x > f(x)$ cũng vậy.
3. $4 + 2\mu - \mu^2 = 4 + 6.4 - 10.24 = 0.16$, so với $1 - 4 \cdot 0.2 = 0.2$. Hiệu số là số hạng $-\nu^2 = -0.04$ của nhân tử chính xác.
:::

::: answer chk:bif-neimark-sacker
1. Ánh xạ quay một góc $2\pi/5$ và nhân bán kính với $1 + \mu$. Với $\mu < 0$, mọi quỹ đạo dần tới $0$, với $\mu > 0$ chúng đi ra vô cùng, và với $\mu = 0$ mọi đường tròn quanh $0$ đều bất biến. Không có đường cong bất biến cô lập nào với $\mu \ne 0$: hệ số bậc ba là $d = 0$, và @thm:bif-neimark-sacker không áp dụng được.
2. $\lambda_0 = i$ có $\lambda_0^4 = 1$, nên điều kiện @eq:bif-strong-resonance thất bại với $k = 4$.
3. Biệt thức $1 - 4(\mu - 1)$ âm với $\mu > \frac54$. Tại $\mu = 2.1$, môđun là $\sqrt{\mu - 1} = \sqrt{1.1} = 1.0488$.
:::

::: answer chk:bif-global
1. $2\pi/\sqrt{3} = 3.628$.
2. Phân tích Hopf là địa phương: nó mô tả trường trong một lân cận nhỏ của $(1, 0)$ và các quỹ đạo bán kính khoảng $2\sqrt{\mu + 1}$. Tại $\mu_c$, quỹ đạo tuần hoàn lớn và gặp điểm yên ngựa tại $(0, 0)$, ở xa lân cận đó, và các trị riêng tại cả hai điểm cân bằng vẫn hyperbolic ở đó.
3. Rẽ nhánh yên-nút trên đường tròn bất biến, nơi chu kỳ tăng như $|\mu - \mu_c|^{-1/2}$; gần một vòng lặp đồng luân, chu kỳ chỉ tăng như $-\ln|\mu - \mu_c|$.
:::

## Bài tập

::: solution exr:bif-fold-flow
1. Các điểm cân bằng thỏa $\cosh x = \mu$. Với $\mu < 1$ không có điểm nào, với $\mu = 1$ chỉ có $x = 0$, và với $\mu > 1$ có hai điểm, $x = \pm \operatorname{arccosh} \mu$. Đạo hàm $-\sinh x$ âm tại điểm dương, điểm này hút, và dương tại điểm âm, điểm này đẩy.
2. Với $f = \mu - \cosh x$: $f(0, 1) = 0$, $f_x(0, 1) = -\sinh 0 = 0$, $f_{xx}(0, 1) = -1 \ne 0$ và $f_\mu = 1 \ne 0$.
3. Đường cong $\mu = \cosh x$ trong mặt phẳng $(\mu, x)$ mở sang phải từ đỉnh $(1, 0)$ của nó; nửa trên là hút và nửa dưới là đẩy.
:::

::: solution exr:bif-transcritical-flow
1. Các điểm cân bằng là $0$, $\mu$ và $-1$; gần $0$ chỉ có $0$ và $\mu$. Trị riêng tại $0$ là $f_x(0, \mu) = \mu$, và tại $\mu$ là $-\mu(1 + \mu)$.
2. $f = \mu x + (\mu - 1)x^2 - x^3$, nên $f_x(0, 0) = 0$, $f_{x\mu}(0, 0) = 1$ và $f_{xx}(0, 0) = -2$. @prop:bif-transcritical cho $q'(0) = -2 \cdot 1/(-2) = 1$, và thật vậy $q(\mu) = \mu$. Các trị riêng $\pm f_{x\mu}\mu = \pm\mu$ khớp với $\mu$ và $-\mu(1 + \mu)$ ở cấp một.
3. Với $\mu < 0$, điểm cân bằng $0$ hút và $\mu$ đẩy; với $\mu > 0$ thì ngược lại.
:::

::: solution exr:bif-logistic-multiplier
1. $f_\mu'(x) = \mu(1 - 2x)$, nên nhân tử bằng $\mu$ tại $0$ và $\mu(1 - 2p_\mu) = 2 - \mu$ tại $p_\mu$.
2. $0$ hút với $0 < \mu < 1$. $p_\mu$ hút khi $|2 - \mu| < 1$, tức là $1 < \mu < 3$.
3. Tại $\mu = 1$, cả hai nhân tử bằng $1$, và hai điểm bất động cắt nhau: một rẽ nhánh xuyên tới hạn (@ex:bif-logistic-transcritical). Tại $\mu = 3$, nhân tử $2 - \mu$ bằng $-1$: rẽ nhánh lật của @prop:bif-logistic-flip.
:::

::: solution exr:bif-brusselator
1. $y' = 0$ cho $x^2 y = Bx$, và khi đó $x' = A - x = 0$, nên $x = A$ và $y = B/A$. Ma trận Jacobi của @ex:bif-brusselator có vết $B - 1 - A^2$ và định thức $-(B - 1)A^2 + A^2 B = A^2$.
2. Các trị riêng là $\frac12 \operatorname{tr} J \pm \frac12 \sqrt{(\operatorname{tr} J)^2 - 4A^2}$. Gần $B_c = 1 + A^2$, vết nhỏ và các trị riêng là phức, với $\alpha(B) = \frac12 (B - B_c)$, nên $\alpha'(B_c) = \frac12$, và $\omega(B_c) = \sqrt{\det J} = A$.
3. Với $A = 1$, $a = -\frac38$, và $r \approx \sqrt{\alpha'(B - B_c)/|a|} = \sqrt{0.5 \cdot 0.03 \cdot 8/3} = 0.2$.
:::

::: solution exr:bif-normal-form-cubic
1. Nghịch đảo của $h(y) = y + cy^2$ là $h^{-1}(z) = z - cz^2 + 2c^2 z^3 + O(z^4)$. Trước hết, $f(h(y)) = y + (a + c)y^2 + (2ac + b)y^3 + O(y^4)$. Áp dụng $h^{-1}$, với $z^2 = y^2 + 2(a + c)y^3 + O(y^4)$,
$$ g(y) = y + (a + c)y^2 + (2ac + b)y^3 - cy^2 - 2c(a + c)y^3 + 2c^2 y^3 + O(y^4) = y + ay^2 + by^3 + O(y^4) . $$
Điều này khớp với việc đếm cộng hưởng: với $\lambda = 1$, mọi đơn thức đều cộng hưởng, và $L_A h_m = h_m - h_m = 0$.
2. $x + \mu + x^2 + x^3 = x$ cho $\mu = -x^2 - x^3 = -x^2(1 + x)$.
3. $y^2 = x^2(1 + x)$, nên $\mu = -y^2$, và các điểm bất động của $y \mapsto y + \mu + y^2$ thỏa cùng phương trình. Hơn nữa $dy/dx = \sqrt{1 + x} + x/(2\sqrt{1 + x}) = (2 + 3x)/(2\sqrt{1 + x})$, dương với $x > -\frac23$. Vậy $y$ là một tọa độ gần $0$ biến đường cong các điểm bất động thành parabol của dạng chuẩn.
:::

::: solution exr:bif-lyapunov-system
1. Ở đây $\omega = 1$, $f = x^2$ và $g = x^2$. Các đạo hàm khác không duy nhất là $f_{xx} = g_{xx} = 2$, nên $a = \frac{1}{16}(-f_{xx} g_{xx}) = -\frac14$. Theo @eq:bif-hopf-displacement, độ dịch chuyển vào khoảng $2\pi a r_0^3/\omega = -\frac{\pi}{2} \cdot 10^{-6} = -1.571 \cdot 10^{-6}$. Giá trị tính được $-1.56 \cdot 10^{-6}$ sai khác bởi các số hạng cấp $r_0^4$.
2. Phép quay $u' = y$, $y' = -u$ theo chiều kim đồng hồ. Với $v = -y$, hệ là $u' = -v$, $v' = u + u^2 + uv$. Vậy $f = 0$, $g = u^2 + uv$, với $g_{uu} = 2$, $g_{uv} = 1$, $g_{vv} = 0$ và không có đạo hàm cấp ba. Khi đó $a = \frac{1}{16}\big( -g_{uv}(g_{uu} + g_{vv}) \big) = -\frac{2}{16} = -\frac18$.
:::

::: solution exr:bif-flip-cubic
1. $\lambda(\mu) = -(1 + \mu)$, nên $\lambda'(0) = -1$. $f_{xx}(0, 0) = 0$ và $f_{xxx} = 6$, nên $c = 1$. Chu trình tồn tại với $\lambda'(0)\mu/c = -\mu < 0$, tức là $\mu > 0$, và nó hút vì $c > 0$.
2. Một chu trình $\{ x, -x \}$ với $x \ne 0$ cần $f(x) = -x$, vì $f$ lẻ: $-(1 + \mu)x + x^3 = -x$ cho $x^2 = \mu$. Vậy chu trình là $\{ \sqrt\mu, -\sqrt\mu \}$. Nó là chu trình duy nhất gần $0$ theo @thm:bif-flip.
3. $f'(x) = -(1 + \mu) + 3x^2 = 2\mu - 1$ tại $x = \pm\sqrt\mu$, nên nhân tử là $(2\mu - 1)^2 = 1 - 4\mu + 4\mu^2$. @eq:bif-flip-multiplier dự đoán $1 + 4\lambda'(0)\mu = 1 - 4\mu$ ở cấp một. Chu trình hút khi $|2\mu - 1| < 1$, tức là $0 < \mu < 1$.
:::

::: solution exr:bif-snic-integral
1. $\sin^3\theta$ nhận mọi giá trị trong $[-1, 1]$, nên có các điểm cân bằng khi và chỉ khi $|\mu| \le 1$. Giá trị lớn nhất $1$ chỉ đạt tại $\theta = \pi/2$. Vậy khi $\mu \uparrow 1$, hai nghiệm của $\sin^3\theta = \mu$ gần $\pi/2$ gặp nhau tại đó.
2. Với $\theta = \pi/2 + u$, $\sin\theta = \cos u = 1 - u^2/2 + O(u^4)$, nên $\sin^3\theta = 1 - \frac32 u^2 + O(u^4)$.
3. $\theta' = (\mu - 1) + \frac32 u^2 + O(u^4)$. Chỗ thắt mất thời gian $\int_{\mathbb{R}} du/((\mu - 1) + \frac32 u^2) = \pi/\sqrt{\frac32(\mu - 1)}$ ở bậc chính, và phần còn lại của đường tròn mất một thời gian bị chặn. Vậy $C = \pi\sqrt{2/3} = 2.565$.
:::

::: solution exr:bif-henon-flip
1. Ma trận Jacobi là $\left(\begin{smallmatrix} -2ax & 1 \\ b & 0 \end{smallmatrix}\right)$, với vết $-2ax$ và định thức $-b$. Vậy đa thức đặc trưng là $\lambda^2 + 2ax\lambda - b$.
2. $\lambda = -1$ cho $1 - 2ax - b = 0$, nên $x = (1 - b)/(2a)$. Một điểm bất động thỏa $ax^2 + (1 - b)x - 1 = 0$. Thay vào cho $(1 - b)^2/(4a) + (1 - b)^2/(2a) = 1$, nên $a = \frac34 (1 - b)^2$.
3. Với $b = 0.3$: $a_1 = 0.75 \cdot 0.49 = 0.3675$, $x = 0.7/0.735 = 0.9524$, $y = bx = 0.2857$. Tích các nhân tử là $-b$, nên nhân tử thứ hai là $0.3$. Các kiểm thử của @alg:bif-continuation tìm ra điểm lật này.
:::

::: solution exr:bif-delayed-logistic
1. Tại $(0, 0)$, ma trận Jacobi là $\left(\begin{smallmatrix} 0 & 1 \\ 0 & \mu \end{smallmatrix}\right)$, với các nhân tử $0$ và $\mu$. Nó hút với $0 < \mu < 1$.
2. Các nghiệm của $\lambda^2 - \lambda + (\mu - 1)$ là $\frac12 (1 \pm \sqrt{5 - 4\mu})$, thực với $\mu \le \frac54$. Với $1 < \mu \le \frac54$, $0 \le \sqrt{5 - 4\mu} < 1$, nên cả hai nghiệm nằm trong $(0, 1)$.
3. Tại $\mu = 2$, $\lambda = \frac12 (1 \pm i\sqrt3) = e^{\pm i\pi/3}$, với argument $\pi/3$. Tại $\mu = 2.1$, môđun là $\sqrt{1.1} = 1.0488$.
:::

::: solution exr:bif-subcritical-radii
1. $\mu + r^2 - r^4 = 0$ cho $r^2 = \frac12 (1 \pm \sqrt{1 + 4\mu})$. Với $-\frac14 < \mu < 0$, cả hai giá trị đều dương, và có hai quỹ đạo tuần hoàn. Với $\mu > 0$, chỉ dấu $+$ cho $r^2 > 0$, nên có một quỹ đạo.
2. Đạo hàm là $\mu + 3r^2 - 5r^4$. Trên một quỹ đạo tuần hoàn $\mu = r^4 - r^2$, nên đạo hàm bằng $2r^2 - 4r^4 = 2r^2(1 - 2r^2)$. Nó âm, và quỹ đạo hút, khi $r^2 > \frac12$, ứng với dấu $+$. Nó dương, và quỹ đạo đẩy, với dấu $-$.
3. Tại $\mu = -\frac14$, hai bán kính trùng nhau tại $r^2 = \frac12$, và ở đó $2r^2(1 - 2r^2) = 0$.
:::

::: solution exr:bif-ns-model
1. Với $z = re^{i\varphi}$, $f_\mu(z) = r(1 + \mu - r^2) e^{i(\varphi + \theta_0)}$. Vậy $r \mapsto g(r) = r(1 + \mu - r^2)$, $\varphi \mapsto \varphi + \theta_0$, miễn là $r^2 < 1 + \mu$.
2. $g(\sqrt\mu) = \sqrt\mu$, nên đường tròn là bất biến. Cho $0 < \mu \le \frac12$. Hàm $g$ tăng trên $(0, r_m]$ với $r_m = \sqrt{(1 + \mu)/3} \ge \sqrt\mu$, và $g(r) > r$ với $r < \sqrt\mu$, $g(r) < r$ với $r > \sqrt\mu$. Vậy trên $(0, r_m]$, quỹ đạo của $r$ di chuyển đơn điệu tới $\sqrt\mu$. Với $r_m < r < 1$, $0 < g(r) \le g(r_m) = \frac23 (1 + \mu) r_m \le r_m$, nên một bước đưa vào $(0, r_m]$. Với $-1 < \mu \le 0$ và $0 < r < \sqrt{1 + \mu}$, $0 < g(r) < r$, nên $r$ giảm tới một điểm bất động của $g$ trong $[0, r)$, điểm đó chỉ có thể là $0$.
3. Trên đường tròn, ánh xạ là phép quay một góc $\theta_0$, với số quay $\theta_0/2\pi$ modulo $1$. Nó có các quỹ đạo tuần hoàn trên đó khi và chỉ khi $\theta_0/2\pi$ hữu tỉ, và khi đó mọi điểm của đường tròn đều tuần hoàn.
:::

::: solution exr:bif-pitchfork-theorem
1. $h(x, \mu) = \int_0^1 f_x(sx, \mu) \, ds$ là $C^4$, và nó chẵn vì $f_x$ chẵn theo $x$. Khi đó $h(0, \mu) = f_x(0, \mu)$, nên $h(0, 0) = 0$ và $h_\mu(0, 0) = f_{x\mu}(0, 0)$. Hơn nữa $h_{xx}(0, 0) = \int_0^1 s^2 f_{xxx}(0, 0) \, ds = \frac13 f_{xxx}(0, 0)$.
2. Các điểm cân bằng khác $0$ là các không điểm của $h$ với $x \ne 0$. Vì $h_\mu(0, 0) \ne 0$, @thm:bder-implicit-function cho chúng gần $(0, 0)$ dưới dạng một đường cong $C^4$ $\mu = m(x)$. Theo tính duy nhất, $m$ chẵn, nên $m'(0) = m'''(0) = 0$. Lấy đạo hàm hai lần $h(x, m(x)) = 0$ tại $0$ cho $h_{xx} + h_\mu m''(0) = 0$, nên $m''(0) = -f_{xxx}/(3f_{x\mu})$, điều này cho $m$ như đã nêu.
3. Đặt $k = -f_{xxx}/(6f_{x\mu})$. Khi đó $m$ đơn điệu ở mỗi phía của $0$, với các giá trị cùng dấu với $k$. Vậy với $\mu$ nhỏ cùng dấu đó có đúng hai nghiệm $\pm x(\mu)$, với $x^2 = (\mu/k)(1 + o(1))$, và không có nghiệm nào ở phía kia. Tại một điểm như vậy $h = 0$, nên $f_x = h + xh_x = xh_x$. Như trong chứng minh của @thm:bif-flip, $h_x = -h_\mu m'(x) = -f_{x\mu} \cdot 2kx(1 + o(1)) = \frac13 f_{xxx} x(1 + o(1))$. Vậy $f_x = \frac13 f_{xxx}x^2(1 + o(1))$, âm khi $f_{xxx} < 0$.
4. $f = \mu\sin x - x^3$ lẻ, $f_x(0, \mu) = \mu$, $f_{x\mu}(0, 0) = 1$ và $f_{xxx}(0, 0) = -\mu - 6 = -6$. Vậy với $\mu > 0$ nhỏ có hai điểm cân bằng hút với $x^2 = \mu(1 + o(1))$ ngoài $0$, điểm này đẩy. Với $\mu < 0$, $0$ là điểm cân bằng duy nhất gần $0$, và nó hút. Đây là một rẽ nhánh chĩa trên tới hạn.
:::

::: solution exr:bif-hopf-average
1. $r' = \cos\theta \, x' + \sin\theta \, y'$. Các số hạng tuyến tính cho $-\omega r\cos\theta\sin\theta + \omega r\sin\theta\cos\theta = 0$, và các số hạng bậc ba cho $r^3\Phi(\theta)$ theo tính thuần nhất. Tương tự $r\theta' = \cos\theta \, y' - \sin\theta \, x' = \omega r + r^3(\cos\theta \, g - \sin\theta \, f)$, nên $\theta' = \omega + r^2\Psi(\theta)$.
2. $dr/d\theta = r^3\Phi/(\omega + r^2\Psi) = r^3\Phi/\omega + O(r^5)$. Vậy $r(\theta) = r_0 + O(r_0^3)$, khi đó $r^3 = r_0^3 + O(r_0^5)$, và tích phân trên $[0, 2\pi]$ cho công thức.
3. Viết $c = \cos\theta$, $s = \sin\theta$. Các số hạng của $\Phi$ có lũy thừa lẻ của $c$ hoặc của $s$ có trung bình $0$. Phần còn lại là $f_{30}c^4 + f_{12}c^2 s^2 + g_{21}c^2 s^2 + g_{03}s^4$. Các trung bình là $\langle c^4 \rangle = \langle s^4 \rangle = \frac38$ và $\langle c^2 s^2 \rangle = \frac18$. Vậy trung bình của $\Phi$ là $\frac18 (3f_{30} + f_{12} + g_{21} + 3g_{03})$. Vì $f_{xxx} = 6f_{30}$, $f_{xyy} = 2f_{12}$, $g_{xxy} = 2g_{21}$ và $g_{yyy} = 6g_{03}$, giá trị này là $\frac1{16}(f_{xxx} + f_{xyy} + g_{xxy} + g_{yyy})$, và ngoặc thứ hai của @eq:bif-lyapunov-coefficient triệt tiêu. Theo phần 2, $P(r_0) - r_0 = (2\pi/\omega) a r_0^3 + O(r_0^5)$ với $a$ là trung bình này, như trong @eq:bif-hopf-displacement.
:::

::: solution exr:bif-transcritical-maps
1. Áp dụng @prop:bif-transcritical cho $F(x, \mu) = f(x, \mu) - x$, hàm này có $F(0, \mu) = 0$, $F_x(0, 0) = 0$, $F_{x\mu} = f_{x\mu}$ và $F_{xx} = f_{xx}$. Gần $0$, các điểm bất động là $0$ và một đường cong $C^1$ $q(\mu)$ với $q(0) = 0$ và $q'(0) = -2f_{x\mu}/f_{xx}$. Các nhân tử là $1 + F_x$, tức là $1 + f_{x\mu}(0, 0)\mu + o(\mu)$ tại $0$ và $1 - f_{x\mu}(0, 0)\mu + o(\mu)$ tại $q(\mu)$. Vậy hai điểm bất động trao đổi tính ổn định tại $\mu = 0$.
2. $xe^{\mu - x} = x$ với $x \ne 0$ cho $x = \mu$. Khi đó $f_x = e^{\mu - x}(1 - x)$ bằng $e^\mu$ tại $0$ và $1 - \mu$ tại $\mu$. Ngoài ra $f_{x\mu}(0, 0) = 1$ và $f_{xx}(0, 0) = -2$, nên $q'(0) = 1$, phù hợp với $q(\mu) = \mu$.
3. Với $\mu > 0$ nhỏ, $e^\mu > 1$ và $0 < 1 - \mu < 1$. Vậy $0$ đẩy và $\mu$ hút.
:::

::: solution exr:bif-homoclinic-period
1. $u = \delta e^{\lambda_+ t}$ đạt $1$ tại $t = \ln(1/\delta)/\lambda_+$. Khi đó $v = e^{\lambda_- t} = \delta^{-\lambda_-/\lambda_+} = \delta^{|\lambda_-|/\lambda_+}$.
2. Chu kỳ là thời gian trong hình vuông cộng với một thời gian bị chặn ở bên ngoài. Với $\delta = K(\mu_c - \mu)$, thời gian trong hình vuông là $\ln(1/\delta)/\lambda_+ = -\ln(\mu_c - \mu)/\lambda_+ - \ln K/\lambda_+$. Gần điểm yên ngựa, trường gần với phần tuyến tính của nó, và phép đổi tọa độ của @thm:hgr-hartman-grobman, hoặc một phép tuyến tính hóa trơn, thay đổi thời gian một lượng bị chặn.
3. Trong @ex:bif-homoclinic, $1/\lambda_+ = 1.52$ tại $\mu_c$, và mỗi thừa số $10$ trong $\mu_c - \mu$ thêm $1.52 \ln 10 = 3.50$ vào chu kỳ. Các chu kỳ tính được $10.25$, $13.73$, $17.23$ chênh nhau $3.48$ và $3.50$.
:::

::: solution exr:bif-hopf-paper
Hopf xét $x' = F(x, \mu)$ trên $\mathbb{R}^n$, giải tích, với $F(0, \mu) = 0$. Ông giả thiết $D_x F(0, \mu)$ có một cặp $\alpha(\mu) \pm i\omega(\mu)$ với $\alpha(0) = 0$, $\omega(0) \ne 0$ và $\alpha'(0) \ne 0$, và không trị riêng nào khác tại $\mu = 0$ là một bội nguyên của $i\omega(0)$. Ông chứng minh rằng có một họ các quỹ đạo tuần hoàn $x(t, \varepsilon)$ với $\mu = \mu(\varepsilon)$, có biên độ khoảng $\varepsilon$ và chu kỳ gần $2\pi/\omega(0)$. Tính ổn định của nó, khi các trị riêng khác có phần thực âm, được quyết định bởi dấu của một hệ số tính từ các số hạng Taylor bậc $2$ và $3$, đó là hệ số Lyapunov thứ nhất. Hopf không giả thiết hệ số này khác không. Thay vào đó, ông nhận xét rằng khi nó triệt tiêu, hoặc $\mu(\varepsilon) \equiv 0$, một họ các quỹ đạo tuần hoàn tại tham số tới hạn, hoặc số hạng khác không đầu tiên của $\mu(\varepsilon)$ quyết định phía. Trong phép quy, hệ mở rộng $x' = F(x, \mu)$, $\mu' = 0$ có một đa tạp tâm số chiều $3$ tại $(0, 0)$ theo @thm:stm-center-manifold, đa tạp này hút các quỹ đạo lân cận khi các trị riêng khác nằm trong nửa mặt phẳng trái. Trên đó, hệ là một họ các trường phẳng thỏa các giả thiết của @thm:bif-hopf, và các quỹ đạo tuần hoàn gần $0$ nằm trên nó. Xem [@marsden1976], nơi có bản dịch, bình luận và phép quy.
:::

::: solution exr:bif-ns-proof
Với dạng chuẩn đã cắt cụt $r \mapsto (1 + \beta) r + d r^3$, $\varphi \mapsto \varphi + \theta(\beta)$ với $d < 0$ và $\beta > 0$ nhỏ, đường tròn $r_0 = \sqrt{-\beta/d}$ là bất biến, và ánh xạ bán kính có đạo hàm $1 + \beta + 3dr_0^2 = 1 - 2\beta$ tại đó, nên nó hút. Với ánh xạ đầy đủ, viết $r = r_0(1 + \rho)$. Ánh xạ trở thành $\rho \mapsto (1 - 2\beta)\rho + O(\beta\rho^2) + O(\sqrt\beta \, \beta)$, $\varphi \mapsto \varphi + \theta + O(\beta)$, trong đó các số hạng sai số đến từ phần dư $O(r^4)$ và phụ thuộc vào $\varphi$. Trên không gian các hàm Lipschitz $\rho = R(\varphi)$ với $|R| \le C\sqrt\beta$ và hằng số Lipschitz không quá $1$, biến đổi đồ thị ánh xạ đồ thị của $R$ lên đồ thị của một hàm mới $\mathcal{T}R$. Sự co theo bán kính $1 - 2\beta$ mạnh hơn sự thay đổi của các góc, vốn giãn hiệu các góc không quá một thừa số $1 + O(\beta)$. Vậy $\mathcal{T}$ là một ánh xạ co với $\beta$ nhỏ khi $C$ được chọn đủ lớn. Điểm bất động của nó là đường cong bất biến. Kuznetsov thực hiện các ước lượng này, sau phép đổi tham số $\beta = \rho(\mu) - 1$, và chỉ ra rằng đường cong là duy nhất và hút [@kuznetsov2004, Sections 4.6 and 4.7].
:::

::: solution exr:bif-continuation
1. Các điểm bất động thỏa $\mu - x^2 = x$, nên $\mu = x^2 + x$. Một điểm gấp là một điểm quay đầu theo $\mu$: $d\mu/dx = 2x + 1 = 0$ tại $x = -\frac12$, $\mu = -\frac14$. Nhân tử là $-2x$, bằng $-1$ tại $x = \frac12$, $\mu = \frac34$: một điểm lật.
2. Xuất phát tại $(0, 0)$ với bước $0.02$ theo chiều $\mu$ tăng, chương trình báo cáo một điểm lật tại $\mu = 0.75$, $x = 0.5$, chính xác tới $10^{-8}$. Mọi điểm tính được nằm trên $\mu = x^2 + x$ chính xác tới $10^{-10}$. Theo chiều kia, nó báo cáo một điểm gấp tại $\mu = -0.25$, $x = -0.5$. Phép kiểm thử `TestQuadraticFamily` kiểm tra các giá trị này.
3. Tại $\mu = 1$, các điểm bất động là $x = \frac12 (-1 \pm \sqrt5)$, tức là $0.618$ và $-1.618$, với các nhân tử $-1.236$ và $3.236$. Cả hai đều đẩy. Nhánh chỉ tới được $x = -1.618$ sau khi đi qua điểm gấp.
:::

::: solution exr:bif-lean
Nhân ra, $\mu x(1 - x) = x$ là $x(\mu(1 - x) - 1) = 0$. Thừa số thứ hai triệt tiêu khi và chỉ khi $1 - x = 1/\mu$. Chứng minh dưới đây đi theo hướng này. Nó đã được kiểm tra bằng Lean 4 và Mathlib.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

theorem logistic_fixed_points (μ x : ℝ) (hμ : μ ≠ 0) :
    μ * x * (1 - x) = x ↔ x = 0 ∨ x = 1 - 1 / μ := by
  constructor
  · intro h
    have h2 : x * (μ * (1 - x) - 1) = 0 := by linear_combination h
    rcases mul_eq_zero.mp h2 with h0 | h1
    · exact Or.inl h0
    · have h3 : μ * (1 - x) = 1 := by linear_combination h1
      have h4 : 1 - x = 1 / μ := eq_one_div_of_mul_eq_one_right h3
      exact Or.inr (by linarith)
  · rintro (h | h)
    · rw [h]; ring
    · rw [h]; field_simp; ring
```

Bổ đề `eq_one_div_of_mul_eq_one_right` biến $\mu(1 - x) = 1$ thành $1 - x = 1/\mu$, và `field_simp` khử mẫu số trong chiều ngược lại.
:::
