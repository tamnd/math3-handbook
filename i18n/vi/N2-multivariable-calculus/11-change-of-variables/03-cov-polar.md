---
title: Tọa độ cực
source: content/N2-multivariable-calculus/11-change-of-variables/03-cov-polar.md
source_hash: "8933e8c2"
translator: agent
reviewed_by: ""
---

Hình tròn, hình vành khăn, hình quạt và những miền khác có biên tròn là các hình chữ nhật trong tọa độ cực. Định lý đổi biến biến các tích phân trên chúng thành các tích phân lặp theo $r$ và $\theta$, với thừa số thêm vào $r$.

## Tích phân trong tọa độ cực

::: theorem thm:polar-integral (Tích phân trong tọa độ cực) {lean="none: Mathlib có tích phân trong tọa độ cực trên toàn bộ mặt phẳng, nhưng không có tích phân trên một miền giới hạn bởi hai đồ thị trong tọa độ cực"}
Cho $\alpha < \beta \le \alpha + 2\pi$, cho $g, h \colon [\alpha, \beta] \to \mathbb{R}$ liên tục với $0 \le g \le h$, và cho
$$ E = \{ (r\cos\theta, \, r\sin\theta) : \alpha \le \theta \le \beta, \ g(\theta) \le r \le h(\theta) \} . $$
Khi đó với mỗi hàm $f$ liên tục trên $E$,
$$ \iint_E f \, dA = \int_\alpha^\beta \Big( \int_{g(\theta)}^{h(\theta)} f(r\cos\theta, \, r\sin\theta) \, r \, dr \Big) d\theta . $$ {#eq:cov-polar}
:::

::: proof
Cho $D = \{ (r, \theta) : \alpha \le \theta \le \beta, \ g(\theta) \le r \le h(\theta) \}$, một miền loại hai của Chương 10 với $\theta$ đóng vai trò của $y$. Nó compact và đo được Jordan, và ánh xạ tọa độ cực $\mathbf{P}$, được định nghĩa bởi cùng công thức trên toàn bộ $\mathbb{R}^2$, biến nó lên $E$. Một điểm của phần trong của $D$ có $\alpha < \theta < \beta$ và $r > g(\theta) \ge 0$. Tại những điểm như vậy định thức Jacobi $r$ khác 0, và $\mathbf{P}$ là đơn ánh ở đó. Giả sử $\mathbf{P}(r, \theta) = \mathbf{P}(r', \theta')$ với $r, r' > 0$. Khi đó $r = r'$ là khoảng cách tới gốc tọa độ. Ngoài ra $\theta - \theta'$ là một bội của $2\pi$ có giá trị tuyệt đối nhỏ hơn $2\pi$, nên $\theta = \theta'$. Theo @cor:cov-boundary và định lý Fubini trên $D$ (@thm:fubini-region),
$$ \iint_E f \, dA = \iint_D f(r\cos\theta, \, r\sin\theta) \, r \, dr \, d\theta = \int_\alpha^\beta \int_{g(\theta)}^{h(\theta)} f(r\cos\theta, \, r\sin\theta) \, r \, dr \, d\theta . $$
:::

Nói gọn: $dA = r \, dr \, d\theta$. @fig:cov-polar-area-element ở đầu chương này cho thấy thừa số đó đến từ đâu. Các đường $r = \text{const}$ và $\theta = \text{const}$ cắt mặt phẳng thành các hình chữ nhật cực nhỏ. Một hình như vậy có cạnh $\Delta r$ theo hướng bán kính và $r \, \Delta\theta$ dọc theo đường tròn, nên diện tích của nó xấp xỉ $r \, \Delta r \, \Delta\theta$. Diện tích chính xác là $\frac12 \big( (r + \Delta r)^2 - r^2 \big) \Delta\theta = (r + \frac12 \Delta r) \, \Delta r \, \Delta\theta$.

::: example ex:cov-disc (Hình tròn và hình vành khăn)
Với hình tròn $D_R$ bán kính $R$ có tâm tại gốc tọa độ, lấy $g = 0$, $h = R$ và $[\alpha, \beta] = [0, 2\pi]$. Diện tích của nó là
$$ \iint_{D_R} dA = \int_0^{2\pi} \int_0^R r \, dr \, d\theta = 2\pi \cdot \frac{R^2}{2} = \pi R^2 . $$
Hàm $e^{-x^2 - y^2} = e^{-r^2}$ chỉ phụ thuộc vào $r$, và $r e^{-r^2}$ có nguyên hàm $-\frac12 e^{-r^2}$, nên
$$ \iint_{D_R} e^{-x^2 - y^2} \, dA = 2\pi \int_0^R r e^{-r^2} \, dr = \pi \big( 1 - e^{-R^2} \big) . $$ {#eq:cov-gauss-disc}
Trong tọa độ Descartes, tích phân trong $\int e^{-y^2} \, dy$ không có công thức bằng các hàm sơ cấp. Trong tọa độ cực, thừa số $r$ làm cho tích phân trở nên dễ.
:::

::: example ex:cov-cardioid (Một hình tim)
Hình tim $r \le 1 + \cos\theta$, $-\pi \le \theta \le \pi$, có diện tích
$$ \int_{-\pi}^{\pi} \int_0^{1 + \cos\theta} r \, dr \, d\theta = \frac12 \int_{-\pi}^{\pi} (1 + 2\cos\theta + \cos^2\theta) \, d\theta = \frac12 (2\pi + 0 + \pi) = \frac{3\pi}{2} . $$
:::

::: example ex:cov-paraboloid (Bên dưới một paraboloid)
Vật thể nằm giữa mặt phẳng $z = 0$ và paraboloid $z = 4 - x^2 - y^2$ nằm phía trên hình tròn $D_2$. Thể tích của nó là
$$ \iint_{D_2} (4 - x^2 - y^2) \, dA = \int_0^{2\pi} \int_0^2 (4 - r^2) \, r \, dr \, d\theta = 2\pi \Big( 8 - 4 \Big) = 8\pi . $$
:::

::: pitfall pit:cov-forgot-r
Lỗi thường gặp nhất là quên thừa số $r$. Không có nó, “diện tích” của hình tròn $D_R$ sẽ là $\int_0^{2\pi} \int_0^R dr \, d\theta = 2\pi R$, một độ dài. Thứ nguyên cho ta một phép thử nhanh: một diện tích phải tỉ lệ với $R^2$.
:::

## Lại tích phân Gauss

N1 đã chứng minh rằng $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$ bằng cách lấy đạo hàm dưới dấu tích phân (@thm:gaussian-integral), và @ex:mult-gaussian đã chứng tỏ rằng điều này cho $\pi$ đối với tích phân của $e^{-x^2 - y^2}$ trên toàn mặt phẳng. Tọa độ cực chạy lập luận này theo chiều ngược lại, và cho một chứng minh không cần mẹo nào.

::: proposition prop:gaussian-integral-polar (Tích phân Gauss bằng tọa độ cực)
$$ \int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi} . $$
:::

::: proof
Đặt $I(a) = \int_{-a}^a e^{-x^2} \, dx$. Theo @ex:mult-product, tích phân của $e^{-x^2 - y^2} = e^{-x^2} e^{-y^2}$ trên hình vuông $Q_a = [-a, a]^2$ bằng $I(a)^2$. Hình tròn $D_a$ nằm trong $Q_a$, và $Q_a$ nằm trong $D_{a\sqrt2}$. Hàm dưới dấu tích phân dương, nên @eq:cov-gauss-disc cho
$$ \pi \big( 1 - e^{-a^2} \big) \le I(a)^2 \le \pi \big( 1 - e^{-2a^2} \big) . $$
Cả hai cận đều dần tới $\pi$ khi $a \to \infty$. Vậy $I(a)^2 \to \pi$, và vì $I(a) > 0$ nên $I(a) \to \sqrt\pi$. Tích phân của $e^{-x^2}$ trên $[0, \infty)$ tồn tại như một tích phân suy rộng vì hàm dưới dấu tích phân dương và các tích phân trên $[0, a]$ bị chặn bởi $\sqrt\pi / 2$. Vậy tích phân suy rộng là giới hạn của $I(a)$, tức là $\sqrt\pi$.
:::

::: lean prop:gaussian-integral-polar
:::

@fig:cov-gaussian-polar cho thấy mặt hình chuông $z = e^{-x^2 - y^2}$. Nó là một mặt tròn xoay, nên cắt vật thể bên dưới nó thành các vành mỏng quanh trục $z$ là cách tự nhiên. Vành ở bán kính $r$ có diện tích xấp xỉ $2\pi r \, \Delta r$ và chiều cao $e^{-r^2}$, và thừa số $r$ chính là thứ làm cho $r e^{-r^2}$ dễ lấy tích phân.

::: figure fig:cov-gaussian-polar {fig=n2-gaussian-polar width=0.6}
Mặt hình chuông $z = e^{-x^2 - y^2}$ trên hình vuông $[-2, 2]^2$, với các đường tròn $r = 0.5, 1, 1.5$ trên đó. Thể tích bên dưới toàn bộ mặt là $\pi$. Thể tích phía trên hình tròn bán kính $R$ là $\pi(1 - e^{-R^2})$, nên hình tròn bán kính 2 đã chứa 98 phần trăm thể tích đó.
:::

## Các kỳ dị khả tích

Chương 10 đã hứa sẽ xác định khi nào hàm $(x^2 + y^2)^{-p/2} = r^{-p}$ có tích phân hữu hạn gần gốc tọa độ. Hàm này liên tục trên mỗi hình vành khăn $\varepsilon \le r \le 1$, và theo @eq:cov-polar
$$ \iint_{\varepsilon \le r \le 1} \frac{dA}{r^p} = 2\pi \int_\varepsilon^1 r^{1 - p} \, dr = \begin{cases} \dfrac{2\pi}{2 - p} \big( 1 - \varepsilon^{2 - p} \big), & p \ne 2, \\[2mm] 2\pi \ln(1/\varepsilon), & p = 2 . \end{cases} $$
Khi $\varepsilon \to 0$, giới hạn bằng $2\pi/(2 - p)$ khi $p < 2$, và bằng vô cùng khi $p \ge 2$. Vậy $r^{-1}$ khả tích gần gốc tọa độ của mặt phẳng, nhưng $r^{-2}$ thì không. Với một biến, ngưỡng là $p = 1$: thừa số $r$ của phần tử diện tích đẩy ngưỡng lên một đơn vị. Với ba biến, thừa số là $\rho^2$, và @sec:cov-spherical chứng tỏ rằng ngưỡng là $p = 3$.

::: check chk:cov-polar
1. Tính $\iint_{D_2} (x^2 + y^2) \, dA$.
2. Tìm diện tích của một cánh của đường hoa hồng $r = \cos 2\theta$, $-\pi/4 \le \theta \le \pi/4$.
3. Tính $\iint y \, dA$ trên nửa trên của hình tròn đơn vị trong tọa độ cực, và so sánh với @ex:mult-half-disc.
:::
