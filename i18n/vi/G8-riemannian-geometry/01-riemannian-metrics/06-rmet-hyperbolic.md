---
title: "Không gian hyperbolic"
source: content/G8-riemannian-geometry/01-riemannian-metrics/06-rmet-hyperbolic.md
source_hash: "552f16e8"
translator: agent
reviewed_by: ""
---

Mặt cầu là tập $x \cdot x = 1$ trong $\mathbb{R}^{n+1}$. Bây giờ hãy đổi một dấu trong tích vô hướng:
$$ \langle x, y \rangle_{\mathrm{L}} = x_1 y_1 + \dots + x_n y_n - x_{n+1} y_{n+1} . $$ {#eq:rmet-lorentz}
Đây là dạng song tuyến tính đối xứng có ký số $(n, 1)$ (@def:form-signature). Tập $\langle x, x \rangle_{\mathrm{L}} = -1$ là một mặt hyperboloid có hai tầng, $x_{n+1} \ge 1$ và $x_{n+1} \le -1$. Ta viết $x = (x', x_{n+1})$ với $x' \in \mathbb{R}^n$.

::: definition def:rmet-hyperbolic-space (Không gian hyperbolic)
**Không gian hyperbolic** $\mathbb{H}^n$ là tầng trên, tức là tập các $x$ với $\langle x, x \rangle_{\mathrm{L}} = -1$ và $x_{n+1} > 0$, với mêtric là thu hẹp của $\langle \cdot, \cdot \rangle_{\mathrm{L}}$ lên các không gian tiếp xúc của nó.
:::

Dạng @eq:rmet-lorentz không dương trên $\mathbb{R}^{n+1}$, nên ta phải kiểm tra rằng nó dương trên các không gian tiếp xúc. Tầng này là đồ thị của $x_{n+1} = \sqrt{1 + |x'|^2}$, một đa tạp có số chiều $n$. Một vectơ tiếp xúc $v$ tại $x$ thỏa mãn $\langle x, v \rangle_{\mathrm{L}} = 0$, nên $x' \cdot v' = x_{n+1} v_{n+1}$. Theo bất đẳng thức Cauchy-Schwarz, $x_{n+1}^2 v_{n+1}^2 \le |x'|^2 |v'|^2 = (x_{n+1}^2 - 1) |v'|^2$. Vậy $v_{n+1}^2 < |v'|^2$ nếu $v' \ne 0$, và $v_{n+1} = 0$ nếu $v' = 0$. Do đó $\langle v, v \rangle_{\mathrm{L}} > 0$ với $v \ne 0$.

Ánh xạ $(r, \omega) \mapsto (\sinh r \, \omega, \cosh r)$ phủ $\mathbb{H}^n$. Đạo hàm của nó theo $r$ là $(\cosh r \, \omega, \sinh r)$, với bình phương $\cosh^2 r - \sinh^2 r = 1$. Một vectơ tiếp xúc với $S^{n-1}$ được nhân với $\sinh r$. Vậy
$$ g = dr^2 + \sinh^2 r \, ds^2 , $$ {#eq:rmet-hyperbolic-polar}
và với $n \ge 2$, đây là mêtric tròn xoay có $f = \mathrm{sn}_{-1}$ của @sec:rmet-warped. Với $n = 1$, đường cong $(\sinh r, \cosh r)$ có tốc độ $1$. Vậy $r$ là khoảng cách đến $e_{n+1}$.

## Hình cầu và nửa không gian

Đặt $e = (0, \dots, 0, 1) \in \mathbb{R}^n$. Mô hình quả cầu là hình cầu đơn vị $\{ |b| < 1 \}$ của $\mathbb{R}^n$, và mô hình nửa không gian là $\{ y \in \mathbb{R}^n : y_n > 0 \}$, với các mêtric
$$ g_{\mathrm{ball}} = \frac{4 (db_1^2 + \dots + db_n^2)}{(1 - |b|^2)^2} , \qquad g_{\mathrm{half}} = \frac{dy_1^2 + \dots + dy_n^2}{y_n^2} . $$

::: proposition prop:rmet-hyperbolic-models (Ba mô hình)
Các ánh xạ $\sigma(x) = \frac{x'}{1 + x_{n+1}}$ từ $\mathbb{H}^n$ đến hình cầu và $\kappa(b) = -e + \frac{2(b + e)}{|b + e|^2}$ từ hình cầu đến nửa không gian là các phép đẳng cự.
:::

::: proof
*Ánh xạ $\sigma$.* Đây là phép chiếu từ $(0, -1)$ lên siêu phẳng $x_{n+1} = 0$. Trong dạng cực, $\sigma(\sinh r \, \omega, \cosh r) = \rho \omega$ với $\rho = \frac{\sinh r}{1 + \cosh r} = \tanh \frac{r}{2}$, và $0 \le \rho < 1$. Ánh xạ nghịch đảo của $\sigma$ là
$$ b \mapsto \Big( \frac{2b}{1 - |b|^2}, \frac{1 + |b|^2}{1 - |b|^2} \Big) , $$ {#eq:rmet-sigma-inverse}
nên $\sigma$ là một vi phôi. Bây giờ $d\rho = \frac{dr}{2\cosh^2(r/2)} = \frac{1 - \rho^2}{2} dr$ và $\sinh r = \frac{2\rho}{1 - \rho^2}$. Vậy ở ngoài tâm ta có $dr^2 + \sinh^2 r \, ds^2 = \frac{4}{(1 - \rho^2)^2} ( d\rho^2 + \rho^2 ds^2 )$, và biểu thức trong ngoặc là mêtric phẳng. Tại tâm, đẳng thức đúng theo tính liên tục.

*Ánh xạ $\kappa$.* Đặt $\iota(z) = \frac{2z}{|z|^2}$ với $z \ne 0$. Đạo hàm của nó là
$$ d\iota_z v = \frac{2}{|z|^2} \Big( v - 2 \frac{z \cdot v}{|z|^2} z \Big) , \qquad |d\iota_z v| = \frac{2|v|}{|z|^2} , $$ {#eq:rmet-inversion}
vì biểu thức trong ngoặc là ảnh của $v$ qua phép phản xạ đối với siêu phẳng $z^\perp$. Ta có $\kappa(b) = \iota(b + e) - e$, và $\iota \circ \iota = \mathrm{id}$, nên $\kappa \circ \kappa = \mathrm{id}$ ở nơi mà cả hai vế xác định. Tọa độ cuối cùng của $\kappa(b)$ là
$$ \kappa(b)_n = -1 + \frac{2(b_n + 1)}{|b + e|^2} = \frac{1 - |b|^2}{|b + e|^2} . $$ {#eq:rmet-kappa-height}
Vậy $\kappa(b)$ nằm trong nửa không gian khi và chỉ khi $b$ nằm trong hình cầu. Vì $\kappa$ là nghịch đảo của chính nó nên nó là một vi phôi từ hình cầu lên nửa không gian. Theo @eq:rmet-inversion và @eq:rmet-kappa-height, $\frac{|d\kappa_b v|}{\kappa(b)_n} = \frac{2|v|}{1 - |b|^2}$. Vế trái là độ dài của $d\kappa_b v$ trong $g_{\mathrm{half}}$, và vế phải là độ dài của $v$ trong $g_{\mathrm{ball}}$.
:::

Với $n = 2$, mô hình nửa không gian là mặt phẳng hyperbolic của @def:ccs-hyperbolic-plane, với $K = -1$ (@thm:ccs-hyperbolic-curvature). @fig:rmet-models cho thấy ba đường trắc địa của nó (@thm:ccs-hyperbolic-geodesics) trong mỗi mô hình.

::: figure fig:rmet-models {fig=g8-rmet-models width=1.0}
Ba đường trắc địa (nét liền, nét đứt, nét chấm) trong ba mô hình của $\mathbb{H}^2$. (a) Trên mặt hyperboloid, mỗi đường nằm trong một mặt phẳng qua $0$. (b) Trong đĩa, chúng là hai đường kính và một cung gặp đường tròn đơn vị theo góc vuông. (c) Trong nửa mặt phẳng, chúng là một đường thẳng đứng và hai nửa đường tròn có tâm trên trục $x$.
:::

::: example ex:rmet-half-plane-distance (Một đoạn thẳng không phải là đường ngắn nhất)
Trong nửa mặt phẳng, cho $p = (-1, 1)$ và $q = (1, 1)$. Đoạn thẳng nằm ngang có độ cao $1$, nên độ dài của nó là $2$. Hai điểm này cũng nằm trên nửa đường tròn $x = \sqrt2\cos\theta$, $y = \sqrt2\sin\theta$. Tốc độ của nó là $\frac{1}{\sin\theta}$, với nguyên hàm $\ln\tan\frac{\theta}{2}$. Vậy cung từ $\frac{\pi}{4}$ đến $\frac{3\pi}{4}$ có độ dài $2\ln(1 + \sqrt2) = 1.76275$. Đây là khoảng cách, theo @eq:rmet-half-space-distance trong mục tiếp theo.
:::

::: check chk:rmet-hyperbolic
1. Ánh xạ $\sigma$ biến $(\sinh 1, 0, \dots, 0, \cosh 1)$ thành điểm nào của hình cầu?
2. Ánh xạ $\kappa$ biến tâm của hình cầu thành điểm nào?
3. Đoạn thẳng đứng từ $(0, 1)$ đến $(0, 5)$ trong nửa mặt phẳng có độ dài bằng bao nhiêu?
:::
