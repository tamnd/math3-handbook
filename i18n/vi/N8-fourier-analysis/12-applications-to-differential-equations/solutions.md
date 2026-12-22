---
title: "Lời giải"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/solutions.md
source_hash: "6d4e8dc0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fpde-examples
1. Thừa số là $e^{t (2\pi i \xi)^3} = e^{-8\pi^3 i \xi^3 t}$, với giá trị tuyệt đối $1$.
2. Thừa số của phương trình Schrödinger có giá trị tuyệt đối $1$ với mọi $\xi$. Các thừa số của nhiệt và của nửa mặt phẳng dần đến $0$. Hàm côsin không có tính chất nào trong hai tính chất ấy.
3. $\hat u_t = -(1 + 4\pi^2 |\xi|^2) \hat u$, nên $\hat u = e^{-t} e^{-4\pi^2 t|\xi|^2} \hat f$ và $u(\cdot, t) = e^{-t} K_t * f$.
:::

::: answer chk:fpde-heat
1. $K_t * K_1 = K_{t + 1}$ theo @prop:fpde-heat-good-kernel.
2. $u_t = 2 = u_{xx}$ và $u(x, 0) = x^2$. Độ tăng là đa thức theo $x$, đều với $0 \le t \le T$, nên @prop:fpde-heat-uniqueness cho $u(\cdot, t) = K_t * f$.
3. $K_t = K_t * \delta \to \delta$ trong $\mathcal{S}'(\mathbb{R}^n)$. Đó không phải là sự hội tụ trong $L^1$. Một giới hạn $h$ trong $L^1$ sẽ bằng $0$ hầu khắp nơi, vì $K_t(x) \to 0$ với $x \ne 0$, nhưng $\lVert K_t \rVert_1 = 1$.
:::

::: answer chk:fpde-wave
1. $u(0, t) = \frac12 \int_{-t}^t g$, và nó là $t$ với $t \le 1$ và là $1$ với $t \ge 1$.
2. Gần $\xi = 0$ nó gần với $2\pi t|\xi|$, và hàm này không có đạo hàm tại $0$. Một hàm tăng ôn hòa có đạo hàm mọi cấp.
3. $\lVert \hat u(t) \rVert_2 = \lVert C_t \hat f \rVert_2 \le \lVert \hat f \rVert_2$. Với $t \ne 0$ ta có $|C_t| < 1$ hầu khắp nơi, nên dấu bằng chỉ xảy ra với $f = 0$.
:::

::: answer chk:fpde-half-plane
1. $u(x, y) = e^{-y} \cos x$. Nó điều hòa, bị chặn và có các giá trị đúng, và chỉ có một hàm như vậy.
2. Mở rộng $u$ bởi $u(x, -y) = -u(x, y)$. Hàm mở rộng điều hòa trên $\mathbb{R}^2$ và $|u| \le |y|$. Vậy nó là một đa thức (@exr:tdis-liouville) có bậc nhiều nhất là $1$ và bằng không với $y = 0$. Do đó $u = cy$ với $0 \le c \le 1$.
3. Chúng bằng nhau, vì các biến đổi $e^{-2\pi y|\xi|} \mathcal{F} f$ và $-i \operatorname{sgn}(\xi) e^{-2\pi y|\xi|} \mathcal{F} f$ có cùng giá trị tuyệt đối hầu khắp nơi.
:::

::: answer chk:fpde-multipliers
1. Phép tịnh tiến $u \mapsto u(\cdot + h)$.
2. Thừa số $1 - 4\pi^2|\xi|^2$ bằng không trên mặt cầu $|\xi| = \frac{1}{2\pi}$. Chẳng hạn $u(x) = \cos x_1$.
3. $\hat \delta = 1$, và $\int (1 + |\xi|^2)^s \, d\xi < \infty$ trên $\mathbb{R}^3$ khi và chỉ khi $s < -\frac32$. Vậy $\delta \in H^s$ với các $s$ này, và nghiệm $\frac{e^{-|x|}}{4\pi|x|}$ của $u - \Delta u = \delta$ nằm trong $H^s$ với $s < \frac12$.
:::

::: answer chk:fpde-schrodinger
1. $u(x, t) = e^{2\pi i k x - 4\pi^2 i k^2 t} = e^{2\pi i k (x - 2\pi k t)}$. Tốc độ là $2\pi k$, một nửa tốc độ $4\pi k$ của bó sóng.
2. Cùng phương trình ấy. Với $v(x, t) = \overline{u(x, -t)}$ ta có $i v_t(x, t) = -i \, \overline{u_t(x, -t)} = \overline{(i u_t)(x, -t)} = -\overline{\Delta u(x, -t)} = -\Delta v(x, t)$.
3. Không, vì $\lVert u(t) \rVert_2 = \lVert f \rVert_2 > 0$ với mọi $t$.
:::

::: answer chk:fpde-link-n4
1. Các số hạng là $(a_k \cos k\pi t + b_k \sin k\pi t) \sin k\pi x$, và mỗi số hạng có chu kỳ $2$ theo $t$.
2. $e^{-4\pi^2 t \xi^2}$, được đọc tại $\xi = \frac k2$ với $k = 1, 2, \dots$.
:::

## Lời giải

::: solution exr:fpde-gaussian
Biến đổi của $e^{-\pi x^2}$ là $e^{-\pi \xi^2}$, nên $\hat u(\xi, t) = e^{-\pi(1 + 4\pi t) \xi^2}$ và
$$ u(x, t) = \frac{1}{\sqrt{1 + 4\pi t}} \, e^{-\pi x^2/(1 + 4\pi t)} . $$
Chiều cao là $(1 + 4\pi t)^{-1/2}$, và diện tích là $\hat u(0, t) = 1$.
:::

::: solution exr:fpde-standing
$u(x, t) = \frac12 \big( \sin(x + t) + \sin(x - t) \big) = \sin x \cos t$. Các điểm $x = k\pi$ với $k \in \mathbb{Z}$ không bao giờ chuyển động. Hai sóng theo hai hướng ngược nhau cộng lại thành một sóng dừng.
:::

::: solution exr:fpde-hyperbolic
Nhân tử là $(2\pi i \xi_1)^2 - (2\pi i \xi_2)^2 = -4\pi^2 (\xi_1^2 - \xi_2^2)$. Nó bằng không trên hai đường thẳng $\xi_1 = \pm \xi_2$. Vậy phép chia không an toàn, và toán tử không phải là eliptic.
:::

::: solution exr:fpde-moments
Hàm $x_j K_t$ lẻ theo $x_j$ và khả tích, nên tích phân của nó là $0$. Theo @eq:ftr-gauss-kernel, $\hat K_t(\xi) = e^{-4\pi^2 t|\xi|^2}$, và $\int (-2\pi i x_j)^2 K_t(x) \, dx = \partial_j^2 \hat K_t(0) = -8\pi^2 t$. Vậy $\int x_j^2 K_t = 2t$, và tổng theo $j$ là $2nt$. Căn bậc hai của trung bình bình phương khoảng cách là $\sqrt{2nt}$, và nó tăng như $\sqrt t$.
:::

::: solution exr:fpde-one-wave
Công thức d’Alembert cho $\frac12 \big( f(x + t) + f(x - t) \big) + \frac12 \big( f(x + t) - f(x - t) \big) = f(x + t)$. Ở đây $u_t = u_x = f'(x + t)$. Vậy $\frac12 \int |u_t|^2 = \frac12 \int |u_x|^2$, và hai phần bằng nhau và không đổi.
:::

::: solution exr:fpde-plane-box
1. Ta có $u(x, y) = \frac1\pi \int_{-1}^{1} \frac{y \, ds}{(x - s)^2 + y^2} = \frac1\pi \Big( \arctan \frac{x + 1}{y} - \arctan \frac{x - 1}{y} \Big)$. Vậy $u(0, 1) = \frac2\pi \arctan 1 = \frac12$.
2. $u(1, y) = \frac1\pi \arctan \frac2y \to \frac12$, trung bình của hai phía của bước nhảy.
:::

::: solution exr:fpde-double-pole
Biến đổi của $e^{-|x|}$ là $\frac{2}{1 + 4\pi^2 \xi^2}$, nên $\hat u = \frac12 \big( \frac{2}{1 + 4\pi^2 \xi^2} \big)^2$. Vậy $u$ là một nửa tích chập của $e^{-|x|}$ với chính nó. Với $x \ge 0$ tích phân của $e^{-|x - y| - |y|}$ trên $y < 0$, trên $0 \le y \le x$ và trên $y > x$ là $\frac12 e^{-x}$, $x e^{-x}$ và $\frac12 e^{-x}$. Vậy
$$ u(x) = \frac12 (1 + |x|) \, e^{-|x|} . $$
Đó là nghiệm duy nhất trong $\mathcal{S}'(\mathbb{R})$ theo @thm:fpde-elliptic. Với $x > 0$ ta được $u' = -\frac12 x e^{-x}$ và $u'' = \frac12 (x - 1) e^{-x}$, và $u'' = u - e^{-|x|}$ liên tục. Nhưng $u'''$ có bước nhảy tại $0$, nên $u$ khả vi liên tục hai lần, và không phải ba lần.
:::

::: solution exr:fpde-multiplier-norm
Định lý Plancherel cho $\lVert T_m f \rVert_2 = \lVert m \mathcal{F} f \rVert_2 \le \lVert m \rVert_\infty \lVert f \rVert_2$. Cho $0 \le c < \lVert m \rVert_\infty$. Tập hợp nơi $|m| > c$ có độ đo dương, nên nó chứa một tập hợp $A$ với $0 < |A| < \infty$. Với $f = \mathcal{F}^{-1} \mathbf{1}_A$ ta được $\lVert T_m f \rVert_2 \ge c \lVert f \rVert_2$. Vậy chuẩn là $\lVert m \rVert_\infty$.

Nếu $|m| = 1$ hầu khắp nơi, thì $T_m$ bảo toàn chuẩn và có nghịch đảo $T_{\bar m}$, nên nó unita. Ngược lại cho $T_m$ unita. Khi đó $\int (|m|^2 - 1) |\mathcal{F} f|^2 = 0$ với mọi $f$. Với $\mathcal{F} f = \mathbf{1}_A$ cho mọi $A$ có độ đo hữu hạn ta được $|m| = 1$ hầu khắp nơi.
:::

::: solution exr:fpde-backward
$u_k(x, t) = e^{-k} e^{-4\pi^2 k^2 t} \cos(2\pi k x)$ là nghiệm của phương trình và có các giá trị $f_k$ tại $t = 0$. Nó là nghiệm bị chặn duy nhất. Theo @prop:fpde-heat-uniqueness, tính từ thời điểm $-1$, một $u$ như vậy thỏa mãn $f_k = K_1 * u(\cdot, -1)$. Vậy $\hat f_k = e^{-4\pi^2 \xi^2} \hat u(\cdot, -1)$ xác định $u(\cdot, -1)$, và cùng với nó mọi giá trị về sau.

Đạo hàm cấp $j$ của $f_k$ nhiều nhất là $(2\pi k)^j e^{-k} \to 0$. Với $t < 0$ ta có $\sup_x |u_k(x, t)| = e^{4\pi^2 k^2 |t| - k} \to \infty$. Vậy nghiệm đi ngược thời gian không phụ thuộc liên tục vào dữ kiện.
:::

::: solution exr:fpde-large-time
Ta có $(K_t * f - M K_t)(x) = \int \big( K_t(x - y) - K_t(x) \big) f(y) \, dy$. Định lý Tonelli và phép đổi thang $x = \sqrt t \, z$ cho
$$ \lVert K_t * f - M K_t \rVert_1 \le \int |f(y)| \, \big\lVert K_1( \cdot - y/\sqrt t) - K_1 \big\rVert_1 \, dy . $$
Khi $t \to \infty$ chuẩn ở bên trong dần đến $0$ với mỗi $y$ (@prop:lsp-translation), và nó nhiều nhất là $2$. Sự hội tụ bị trội cho khẳng định. Nếu hai dữ kiện có cùng tích phân, thì hiệu các nghiệm của chúng dần đến $0$ trong $L^1$: chỉ tổng lượng $M$ được ghi nhớ.
:::

::: solution exr:fpde-plane-growth
Ta có thể lấy $u$ thực và $a \ge 0$. Theo @thm:harm-schwarz-reflection hàm $u$ mở rộng được thành một hàm điều hòa trên $\mathbb{R}^2$ với $u(x, -y) = -u(x, y)$. Nó thỏa mãn $|u(x, y)| \le C (1 + |x| + |y|)^a$, nên nó là một phân bố ôn hòa với $\Delta u = 0$. Theo @exr:tdis-liouville nó là một đa thức. Một đa thức tăng chậm hơn lũy thừa $1$ trên mỗi đường thẳng là hằng số. Hằng số ấy là $u(0, 0) = 0$. Hàm $u = y$ cho thấy rằng $a = 1$ không được phép.
:::

::: solution exr:fpde-poisson-regularity
Đặt $f = -\Delta u$, nên $4\pi^2|\xi|^2 \hat u = \hat f$. Với $|\xi| \ge 1$ ta có $1 + |\xi|^2 \le 2|\xi|^2$, nên
$$ (1 + |\xi|^2)^{s + 2} |\hat u|^2 \le 4 |\xi|^4 (1 + |\xi|^2)^s |\hat u|^2 = \frac{4}{(2\pi)^4} (1 + |\xi|^2)^s |\hat f|^2 , $$
và hàm này khả tích. Với $|\xi| \le 1$ trọng số $(1 + |\xi|^2)^{s + 2}$ bị chặn, và $|\hat u|^2$ khả tích. Vậy $u \in H^{s + 2}(\mathbb{R}^n)$.

Với $u = 1$ ta có $\Delta u = 0$, nằm trong mọi $H^s$, nhưng $\hat u = \delta$ không phải là một hàm. Vậy $u$ không nằm trong $H^s$ nào.
:::

::: solution exr:fpde-decay
1. Với $p = \infty$ đây là @prop:fpde-dispersion, và với $p = 2$ đó là @thm:fpde-schrodinger. Với $2 < p < \infty$,
$$ \lVert u(t) \rVert_p^p = \int |u|^{p - 2} |u|^2 \, dx \le \lVert u(t) \rVert_\infty^{p - 2} \, \lVert u(t) \rVert_2^2 \le \big( (4\pi|t|)^{-n/2} \lVert f \rVert_1 \big)^{p - 2} \, \lVert f \rVert_2^2 . $$
Căn bậc $p$ cho khẳng định, vì $\frac n2 \cdot \frac{p - 2}{p} = n \big( \frac12 - \frac1p \big)$.
2. Cho $\varepsilon > 0$, và chọn $h \in \mathcal{S}(\mathbb{R}^n)$ với $\lVert f - h \rVert_2 \le \varepsilon$. Cho $v$ là nghiệm với dữ kiện $h$. Tích phân của $|v(\cdot, t)|^2$ trên hình cầu bán kính $R$ nhiều nhất là thể tích của nó nhân với $(4\pi|t|)^{-n} \lVert h \rVert_1^2$, và đại lượng này dần đến $0$. Theo phần 3 của @thm:fpde-schrodinger, $\lVert u(t) - v(t) \rVert_2 = \lVert f - h \rVert_2 \le \varepsilon$. Vậy chuẩn của $u(t)$ trong $L^2$ của hình cầu nhiều nhất là $2\varepsilon$ khi $|t|$ lớn.
:::

::: solution exr:fpde-kirchhoff
Đặt $\rho = |\xi|$. Trung bình không thay đổi dưới các phép quay, nên ta có thể lấy $\xi = \rho e_3$. Với một điểm của mặt cầu tạo góc $\theta$ với trục $x_3$, $y \cdot \xi = t\rho \cos\theta$. Trung bình là
$$ \frac12 \int_0^\pi e^{2\pi i t \rho \cos\theta} \sin\theta \, d\theta = \frac12 \int_{-1}^1 e^{2\pi i t \rho s} \, ds = \frac{\sin(2\pi t \rho)}{2\pi t \rho} . $$
Theo phép nghịch đảo $g(x + y) = \int \hat g(\xi) \, e^{2\pi i x \cdot \xi} e^{2\pi i y \cdot \xi} \, d\xi$. Ta lấy trung bình trên $|y| = t$ và dùng định lý Fubini:
$$ t \, M_t g(x) = \int \hat g(\xi) \, \frac{\sin(2\pi t|\xi|)}{2\pi|\xi|} \, e^{2\pi i x \cdot \xi} \, d\xi = \int S_t \, \hat g \, e^{2\pi i x \cdot \xi} \, d\xi . $$
Đây là phần của nghiệm trong @thm:fpde-wave thuộc về $g$. Cùng công thức ấy đúng với $f$. Vì $\partial_t S_t = C_t$, đạo hàm theo $t$ dưới dấu tích phân cho $\partial_t \big( t \, M_t f(x) \big) = \int C_t \hat f \, e^{2\pi i x \cdot \xi} \, d\xi$, phần thuộc về $f$.
:::

::: solution exr:fpde-fourier-line
Phép đổi biến $y = x + 2\sqrt t \, q$ biến tích phân thành $\int K_t(x - y) f(y) \, dy$, trong đó $K_t(x - y) |f(y)| \le \frac{A}{\sqrt{4\pi t}} e^{ay^2 - (x - y)^2/(4t)}$. Với $\tau \le t \le b$ trong đó $0 < \tau < b < \frac{1}{4a}$ và với $|x| \le R$, số mũ nhiều nhất là $-cy^2 + \frac{R}{2\tau} |y|$ với $c = \frac{1}{4b} - a > 0$. Vậy tích phân hội tụ.

Cho $(x, t)$ ở trong một tập con compact của $\mathbb{R} \times (0, \frac{1}{4a})$. Mỗi đạo hàm của $K_t(x - y)$ theo $x$ và $t$ là $K_t(x - y)$ nhân với một đa thức theo $y$ có các hệ số bị chặn. Vậy mọi đạo hàm đều có thể lấy dưới dấu tích phân, và $u_t = u_{xx}$ suy ra từ phương trình cho $K_t$.

Với giới hạn ta dùng dạng thứ nhất. Nếu $|x - x_0| \le 1$ và $t \le \frac{1}{32a}$, thì $(x + 2\sqrt t \, q)^2 \le 2x^2 + 8tq^2$. Vậy hàm dưới dấu tích phân nhiều nhất là $A e^{2ax^2} e^{8atq^2 - q^2} \le C e^{-3q^2/4}$. Nó dần đến $f(x_0) e^{-q^2}$ với mỗi $q$ khi $(x, t) \to (x_0, 0)$. Sự hội tụ bị trội cho $u(x, t) \to f(x_0) \frac{1}{\sqrt\pi} \int e^{-q^2} \, dq = f(x_0)$.

Thời gian ấy là tốt nhất có thể. Với $f(x) = e^{ax^2}$ tích phân tại $x = 0$ là $\frac{1}{\sqrt\pi} \int e^{(4at - 1)q^2} \, dq = (1 - 4at)^{-1/2}$. Nó dần đến $\infty$ khi $t \to \frac{1}{4a}$, và nó phân kỳ với $t \ge \frac{1}{4a}$.
:::

::: solution exr:fpde-tychonoff
Kế hoạch là chặn $g^{(k)}$, chứng tỏ rằng mọi chuỗi đã lấy đạo hàm hội tụ đều trên các tập compact, và so sánh các số hạng.

*Cận.* Hàm $e^{-1/z^2}$ chỉnh hình với $z \ne 0$. Với $|\zeta| \le \theta$ trong đó $\theta \in (0, 1)$ nhỏ và cố định, ta có $\operatorname{Re} (1 + \zeta)^{-2} \ge \frac12$ theo tính liên tục. Vậy với $t > 0$ và $|z - t| \le \theta t$ ta được $|e^{-1/z^2}| \le e^{-1/(2t^2)}$. Ước lượng Cauchy trên đường tròn bán kính $\theta t$ cho $|g^{(k)}(t)| \le \frac{k!}{(\theta t)^k} e^{-1/(2t^2)}$. Nói riêng mỗi $g^{(k)}(t)$ dần đến $0$ khi $t \to 0$ từ bên phải. Vậy $g$ có đạo hàm mọi cấp trên $\mathbb{R}$, và chúng bằng $0$ với $t \le 0$.

*Sự hội tụ.* Vì $k! \, k! \le (2k)!$, với $t > 0$
$$ \sum_{k \ge 0} \frac{|g^{(k)}(t)|}{(2k)!} \, x^{2k} \le e^{-1/(2t^2)} \sum_{k \ge 0} \frac{1}{k!} \Big( \frac{x^2}{\theta t} \Big)^k = \exp\Big( \frac{x^2}{\theta t} - \frac{1}{2t^2} \Big) . $$
Cho $|x| \le R$. Cận ở vế phải dần đến $0$ khi $t \to 0$, nên các số hạng với $t$ nhỏ cộng lại thành một lượng nhỏ. Với $t \ge \tau > 0$ các số hạng nhiều nhất là $\frac{1}{k!} \big( \frac{R^2}{\theta \tau} \big)^k$. Vậy chuỗi hội tụ đều với $|x| \le R$, $t \in \mathbb{R}$. Đạo hàm cấp $j$ theo $t$ và cấp $i$ theo $x$ có các số hạng $\frac{g^{(k + j)}(t)}{(2k - i)!} x^{2k - i}$. Ta có $(k + j)! \le j! \, 2^{k + j} k!$, và $\frac{(2k)!}{(2k - i)!} \le (2k)^i \le C_i 2^k$. Vậy khi thay $x^2$ bởi $R_1^2$, $R_1 = \max(R, 1)$, các số hạng này nhiều nhất là
$$ C \, \frac{1}{(\theta t)^j} \, \frac{1}{k!} \Big( \frac{4 R_1^2}{\theta t} \Big)^k e^{-1/(2t^2)} , $$
và cùng lập luận ấy áp dụng được. Do đó $u$ có đạo hàm mọi cấp trên $\mathbb{R}^2$, và chúng là tổng của các số hạng đã lấy đạo hàm.

*Phương trình.* Ta được
$$ u_{xx} = \sum_{k \ge 1} \frac{g^{(k)}(t)}{(2k - 2)!} \, x^{2k - 2} = \sum_{k \ge 0} \frac{g^{(k + 1)}(t)}{(2k)!} \, x^{2k} = u_t . $$
Với $t \le 0$ mọi số hạng bằng $0$. Với $t > 0$ ta có $u(0, t) = g(t) = e^{-1/t^2} \ne 0$.
:::

::: solution exr:fpde-heat-compute
Nghiệm đúng tại $t = 1$ là $u(x) = w^{-1/2} e^{-\pi x^2/w}$ với $w = 1 + 4\pi$. Các sai số lớn nhất là $6.7 \cdot 10^{-3}$ với $L = 8$, $9.9 \cdot 10^{-8}$ với $L = 16$, và khoảng $10^{-15}$ với $L = 24$, cỡ của các sai số làm tròn.

Chương trình tìm nghiệm có dữ kiện với chu kỳ $L$ và bằng $f$ trên khoảng. Ở đây $f$ nhiều nhất là $e^{-16\pi} < 10^{-21}$ ở ngoài, nên dữ kiện này là $\sum_m f(x + mL)$ sai khác sai số làm tròn, và nghiệm là $\sum_m u(x + mL)$. Vậy sai số tại $x$ là tổng theo $m \ne 0$. Nó lớn nhất tại đầu mút $x = -\frac L2$, nơi bản sao lân cận cộng thêm $u(\frac L2)$. Với $L = 8$ đây là $w^{-1/2} e^{-16\pi/w} = 6.7 \cdot 10^{-3}$, và với $L = 16$ đó là $w^{-1/2} e^{-64\pi/w} = 9.9 \cdot 10^{-8}$. Nhiều mẫu hơn với cùng $L$ không giúp được gì.
:::

::: solution exr:fpde-lean
```lean
import Mathlib.Analysis.Distribution.FourierMultiplier

open SchwartzMap Laplacian Real

example (n : ℕ) (f : 𝓢(EuclideanSpace ℝ (Fin n), ℂ)) :
    Δ f = -(2 * π) ^ 2 • fourierMultiplierCLM ℂ (‖·‖ ^ 2) f :=
  laplacian_eq_fourierMultiplierCLM f
```

Mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
