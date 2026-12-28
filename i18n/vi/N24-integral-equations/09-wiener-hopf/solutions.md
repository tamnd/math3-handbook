---
title: "Lời giải"
source: content/N24-integral-equations/09-wiener-hopf/solutions.md
source_hash: "848e2fd6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:whop-opening
1. Hạt đi tiếp với xác suất $\frac89$, nên $\lambda = \frac49$, $b = \sqrt{1 - \frac89} = \frac13$, $u(0) = 3$ và $u(\infty) = 9$.
2. Điều kiện là $\frac1b = \frac{3}{b^2}$, nên $b = 3$ và $\lambda = \frac{1 - b^2}{2} = -4$.
3. Ta có $\int_0^x e^y (1 + y) \, dy = xe^x$ và $\int_x^\infty e^{-y} (1 + y) \, dy = (2 + x)e^{-x}$. Vậy vế phải là $\frac12 \big( x + (2 + x) \big) = 1 + x$. Phương trình vi phân cho cùng kết quả: với $\lambda = \frac12$ và không có số hạng 1, phương trình đó là $u'' = 0$ với $u'(0) = u(0)$.
:::

::: answer chk:whop-symbol
1. Với $\omega \ne 0$, ta có $\hat k(\omega) = c \, \frac{e^{i\omega} - 1}{i\omega} = c \, e^{i\omega/2} \, \frac{\sin(\omega/2)}{\omega/2}$, và $\hat k(0) = c$. Nếu $\hat k(\omega) = 1$ với $\omega \ne 0$, thì phần ảo $c \, \frac{\sin^2(\omega/2)}{\omega/2}$ bằng 0. Vậy $\sin \frac\omega2 = 0$, và khi đó $\hat k(\omega) = 0 \ne 1$. Không điểm duy nhất mà $\sigma$ có thể có là $\omega = 0$, khi $c = 1$. Phương trình giải được với mọi $g$ khi và chỉ khi $c \ne 1$.
2. Ta có $\sigma = 1 - \frac{3i}{\omega + i}$, nên $k(x) = 3e^{-x}$ với $x > 0$ và $k(x) = 0$ với $x < 0$.
3. Theo bất đẳng thức Young, $u \mapsto k * u$ có chuẩn không vượt quá $\lVert k \rVert_1 < 1$ trên $L^p(\mathbb{R})$. Vậy chuỗi Neumann cho nghịch đảo, và $r = k + k * k + k * k * k + \cdots$. Chuỗi này hội tụ trong $L^1(\mathbb{R})$.
:::

::: answer chk:whop-factorization
1. Nửa mặt phẳng trên có không điểm $3i$ và cực điểm $i$, nên $\kappa = 0$. Các nhân tử là $\sigma_- = \frac{\omega - 3i}{\omega - i}$ và $\sigma_+ = \frac{\omega + 2i}{\omega + i}$.
2. Nửa mặt phẳng trên có cực điểm $i$ và không có không điểm nào, nên $\kappa = -1$. Ta có $\sigma = \frac{\omega + i}{\omega - i} \cdot \frac{\omega + 2i}{\omega + i}$. Vậy $\sigma_- = 1$ và $\sigma_+ = \frac{\omega + 2i}{\omega + i}$.
3. Bây giờ $\sigma \in \mathcal{W}_+$, nên $\sigma_- = \frac{\sigma}{\sigma_+} \in \mathcal{W}_+$. Nhưng ta cũng có $\sigma_- \in \mathcal{W}_-$. Chỉ các hằng số thuộc cả hai, và giới hạn tại $\infty$ là 1.
:::

::: answer chk:whop-krein
1. Không điểm $2i$ nằm trong nửa mặt phẳng trên và cực điểm $-i$ nằm trong nửa mặt phẳng dưới, nên $\kappa = 1$. Từ $\sigma = \frac{\omega - i}{\omega + i} \cdot \frac{\omega - 2i}{\omega - i}$ ta được $\sigma_+ = 1$ và $\sigma_- = \frac{\omega - 2i}{\omega - i}$. Vậy $\tau(\omega) = \frac{1}{\sigma_-(-\omega)} = \frac{\omega + i}{\omega + 2i}$, và $w_0 = W_\tau e^{-x}$ có biến đổi $\tau \cdot \frac{i}{\omega + i} = \frac{i}{\omega + 2i}$. Do đó $w_0 = e^{-2x}$, và điều kiện là $\int_0^\infty g(x) \, e^{-2x} \, dx = 0$.
2. Ở đây $\kappa = -2$ và $\sigma_+ = 1$. Hạt nhân là $N_2$ với cơ sở $e^{-x}$, $xe^{-x}$. Vậy có vô hạn nghiệm, chúng tạo thành một không gian có số chiều 2.
3. Trong cả hai không gian, nghiệm là $W_{1/\sigma_+} W_{1/\sigma_-} g$, và các công thức tích phân này không phụ thuộc vào $p$.
:::

::: answer chk:whop-rational
1. Ta có $b = \sqrt{1 + 8} = 3$. Vậy $r(x, y) = -\frac43 e^{-3|x-y|} - \frac23 e^{-3(x+y)}$, và $u(x) = \frac19 + \frac29 e^{-3x}$ khi $g = 1$.
2. Ở đây $P = \omega + i$ và $Q = \omega - i$. Khi thay $\omega$ bằng $i \frac{d}{dx}$, phương trình trở thành $u' + u = g' - g$. Số cực điểm trong nửa mặt phẳng dưới bằng 0, nên không có điều kiện biên. Hằng số trong $u = \dots + ce^{-x}$ là tự do, như trong @ex:whop-mobius.
3. Viết các hàm mũ dưới dạng $1 - b|x - y| + O(b^2)$ và $1 - b(x + y) + O(b^2)$. Khi đó $r(x, y) = \frac{1}{2b} \big( 2b + b(x + y) - b|x - y| + O(b^2) \big)$. Giới hạn là $1 + \min(x, y)$. Nhân này không bị chặn, nên nó không cho một toán tử bị chặn.
:::

::: answer chk:whop-technique
1. Bài toán là tuyến tính, nên $u$ bằng hai lần nghiệm trong @thm:whop-mixed-problem: $u = 2e^{-x} \operatorname{erfc} \sqrt{r - x}$. Thông lượng toàn phần là $2\sqrt{\frac2\pi} \int_0^\infty x^{-1/2} e^{-x} \, dx = 2\sqrt{\frac2\pi} \cdot \sqrt\pi = 2\sqrt2$.
2. Khi đó vế trái của @eq:whop-technique-split không vượt quá $C(1 + |\omega|)^{1/2}$, nên $E$ vẫn là hằng số. Nhưng ta không biết vế trái có tiến tới 0 hay không. Vậy hằng số này có thể khác 0, và ta được các hàm $u + cv$ trong @pit:whop-energy.
3. Hàm biên $f$ có biến đổi $A = \frac Hm$ với $H$ lấy từ @eq:whop-flux-transform. Theo @eq:whop-energy, năng lượng là $\frac{1}{2\pi} \int m|A|^2 \, d\omega = \frac{1}{2\pi} \int H \bar A \, d\omega$. Ở đây $A$ khả tích, vì $|A| \le C(1 + |\omega|)^{-3/2}$. Ta thay $H(\omega) = \int_0^\infty q(x) e^{i\omega x} \, dx$ vào và đổi thứ tự các tích phân. Kết quả là $\int_0^\infty q(x) \, \overline{f(x)} \, dx = \int_0^\infty q(x) \, e^{-x} \, dx$. Giá trị của tích phân này là $\sqrt{\frac2\pi} \int_0^\infty x^{-1/2} e^{-2x} \, dx = \sqrt{\frac2\pi} \cdot \sqrt{\frac\pi2} = 1$.
:::

::: answer chk:whop-milne
1. Với $J = 1$, vế phải là $\int_{-\infty}^x k(s) \, ds$, nhỏ hơn 1. Phần còn thiếu là ánh sáng rời khỏi ngôi sao qua mép. Tại $x = 0$, vế phải là $\frac12$.
2. *Bước 1.* Hàm $\hat u$ tồn tại khi $\operatorname{Im} \omega > \varepsilon$, và @eq:whop-milne-strip đúng khi $\varepsilon < \operatorname{Im} \omega < \delta$. Cận trên của $h$ trên $(-\infty, 0)$ có tích phân $\int_0^\infty E_1(y) \, e^{\varepsilon y} \, dy$, và tích phân này hữu hạn vì $\varepsilon < 1$. *Bước 3.* Vế trái chỉnh hình khi $\operatorname{Im} \omega > \varepsilon$, và vế phải chỉnh hình khi $\operatorname{Im} \omega < \delta$. Ta dùng cận trên của vế trái khi $\operatorname{Im} \omega \ge \frac{\varepsilon + \delta}{2}$, ở đó $|\hat u| \le \frac{2c}{\delta - \varepsilon}$. Cận trên của vế phải khi $\operatorname{Im} \omega \le \delta$ không đổi. Phần còn lại giữ nguyên, nên $u$ là một bội của $J$.
3. Ký hiệu là $\frac{\omega^2}{\omega^2 + 1}$, nên $\sigma_1 = 1$, $\tau_+ = 1$ và $\gamma = 0$. Các nghiệm là các bội của $1 + x$. Để có $J = x + q + o(1)$, ta lấy $J = 1 + x$, nên $q = 1$.
:::

::: answer chk:whop-finite-section
1. Hiệu là $2 - 4 + \frac{6(1 + e^{-T/2})}{3 + e^{-T/2}} = \frac{4e^{-T/2}}{3 + e^{-T/2}} \approx \frac43 e^{-T/2}$. Tốc độ $\frac12$ là khoảng cách từ các không điểm $\pm\frac i2$ của $\sigma$ đến đường thẳng thực.
2. Phương trình $W_\sigma u = g$ là một phương trình Volterra. Với $x < T$, phương trình này chỉ chứa các giá trị của $u$ trên $(0, T)$, nên $u_T = u$ trên $(0, T)$. Điều này đúng với mỗi $\kappa \ge 0$ nếu có một nghiệm $u$ trong $L^p(0, \infty)$. Với $\kappa > 0$, nghiệm của phương trình Volterra có thể tăng, như trong @ex:whop-mobius. Các hàm $u_T$ vẫn là những phần của nghiệm này, nhưng chúng không bị chặn trong $L^p$.
3. Theo @eq:whop-triangular, $P_T W_{\sigma_+} = P_T W_{\sigma_+} P_T$. Vậy $P_T W_{\sigma_+} W_{\sigma_-} P_T = P_T W_{\sigma_+} P_T \cdot P_T W_{\sigma_-} P_T$, vì $P_T P_T = P_T$. Theo thứ tự kia, hiệu là $P_T W_{\sigma_-} (I - P_T) W_{\sigma_+} P_T$. Với $\lambda = \frac38$, cả hai nhân tử có nhân $-\frac12 e^{-|x - y|}$, mỗi nhân tử ở phía của mình. Vậy hiệu có nhân $\frac14 \int_T^\infty e^{x - z} \, e^{y - z} \, dz = \frac18 e^{x + y - 2T}$ trên $(0, T)$, và nhân này khác 0.
:::

## Bài tập

::: solution exr:whop-one-sided
1. Theo @eq:whop-two-transforms, $\sigma(\omega) = 1 - \frac{i}{\omega + i} = \frac{\omega}{\omega + i}$. Ký hiệu này có không điểm $\omega = 0$.
2. Trong trường hợp tổng quát, $\sigma(\omega) = \frac{\omega - i(c - 1)}{\omega + i}$, với không điểm $i(c - 1)$. Số này có phần ảo $\operatorname{Re} c - 1$. Vậy không có không điểm thực khi và chỉ khi $\operatorname{Re} c \ne 1$. Với $\operatorname{Re} c > 1$, không điểm nằm trong nửa mặt phẳng trên, và $\kappa = 1$. Với $\operatorname{Re} c < 1$, không điểm và cực điểm đều nằm trong nửa mặt phẳng dưới, và $\kappa = 0$.
:::

::: solution exr:whop-check-solution
1. Tích phân thứ nhất là $e^{-x} \int_0^x (4e^y - 2e^{y/2}) \, dy = e^{-x} \big( 4e^x - 4e^{x/2} \big) = 4 - 4e^{-x/2}$. Tại cận dưới, hai số hạng triệt tiêu nhau. Tích phân thứ hai là $e^x \int_x^\infty (4e^{-y} - 2e^{-3y/2}) \, dy = e^x \big( 4e^{-x} - \frac43 e^{-3x/2} \big) = 4 - \frac43 e^{-x/2}$.
2. Tổng là $8 - \frac{16}{3} e^{-x/2}$. Vậy vế phải của @eq:whop-opening là $1 + \frac38 \big( 8 - \frac{16}{3} e^{-x/2} \big) = 4 - 2e^{-x/2}$.
:::

::: solution exr:whop-winding
1. Ta có $t(\omega) = \frac{(\omega - i)^2}{\omega^2 + 1} = \frac{\omega^2 - 1}{\omega^2 + 1} - \frac{2\omega}{\omega^2 + 1} i$. Các giá trị tại $-\infty, -1, 0, 1, \infty$ là $1, i, -1, -i, 1$. Mọi giá trị đều nằm trên đường tròn đơn vị. Phần ảo dương khi $\omega < 0$ và âm khi $\omega > 0$, còn phần thực lúc đầu giảm từ 1 đến $-1$ rồi tăng đến 1. Vậy điểm này đi đúng một vòng trên đường tròn theo chiều dương, và $\kappa = 1$.
2. Ta đếm số không điểm trừ đi số cực điểm trong nửa mặt phẳng trên. Hàm thứ nhất có không điểm $2i$ ở đó và không có cực điểm, nên $\kappa = 1$. Hàm thứ hai có hai không điểm và không có cực điểm, nên $\kappa = 2$. Hàm thứ ba có không điểm $3i$ và các cực điểm $i$ và $2i$, nên $\kappa = 1 - 2 = -1$.
:::

::: solution exr:whop-read-factors
1. Các không điểm là $\pm 2i$ và các cực điểm là $\pm i$. Vậy $\sigma_+ = \frac{\omega + 2i}{\omega + i}$ và $\sigma_- = \frac{\omega - 2i}{\omega - i}$. Từ $\frac{1}{\sigma_+} = 1 - \frac{i}{\omega + 2i}$ ta được $\gamma_+(x) = -e^{-2x}$, và $\gamma_- = \gamma_+$ vì $\sigma$ là hàm chẵn.
2. Ta có $1 - \sigma = -\frac{3}{\omega^2 + 1}$, nên $k(x) = -\frac32 e^{-|x|}$. Đây là trường hợp $\lambda = -\frac32$ và $b = 2$.
3. Theo @prop:whop-exponential, $u(x) = \frac14 + \frac14 e^{-2x}$. Vậy $u(0) = \frac12$ và $u(\infty) = \frac14$. Theo @prop:whop-constant, $u(0) = \frac{1}{\sigma_-(0)} = \frac12$ và $u(\infty) = \frac{1}{\sigma(0)} = \frac14$. Ở đây giá trị tại mép lớn hơn giới hạn, vì $k < 0$.
:::

::: solution exr:whop-exponential-source
1. Ta có $W_{1/\sigma_-} g(x) = e^{-ax} + \int_x^\infty \gamma_-(y - x) \, e^{-ay} \, dy = e^{-ax} \Big( 1 + \int_0^\infty \gamma_-(s) \, e^{-as} \, ds \Big)$. Theo @eq:whop-gamma, biểu thức trong ngoặc là giá trị của $\frac{1}{\sigma_-}$ tại $\omega = -ia$. Theo @thm:whop-krein, $u = W_{1/\sigma_+} W_{1/\sigma_-} g$. Đối với các hàm trên $(0, \infty)$, toán tử $W_{1/\sigma_+}$ nhân biến đổi với $\frac{1}{\sigma_+}$, và $\hat g(\omega) = \frac{i}{\omega + ia}$. Đó là công thức của $\hat u$.
2. Ở đây $\sigma_-(-i) = \frac{-i - i/2}{-2i} = \frac34$ và $\sigma_+ = \frac{\omega + i/2}{\omega + i}$. Vậy $\hat u(\omega) = \frac43 \cdot \frac{i}{\omega + i/2}$ và $u(x) = \frac43 e^{-x/2}$. Kiểm tra: $-u'' + \frac14 u = 0 = g - g''$. Tại mép, $u'(0) - g'(0) = -\frac23 + 1 = \frac13$ và $u(0) - g(0) = \frac43 - 1 = \frac13$.
3. Bây giờ $\sigma_-(-\frac i2) = \frac{-i}{-3i/2} = \frac23$, và
$$ \hat u(\omega) = \frac32 \cdot \frac{i(\omega + i)}{(\omega + i/2)^2} = \frac32 \Big( \frac{i}{\omega + i/2} - \frac{1/2}{(\omega + i/2)^2} \Big) . $$
Hàm $x e^{-ax}$ có biến đổi $-\frac{d}{da} \frac{i}{\omega + ia} = -\frac{1}{(\omega + ia)^2}$. Vậy $u(x) = \big( \frac32 + \frac34 x \big) e^{-x/2}$. Hàm nguồn có cùng số mũ với nghiệm của phương trình vi phân thuần nhất, và điều này tạo ra thừa số $x$.
:::

::: solution exr:whop-product
1. Với $x > 0$
$$ W_\sigma W_\tau u(x) = \alpha\beta \, u(x) + \int_0^\infty \big( \beta f(x - y) + \alpha g(x - y) \big) u(y) \, dy + \int_0^\infty f(x - z) \int_0^\infty g(z - y) \, u(y) \, dy \, dz . $$
Trong số hạng cuối, ta đổi thứ tự (Fubini). Hệ số của $u(y)$ là $\int_0^\infty f(x - z) \, g(z - y) \, dz$. Nếu $f = 0$ trên $(0, \infty)$, thì $f(x - z) = 0$ với $z < x$. Vì $x > 0$, tích phân trên $z > 0$ bằng tích phân trên mọi $z \in \mathbb{R}$, và tích phân này là $(f * g)(x - y)$. Ký hiệu $\sigma\tau$ bằng $\alpha\beta$ cộng với biến đổi của $\beta f + \alpha g + f * g$. Vậy vế phải là $W_{\sigma\tau} u(x)$.
2. Đặt $v = S'u$, nên $v(z) = u(z) - 2\int_z^\infty e^{z - y} u(y) \, dy$. Khi đó
$$ \begin{aligned} S S' u(x) &= u(x) - 2\int_x^\infty e^{x-y} u(y) \, dy - 2\int_0^x e^{-(x-y)} u(y) \, dy \\ & \qquad + 4 \int_0^\infty u(y) \, e^{-x-y} \int_0^{\min(x, y)} e^{2z} \, dz \, dy . \end{aligned} $$
Tích phân bên trong là $\frac12 \big( e^{2\min(x, y)} - 1 \big)$, và $e^{-x - y + 2\min(x, y)} = e^{-|x - y|}$. Vậy các số hạng có $e^{-|x-y|}$ triệt tiêu nhau, và
$$ S S' u(x) = u(x) - 2e^{-x} \int_0^\infty e^{-y} \, u(y) \, dy . $$
Đặt $Pu = 2e^{-x} \int_0^\infty e^{-y} u(y) \, dy$. Khi đó $P e^{-x} = 2e^{-x} \cdot \frac12 = e^{-x}$, nên $P^2 = P$, và ảnh của $P$ là tập các bội của $e^{-x}$. Vậy $S'S = I$, nhưng $SS' = I - P$. Quy tắc tích không đúng cho $W_t W_{1/t}$, vì $t$ không thuộc $\mathcal{W}_-$ và $\frac1t$ không thuộc $\mathcal{W}_+$.
:::

::: solution exr:whop-one-sided-kernel
1. Với $y > x$, ta có $k(x - y) = 0$, nên phương trình là $u(x) - \int_0^x k(x - y) \, u(y) \, dy = g(x)$. Theo @prop:volt-convolution-resolvent, phương trình này có đúng một nghiệm khả tích trên mỗi khoảng bị chặn. Vậy $W_\sigma$ là đơn ánh trên $L^p(0, \infty)$. Với $\kappa < 0$, theo @thm:whop-krein, toán tử này không là đơn ánh. Do đó $\kappa \ge 0$.
2. Ở đây $\sigma \in \mathcal{W}_+$. Nếu $\kappa = 0$, thì $\sigma = \sigma_+$ theo phần 3 của các câu hỏi tự kiểm tra trong @sec:whop-factorization. Vậy $\sigma$ không có không điểm khi $\operatorname{Im} \omega \ge 0$. Ngược lại, giả sử $\sigma$ không có không điểm ở đó. Xét như một hàm của $t$, nó liên tục và không có không điểm trên hình tròn đóng, và $\kappa = 0$ như trong Bước 5 của chứng minh @thm:whop-factorization. Với $z = -i\omega$, đây là điều kiện của @thm:volt-paley-wiener, $1 - \hat a(z) \ne 0$ khi $\operatorname{Re} z \ge 0$ với $a = k$. Định lý đó có một khẳng định mạnh hơn ở một điểm: nó không giả thiết trước rằng $\sigma$ không có không điểm thực.
3. Nghiệm này thuộc $L^p(0, \infty)$ khi và chỉ khi $g$ thỏa mãn $\kappa$ điều kiện @eq:whop-conditions. Nếu các điều kiện này đúng, định lý Krein cho một nghiệm trong $L^p(0, \infty)$, và theo tính duy nhất, đó là nghiệm của phương trình Volterra. Nếu chúng không đúng, thì không có nghiệm nào trong $L^p(0, \infty)$.
:::

::: solution exr:whop-null-functions
1. Ta có $\sigma = 1 + \frac{2i}{\omega - i}$, nên $W_\sigma u(x) = u(x) - 2\int_x^\infty e^{x-y} u(y) \, dy$, và đó là $S'$. Giả sử $W_\sigma u = 0$, tức là $u(x) = 2e^x \int_x^\infty e^{-y} u(y) \, dy$. Vế phải liên tục, nên $u$ liên tục, và khi đó vế phải có đạo hàm. Ta được $u' = u - 2u = -u$, nên $u = ce^{-x}$. Kiểm tra: $2e^x \int_x^\infty e^{-2y} \, dy = e^{-x}$. Hạt nhân có số chiều 1 với mỗi $p$.
2. Theo @lem:whop-shifts, một nghiệm là $S e^{-2x}$:
$$ S e^{-2x} = e^{-2x} - 2e^{-x} \int_0^x e^{-y} \, dy = 3e^{-2x} - 2e^{-x} . $$
Mọi nghiệm là $u = 3e^{-2x} + ce^{-x}$ với một hằng số $c$. Kiểm tra: $S'(3e^{-2x}) = 3e^{-2x} - 6e^x \cdot \frac13 e^{-3x} = e^{-2x}$.
3. Ta có $\kappa = -1$ và $\sigma = t^{-1} \sigma_+$ với $\sigma_+ = \frac{\omega + 2i}{\omega + i}$. Hạt nhân là $W_{1/\sigma_+} N_1$. Hàm $W_{1/\sigma_+} e^{-x}$ có biến đổi $\frac{\omega + i}{\omega + 2i} \cdot \frac{i}{\omega + i} = \frac{i}{\omega + 2i}$. Vậy hạt nhân là tập các bội của $e^{-2x}$. Số mũ này đến từ không điểm $-2i$ của ký hiệu.
:::

::: solution exr:whop-line-zero
1. Nếu $u \in L^2$ và $C_\sigma u = 0$, thì $\sigma \hat u = 0$ hầu khắp nơi. Vì $\sigma \ne 0$ trừ tại một điểm, nên $\hat u = 0$ và $u = 0$. Trong $L^\infty$, hằng số 1 thỏa mãn $1 - \int \frac12 e^{-|x-y|} \, dy = 0$.
2. Bây giờ $\hat g$ liên tục, và $\hat u(\omega) = \frac{\omega^2 + 1}{\omega^2} \hat g(\omega)$ hầu khắp nơi. Nếu $\hat g(0) \ne 0$, thì $|\hat u(\omega)| \ge \frac{c}{\omega^2}$ ở gần 0 với một $c > 0$ nào đó. Hàm này không thuộc $L^2$. Vậy $\int g \, dx = \hat g(0) = 0$.
3. Đặt $w(x) = -\frac12 \int |x - y| \, g(y) \, dy$. Khi đó $w'' = -g$. Giả sử $g = 0$ ở ngoài $[-R, R]$, và đặt $m = \int y \, g(y) \, dy$. Với $x > R$, ta được $w(x) = -\frac12 \int (x - y) \, g(y) \, dy = \frac m2$, và với $x < -R$, ta được $w(x) = -\frac m2$. Vậy $w$ bị chặn, và $u = g + w$ cũng vậy.

   Tiếp theo, ta chỉ ra rằng $k * u = w$. Hàm $v = k * u$ bị chặn và thỏa mãn $v - v'' = u$, vì $k(x) = \frac12 e^{-|x|}$ (như trong @sec:whop-opening). Ta cũng có $w - w'' = w + g = u$. Vậy $z = v - w$ thỏa mãn $z'' = z$. Một nghiệm bị chặn của phương trình này trên $\mathbb{R}$ phải bằng 0. Do đó $u - k * u = g + w - w = g$.

   Nghiệm này thuộc $L^2(\mathbb{R})$ khi và chỉ khi $m = 0$. Với $m = 0$, nó có giá compact. Với $m \ne 0$, nó có các giới hạn $\pm\frac m2$. Khi đó không có nghiệm nào trong $L^2(\mathbb{R})$ cả: $\hat g(\omega) = im\omega + O(\omega^2)$ ở gần 0, nên $\frac{\omega^2 + 1}{\omega^2} \hat g$ không thuộc $L^2$.
:::

::: solution exr:whop-oscillation
1. Với $\lambda = 1$, công thức @eq:whop-opening-wave có $\beta = 1$. Kiểm tra trực tiếp: $\int_0^x e^y (\sin y + \cos y) \, dy = e^x \sin x$ và $\int_x^\infty e^{-y} (\sin y + \cos y) \, dy = e^{-x} \cos x$. Vậy tích phân trên $(0, \infty)$ là $\sin x + \cos x$.
2. Theo @eq:whop-opening-ode, các nghiệm bị chặn là các hàm bị chặn có $u'' = -u - 1$ và $u'(0) = u(0) - 1$. Vậy $u = -1 + A\cos x + B\sin x$ với $B = A - 2$. Đó là các hàm $u(x) = -1 - 2\sin x + A(\sin x + \cos x)$ với hằng số $A$ bất kỳ.
3. Giả sử $u \in L^p(0, \infty)$ với $p < \infty$ là một nghiệm. Nhân $e^{-|x|}$ thuộc $L^{p'}$ với số mũ liên hợp $p'$. Theo bất đẳng thức Hölder, $u = \int_0^\infty e^{-|x-y|} u(y) \, dy$ bị chặn, và hàm này liên tục. Vậy theo @sec:whop-opening, nó là một bội của $\sin x + \cos x$. Hàm này tuần hoàn, nên chỉ bội 0 thuộc $L^p(0, \infty)$.
4. Ta có $c \sin(\beta x + \beta x_0) = c\cos(\beta x_0) \sin \beta x + c\sin(\beta x_0) \cos \beta x$. Vậy $c \cos \beta x_0 = 1$ và $c \sin \beta x_0 = \beta$. Từ đó $x_0 = \frac{\arctan \beta}{\beta}$ và $c = \sqrt{1 + \beta^2}$. Khi $\lambda \to \frac12$, ta có $\beta \to 0$ và $x_0 \to 1$. Điều này phù hợp với nghiệm $1 + x$ khi $\lambda = \frac12$, nghiệm này bằng 0 tại $-1$. Đối với phương trình Milne, số tương ứng là $q$.
:::

::: solution exr:whop-milne-loss
1. Theo định lý Tonelli, $\int E_1(|x|) \, dx = \int_1^\infty \frac2s \, \frac{ds}{s} = 2$, nên $k$ khả tích với $\int k \, dx = c$. Điều này cho phép dùng định lý Fubini: $\hat k(\omega) = \frac c2 \int_1^\infty \frac{2s}{s^2 + \omega^2} \, \frac{ds}{s} = c \int_1^\infty \frac{ds}{s^2 + \omega^2}$. Với $\omega > 0$, giá trị này là $\frac c\omega \big( \frac\pi2 - \arctan \frac1\omega \big) = c \, \frac{\arctan \omega}{\omega}$.
2. Ta có $|\hat k(\omega)| \le c < 1$, nên $\sigma$ dương và $\kappa = 0$. Theo @prop:whop-constant, $u(0) = \frac{1}{\sqrt{1 - c}}$ và $u(\infty) = \frac{1}{1 - c}$. Khi $c = 0.9$, các giá trị này là 3.1623 và 10.
3. Với $|\operatorname{Im} \omega| < 1$, công thức của $\hat k$ ở dạng tích phân vẫn đúng. Tại $\omega = -i\eta$, nó là
$$ \hat k(-i\eta) = c \int_1^\infty \frac{ds}{s^2 - \eta^2} = \frac{c}{2\eta} \log \frac{1 + \eta}{1 - \eta} = c \Big( 1 + \frac{\eta^2}{3} + \frac{\eta^4}{5} + \cdots \Big) . $$
Hàm này tăng từ $c$ đến $\infty$ khi $0 < \eta < 1$, nên nó bằng 1 tại đúng một điểm. Khi $c = 0.9$, phép chia đôi cho $\eta = 0.5254$. Điểm $-i\eta$ là một không điểm của $\sigma_+$. Như trong @sec:whop-rational, ta dự đoán rằng ảnh hưởng của mép kéo dài trên độ dài $\frac1\eta = 1.9032$.
:::

::: solution exr:whop-milne-edge
1. Theo @eq:whop-milne-solution, $J$ là tích phân của một hàm khả tích trên mỗi khoảng bị chặn, với
$$ J'(x) = \frac{1}{\sqrt3} \Big( 1 + \int_0^x \gamma \, dt + \gamma(x) \Big) = 1 + \varepsilon(x) , \qquad \varepsilon(x) = \frac{1}{\sqrt3} \Big( \gamma(x) - \int_x^\infty \gamma \, dt \Big) , $$
vì $1 + \int_0^\infty \gamma \, dt = \sqrt3$. Bây giờ ta viết $J(y) = J(0) + \int_0^y J'(z) \, dz$ trong phương trình Milne. Theo định lý Fubini
$$ J(x) = J(0) \int_{-\infty}^x k(s) \, ds + \int_0^\infty J'(z) \int_{-\infty}^{x - z} k(s) \, ds \, dz . $$
Vế phải là một hằng số cộng với tích phân của $J(0) \, k(s) + \int_0^\infty J'(z) \, k(s - z) \, dz$ theo $s$ từ 0 đến $x$. Vậy hàm này là $J'(x)$ với hầu khắp $x$.
2. Ta nhân với $J(x)$ và lấy tích phân trên $(0, X)$. Vì $k$ là hàm chẵn, số hạng cuối là $\int_0^\infty J'(y) \int_0^X k(y - x) \, J(x) \, dx \, dy$. Với $y < X$, theo phương trình Milne, tích phân bên trong là $J(y) - \int_X^\infty k(x - y) \, J(x) \, dx$. Vậy
$$ \begin{aligned} \int_0^X J' J \, dx &= J(0) \int_0^X k J \, dx + \int_0^X J' J \, dy \\ & \qquad - \int_0^X J'(y) \int_X^\infty k(x - y) J(x) \, dx \, dy + \int_X^\infty J'(y) \int_0^X k(x - y) J(x) \, dx \, dy . \end{aligned} $$
Trong số hạng cuối, ta đổi tên $x$ và $y$ cho nhau. Hai số hạng cuối cộng lại là $-D(X)$, và ta được khẳng định.
3. Với $J = x + q$ và $J' = 1$, biểu thức trong ngoặc của $D(X)$ là $x - y$. Đặt $s = x - y$. Với $s < X$, các điểm $y$ có $y < X < y + s$ lấp đầy một khoảng có độ dài $s$. Vậy $D(X) \to \int_0^\infty s \cdot s \, k(s) \, ds = \frac12 \int_1^\infty \int_0^\infty s^2 e^{-sv} \, ds \, \frac{dv}{v} = \int_1^\infty \frac{dv}{v^4} = \frac13$. Ở vế kia, theo phương trình Milne tại $x = 0$, $J(0) \int_0^X kJ \, dx$ tiến tới $J(0) \int_0^\infty k(y) \, J(y) \, dy = J(0)^2$. Do đó $J(0) = \frac{1}{\sqrt3}$.
4. Viết $J(x) = x + q + \varrho(x)$, trong đó $\varrho$ bị chặn và tiến tới 0 tại $\infty$, và $J' = 1 + \varepsilon$. Biểu thức trong ngoặc của $D(X)$ là
$$ (x - y) + (\varrho(x) - \varrho(y)) + \varepsilon(y) \, J(x) - \varepsilon(x) \, J(y) . $$
Số hạng thứ nhất cho giới hạn $\frac13$. Với số hạng thứ hai, ta chia tại $y = \frac X2$. Khi $y > \frac X2$, số hạng này cho một phần không vượt quá $2 \sup_{x > X/2} |\varrho| \cdot \int_0^\infty s \, k(s) \, ds$. Khi $y < \frac X2$, ta có $s > \frac X2$, và phần này không vượt quá $C \int_{X/2}^\infty s \, k(s) \, ds$. Cả hai đều tiến tới 0.

   Với hai số hạng cuối, ta dùng $|J(x)| \le c(1 + x)$ và $1 + x \le (1 + y)(1 + |x - y|)$. Đặt $e(y) = (1 + y) \, |\varepsilon(y)|$ và $K(s) = \int_s^\infty (1 + v) \, k(v) \, dv$. Khi đó hai số hạng cộng lại không vượt quá $c \int_0^\infty K(|X - y|) \, e(y) \, dy$, và $K$ khả tích trên $(0, \infty)$. Ta có $e \le e_1 + e_2$ với $e_1(y) = (1 + y) \, |\gamma(y)|$ và $e_2(y) = \int_y^\infty (1 + t) \, |\gamma(t)| \, dt$. Theo @lem:whop-milne-symbol, $e_1$ khả tích, còn $e_2$ bị chặn và tiến tới 0. Vậy phần có $e_2$ tiến tới 0. Phần có $e_1$ là tích chập của hai hàm khả tích, nên nó là một hàm khả tích của $X$. Trung bình của nó trên $(Y, Y + 1)$ tiến tới 0 khi $Y \to \infty$.

   Vậy trung bình của $D(X)$ trên $(Y, Y + 1)$ tiến tới $\frac13$. Theo phần 2, $D(X)$ có giới hạn $J(0)^2$, và các trung bình có cùng giới hạn đó.
:::

::: solution exr:whop-small-kernel
1. Ta có $|1 - \sigma(\omega)| = |\hat k(\omega)| \le \lVert k \rVert_1 < 1$. Vậy đường cong nằm trong hình tròn có tâm 1 và bán kính $\lVert k \rVert_1$, và hình tròn này không chứa 0. Lôgarit chính liên tục trên hình tròn này. Vậy $\log \sigma$ liên tục và có cùng giá trị ở hai đầu, và $\kappa = 0$.
2. Ký hiệu không có không điểm, như trong phần 1. Trên $L^2(0, \infty)$, ta có $W_\sigma = I - K$ với $\lVert K \rVert \le \lVert k \rVert_1 < 1$. Chuỗi Neumann cho một nghịch đảo. Vậy hạt nhân là $\{0\}$ và ảnh là toàn bộ không gian. Theo @thm:whop-krein, điều thứ nhất loại trừ $\kappa < 0$ và điều thứ hai loại trừ $\kappa > 0$.
3. Chuỗi $\log \sigma = -\sum_{n \ge 1} \frac1n \hat k^n$ hội tụ trong $\mathcal{W}$. Vậy $\log \sigma$ là biến đổi của $-\sum_{n \ge 1} \frac1n k^{*n}$, trong đó $k^{*n}$ là tích chập của $n$ thừa số $k$. Như trong chứng minh của @thm:whop-factorization
$$ \log \sigma_+(\omega) = -\sum_{n=1}^\infty \frac1n \int_0^\infty k^{*n}(x) \, e^{i\omega x} \, dx . $$
4. Lấy $\sigma(\omega) = \frac{\omega - i\varepsilon}{\omega + i} = 1 - \frac{i(1 + \varepsilon)}{\omega + i}$. Nhân là $(1 + \varepsilon)e^{-x}$ trên $(0, \infty)$ và 0 trên $(-\infty, 0)$, với chuẩn $1 + \varepsilon$. Không điểm $i\varepsilon$ nằm trong nửa mặt phẳng trên còn cực điểm thì không, nên $\kappa = 1$.
5. Ta có $\sigma(0) = 0$. Nếu $\sigma(\omega) = 0$, phần thực cho $\int k(x) \, (1 - \cos \omega x) \, dx = 0$. Hàm dưới dấu tích phân là $\ge 0$, nên nó bằng 0 hầu khắp nơi. Với $\omega \ne 0$, thừa số $1 - \cos \omega x$ chỉ bằng 0 tại các điểm của một dãy. Khi đó $k = 0$ hầu khắp nơi, nhưng $\int k \, dx = 1$.
:::

::: solution exr:whop-even-index
1. Với một nhân thực và chẵn, $\sigma(\omega) = 1 - \int k(x) \cos \omega x \, dx$ là số thực. Hàm này liên tục và có giới hạn 1 tại $\pm\infty$. Nếu nó âm ở một nơi nào đó, nó sẽ có một không điểm. Vậy $\sigma > 0$. Đường cong nằm trên nửa trục thực dương, và $\kappa = 0$.
2. Bây giờ $\sigma(-\omega) = \sigma(\omega)$. Vì $t(-\omega) = \frac{1}{t(\omega)}$, hàm $G(t) = \sigma(\omega)$ thỏa mãn $G(\frac1t) = G(t)$. Khi $t$ đi một vòng trên đường tròn, $\frac1t$ đi một vòng theo chiều ngược lại. Vậy $G(\frac1t)$ có chỉ số $-\kappa$. Do đó $\kappa = -\kappa$ và $\kappa = 0$.
3. Với $k(x) = 2e^{-x}$ trên $(0, \infty)$ và $k = 0$ trên $(-\infty, 0)$, ký hiệu là $\frac{\omega - i}{\omega + i}$, với $\kappa = 1$.
4. Với $k$ thực, ta có $\sigma(-\omega) = \overline{\sigma(\omega)}$, nên đường cong đối xứng. Gọi $\psi(\omega)$ là một acgumen liên tục của $\sigma(\omega)$ trên $[0, \infty]$ với $\psi(\infty) = 0$. Khi đó $-\psi(-\omega)$ là một acgumen liên tục trên $[-\infty, 0]$. Trên $[-\infty, 0]$, acgumen thay đổi từ 0 đến $-\psi(0)$, và trên $[0, \infty]$, nó thay đổi từ $\psi(0)$ đến 0. Độ thay đổi toàn phần là $-2\psi(0) = 2\pi\kappa$, nên $\kappa = -\frac{\psi(0)}{\pi}$. Nếu $\sigma(0) > 0$, thì $\psi(0)$ là một bội chẵn của $\pi$. Nếu $\sigma(0) < 0$, thì đó là một bội lẻ.
:::

::: solution exr:whop-square-root
1. Hàm $\zeta \mapsto \zeta^2$ chỉnh hình và ánh xạ góc phần tư lên nửa mặt phẳng $y > 0$. Vậy $U$ là hàm điều hòa. Nửa đường thẳng $x > 0$, $y = 0$ ứng với $\eta = 0$ và $x = \xi^2$, và ở đó $U = \frac{1}{1 + \xi^2}$. Nửa đường thẳng $x < 0$ ứng với $\xi = 0$ và $x = -\eta^2$. Vì $x = \xi^2 - \eta^2$ và $y = 2\xi\eta$, ta có $\partial_\xi U = 2\eta \, \partial_y u$ khi $\xi = 0$. Vậy $\partial_\xi U = 0$ ở đó.
2. Ta mở rộng $U$ sang $\xi < 0$ thành một hàm chẵn của $\xi$. Khi đó ta tìm một hàm điều hòa khi $\eta > 0$ có giá trị biên $\frac{1}{1 + \xi^2}$. Hàm
$$ U = \operatorname{Re} \frac{i}{\zeta + i} = \frac{\eta + 1}{\xi^2 + (\eta + 1)^2} $$
có các tính chất này, và nó chẵn theo $\xi$, nên $\partial_\xi U = 0$ khi $\xi = 0$. Do đó $u(x, y) = \operatorname{Re} \frac{i}{\sqrt z + i}$ với $z = x + iy$ và nhánh chính của căn.
3. Với $x < 0$, ta đặt $\xi = 0$ và $\eta = \sqrt{|x|}$, nên $u(x, 0) = \frac{1}{1 + \sqrt{|x|}}$. Khi $\eta = 0$, ta có $\partial_\eta U = \frac{\xi^2 - 1}{(\xi^2 + 1)^2}$ và $\partial_\eta U = 2\xi \, \partial_y u$. Vậy thông lượng là
$$ -\partial_y u(x, 0) = \frac{1 - x}{2\sqrt x \, (1 + x)^2} , \qquad x > 0 . $$
Tại điểm 0, thông lượng tiến ra vô cực như $\frac12 x^{-1/2}$. Khi $x > 1$, nó âm. Với $x = \xi^2$, thông lượng toàn phần là $\int_0^\infty \frac{1 - \xi^2}{(1 + \xi^2)^2} \, d\xi = \big[ \frac{\xi}{1 + \xi^2} \big]_0^\infty = 0$. Nhiệt đi vào ở gần 0 lại đi ra ở xa.
4. Gọi $D$ là hiệu của hai nghiệm như vậy, xét như một hàm của $\zeta$ trong góc phần tư. Hàm này bị chặn và điều hòa, liên tục đến tận các cạnh, bằng 0 khi $\eta = 0$, và $\partial_\xi D = 0$ khi $\xi = 0$. Hàm $f = \partial_\xi D - i \, \partial_\eta D$ chỉnh hình, và phần thực của nó bằng 0 khi $\xi = 0$. Theo nguyên lý phản xạ (@thm:harm-schwarz-reflection, sau một phép quay), $f$ thác triển qua cạnh này với $f(-\bar\zeta) = -\overline{f(\zeta)}$. Đó là các đạo hàm của mở rộng chẵn của $D$. Vậy mở rộng chẵn này điều hòa khi $\eta > 0$. Nó liên tục khi $\eta \ge 0$ và bằng 0 khi $\eta = 0$. Theo cùng định lý đó, mở rộng lẻ của nó sang $\eta < 0$ điều hòa trên $\mathbb{C}$. Hàm này bị chặn, nên nó là hằng số (@cor:harm-liouville), và hằng số đó bằng 0.

   Một nghiệm không bị chặn là $u + \operatorname{Im} \sqrt z$. Trong góc phần tư, số hạng thứ hai là $\eta$, nó bằng 0 khi $\eta = 0$ và có $\partial_\xi \eta = 0$.
:::

::: solution exr:whop-milne-source
1. Hàm $u$ bị chặn, vì $\gamma$ khả tích. Hàm 1 trên $(0, \infty)$ có biến đổi $\frac i\omega$ khi $\operatorname{Im} \omega > 0$. Vậy $\hat u(\omega) = \frac{iA}{\omega \, \tau_+(\omega)}$. Mở rộng $u$ bằng 0, và đặt $h = k * u - u$. Theo @eq:whop-milne-strip, đúng với mỗi $u$ có $|u| \le c(1 + x)$, và với $\sigma_1 = \tau_- \tau_+$
$$ \hat h(\omega) = -iA \, \frac{\omega \, \tau_-(\omega)}{\omega^2 + 1} = -\frac A2 \, \tau_-(\omega) \cdot \frac{i}{\omega + i} - \frac{iA}{2} \cdot \frac{\tau_-(\omega)}{\omega - i} , \qquad 0 < \operatorname{Im} \omega < \delta . $$
Trong dải này, $|\hat h| \le \frac{C}{1 + |\omega|}$. Như trong Bước 4 của chứng minh @thm:whop-milne, $h$ là hàm có biến đổi trên $\mathbb{R}$ bằng vế phải. Số hạng cuối là biến đổi của một hàm bằng 0 trên $(0, \infty)$. Số hạng đầu là biến đổi của $-\frac A2$ nhân với hàm $C_{\tau_-} g$, trong đó $g(x) = e^{-x}$ khi $x > 0$ và $g(x) = 0$ khi $x < 0$. Khi $x > 0$, hàm này là $-\frac A2 \, W_{\tau_-} e^{-x}$. Như trong @exr:whop-exponential-source, $W_{\tau_-} e^{-x} = \tau_-(-i) \, e^{-x}$, và $\tau_-(-i) = \tau_+(i) = \frac2A$. Vậy $h(x) = -e^{-x}$ khi $x > 0$, tức là $u = e^{-x} + k * u$ ở đó.
2. Hiệu của hai nghiệm là một nghiệm của phương trình Milne trong cùng lớp, nên theo @thm:whop-milne, nó là một bội của $J$. Mọi nghiệm là $A \big( 1 + \int_0^x \gamma \, dt \big) + cJ(x)$ với một hằng số $c$. Chỉ nghiệm có $c = 0$ bị chặn.
3. Ta có $u(0) = A = \frac{2}{\tau_+(i)} = H(1)$, và $u(\infty) = A \big( 1 + \int_0^\infty \gamma \, dt \big) = \sqrt3 \, H(1)$. Hàm `H` cho $u(0) = 2.9078$ và $u(\infty) = 5.0365$. Một phép kiểm tra bằng hàm `Bounded` với vế phải $e^{-x}$, $L = 20$ và $n = 400$ cho 2.90765 và 5.03593.
:::

::: solution exr:whop-closed-range
1. Đặt $f = C_\sigma u$ và $h = C_{\tilde\sigma} v$, cả hai đều thuộc $L^2(\mathbb{R})$. Vì $W_\sigma u = 0$, ta có $f = 0$ trên $(0, \infty)$, và tương tự, $h = 0$ trên $(0, \infty)$. Các biến đổi thỏa mãn $\hat f = \sigma \hat u$ và $\hat h(\omega) = \sigma(-\omega) \, \hat v(\omega)$. Vậy
$$ F(\omega) = \sigma(\omega) \, \hat u(\omega) \, \hat v(-\omega) = \hat f(\omega) \, \hat v(-\omega) = \hat u(\omega) \, \hat h(-\omega) . $$
Đây là một hàm khả tích. Các hàm $v(-x)$ và $h(-x)$ có các biến đổi $\hat v(-\omega)$ và $\hat h(-\omega)$. Vậy $F$ là biến đổi của hàm liên tục $f * v(-\cdot)$, và cũng là biến đổi của $u * h(-\cdot)$. Hàm thứ nhất bằng 0 trên $(0, \infty)$, vì $f$ và $v(-x)$ bằng 0 ở đó. Hàm thứ hai bằng 0 trên $(-\infty, 0)$. Hai hàm này bằng nhau, nên chúng bằng 0, và $F = 0$ hầu khắp nơi.
2. Vì $\sigma(\omega) \to 1$, có một $R$ sao cho $\sigma(\omega) \ne 0$ khi $|\omega| > R$. Vậy $\hat u(\omega) \, \hat v(-\omega) = 0$ với hầu khắp $|\omega| > R$. Hàm $\bar v$ có biến đổi $\overline{\hat v(-\omega)}$. Vậy $w = u * \bar v$ có biến đổi $\hat u(\omega) \, \overline{\hat v(-\omega)}$, một hàm khả tích bằng 0 khi $|\omega| > R$. Công thức $w(x) = \frac{1}{2\pi} \int_{-R}^R \hat w(\omega) \, e^{-i\omega x} \, d\omega$ xác định một hàm nguyên của $x$. Nhưng $w = 0$ trên $(-\infty, 0)$, vì $u$ và $\bar v$ bằng 0 ở đó. Vậy $w = 0$.

   Khi $\operatorname{Im} \omega > 0$, các biến đổi của $u$ và $\bar v$ chỉnh hình, và tích của chúng là biến đổi của $w$, tức là bằng 0. Theo định lý đồng nhất (@thm:cif-identity), một trong hai biến đổi bằng 0 trên toàn bộ nửa mặt phẳng. Vậy $u = 0$ hoặc $v = 0$ (@cor:ftr-injective, cho $u(x) e^{-\eta x}$ với $\eta > 0$).
3. Giả sử $W_\sigma$ là đơn ánh và có ảnh đóng. Khi đó nó là một song ánh lên một không gian Banach. Theo @thm:omap-open-mapping, có một hằng số $c$ sao cho $\lVert u \rVert_2 \le c \lVert W_\sigma u \rVert_2$ với mọi $u$. Trong @lem:whop-almost-null, ta lấy một $\varphi \ne 0$ có giá trong $[1, 2]$. Khi đó $v_n \in L^2(0, \infty)$ có chuẩn cố định, và $\lVert W_\sigma v_n \rVert_2 \le \lVert C_\sigma v_n \rVert_2 \to 0$. Điều này mâu thuẫn.
4. Giả sử $W_{\tilde\sigma}$ là đơn ánh, và $w \in L^2(0, \infty)$ thỏa mãn $\int (W_\sigma u) \, w \, dx = 0$ với mọi $u$. Theo @eq:whop-transpose, $\int u \, (W_{\tilde\sigma} w) \, dx = 0$ với mọi $u$. Vậy $W_{\tilde\sigma} w = 0$ và $w = 0$. Do đó ảnh trù mật. Giả sử ảnh là toàn bộ không gian. Khi đó có một $c$ sao cho mỗi $g$ có dạng $W_\sigma u$ với $\lVert u \rVert_2 \le c \lVert g \rVert_2$. Như trong chứng minh của @prop:whop-line, từ đó $\lVert v \rVert_2 \le c \lVert W_{\tilde\sigma} v \rVert_2$ với mọi $v \in L^2(0, \infty)$. Nhưng $\tilde\sigma(-\omega_0) = 0$, và các hàm trong @lem:whop-almost-null đối với $\tilde\sigma$ và $-\omega_0$ mâu thuẫn với điều này. Vậy ảnh trù mật và không phải là toàn bộ không gian, nên ảnh không đóng.

Theo phần 2, ít nhất một trong hai toán tử là đơn ánh. Vậy phần 3 hoặc phần 4 áp dụng được.
:::

::: solution exr:whop-gauss
1. Mật độ của phân phối chuẩn có biến đổi $e^{-\omega^2/2}$ (@thm:ftr-gaussian với phép đổi biến trong @rem:whop-transform). Vậy $\sigma(\omega) = 1 - \frac12 e^{-\omega^2/2}$. Giá trị của nó nằm giữa $\frac12$ và 1, nên $\kappa = 0$.
2. Hàm `Factor` cho

   | $n$ | $\sigma_+(0)$ | $\sigma_+(i)$ | $\sigma_+(1)$ |
   | --- | --- | --- | --- |
   | 64 | 0.70710678 | 0.84407623 | $0.81796524 - 0.16633560i$ |
   | 256 | 0.70710678 | 0.84407602 | $0.81796520 - 0.16633582i$ |
   | 1024 | 0.70710678 | 0.84407602 | $0.81796520 - 0.16633582i$ |

   Theo @cor:whop-even, $\sigma_+(0) = \sqrt{\sigma(0)} = \frac{1}{\sqrt2}$. Với $\omega$ thực, ta có $\sigma_-(\omega) = \overline{\sigma_+(\omega)}$, nên $|\sigma_+(1)|^2 = \sigma(1)$ và $|\sigma_+(1)| = \sqrt{1 - \frac12 e^{-1/2}} = 0.83470634$. Kết quả của chương trình khớp với cả hai giá trị ở mọi chữ số.
3. Như trong @sec:whop-opening, $u(x) = 1 + \int_0^\infty k(x - y) \, u(y) \, dy$. Theo @prop:whop-constant, $u(0) = \frac{1}{\sqrt{\sigma(0)}} = \sqrt2$ và $u(\infty) = 2$. Giá trị tại mép không phụ thuộc vào phân phối của các bước, nếu phân phối này đối xứng. Hàm `Cut` trên $(0, 20)$ cho $u(1) = 1.740849$, 1.740787, 1.740771 và 1.740767 với $n = 250$, 500, 1000 và 2000. Vậy $u(1) = 1.7408$.
:::

::: solution exr:whop-lean
Trong phần 1 và phần 2, ta đưa ra các nguyên hàm theo $y$. Đó là $4e^{y - x} - 4e^{y/2 - x}$ và $\frac43 e^{x - 3y/2} - 4e^{x - y}$. Hàm thứ hai tiến tới 0 tại $\infty$, và đạo hàm của nó $\ge 0$, nên Mathlib cho tính khả tích trên $(x, \infty)$ và giá trị của tích phân. Trong phần 3, ta cắt $(0, \infty)$ tại $x$ và bỏ dấu giá trị tuyệt đối trên mỗi phần.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.MeasureTheory.Integral.IntegralEqImproper

open Real MeasureTheory Set Filter Topology

/-- The solution of @sec:whop-opening. -/
noncomputable def u (x : ℝ) : ℝ := 4 - 2 * exp (-x / 2)

/-- Part 1, with an antiderivative. -/
theorem left_part (x : ℝ) :
    ∫ y in (0 : ℝ)..x, exp (-(x - y)) * u y = 4 - 4 * exp (-x / 2) := by
  have h (y : ℝ) : HasDerivAt
      (fun y => 4 * exp (y - x) - 4 * exp (y / 2 - x))
      (exp (-(x - y)) * u y) y := by
    have h1 := (((hasDerivAt_id y).sub_const x).exp).const_mul 4
    have h2 := ((((hasDerivAt_id y).div_const 2).sub_const x).exp).const_mul 4
    refine (h1.sub h2).congr_deriv ?_
    have e : exp (y / 2 - x) = exp (y - x) * exp (-y / 2) := by
      rw [← exp_add]; ring_nf
    simp only [id, u, neg_sub]
    rw [e]; ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun y _ => h y)
    (by unfold u; exact (by fun_prop : Continuous _).intervalIntegrable _ _)]
  have e : x / 2 - x = -x / 2 := by ring
  simp [e]

/-- An antiderivative for part 2. -/
theorem right_deriv (x y : ℝ) : HasDerivAt
    (fun y => 4 / 3 * exp (x - 3 * y / 2) - 4 * exp (x - y))
    (exp (-(y - x)) * u y) y := by
  have h1 := (((((hasDerivAt_id y).const_mul 3).div_const 2).const_sub x).exp).const_mul (4 / 3)
  have h2 := (((hasDerivAt_id y).const_sub x).exp).const_mul 4
  refine (h1.sub h2).congr_deriv ?_
  have e : exp (x - 3 * y / 2) = exp (x - y) * exp (-y / 2) := by
    rw [← exp_add]; ring_nf
  simp only [id, u, neg_sub]
  rw [e]; ring

theorem right_tendsto (x : ℝ) : Tendsto
    (fun y => 4 / 3 * exp (x - 3 * y / 2) - 4 * exp (x - y)) atTop (𝓝 0) := by
  have h1 : Tendsto (fun y : ℝ => x - 3 * y / 2) atTop atBot :=
    tendsto_const_nhds.add_atBot (tendsto_neg_atTop_atBot.comp
      ((tendsto_id.const_mul_atTop (by norm_num : (0 : ℝ) < 3)).atTop_div_const two_pos))
  have h2 : Tendsto (fun y : ℝ => x - y) atTop atBot :=
    tendsto_const_nhds.add_atBot tendsto_neg_atTop_atBot
  simpa using ((tendsto_exp_atBot.comp h1).const_mul (4 / 3)).sub
    ((tendsto_exp_atBot.comp h2).const_mul 4)

theorem u_nonneg {y : ℝ} (hy : 0 ≤ y) : 0 ≤ u y := by
  have : exp (-y / 2) ≤ 1 := exp_le_one_iff.2 (by linarith)
  unfold u; linarith

theorem right_integrable {x : ℝ} (hx : 0 ≤ x) :
    IntegrableOn (fun y => exp (-(y - x)) * u y) (Ioi x) :=
  integrableOn_Ioi_deriv_of_nonneg' (fun y _ => right_deriv x y)
    (fun _ hy => mul_nonneg (exp_pos _).le (u_nonneg (hx.trans (le_of_lt hy))))
    (right_tendsto x)

/-- Part 2. -/
theorem right_part {x : ℝ} (hx : 0 ≤ x) :
    ∫ y in Ioi x, exp (-(y - x)) * u y = 4 - 4 / 3 * exp (-x / 2) := by
  rw [integral_Ioi_of_hasDerivAt_of_tendsto' (fun y _ => right_deriv x y)
    (right_integrable hx) (right_tendsto x)]
  have e : x - 3 * x / 2 = -x / 2 := by ring
  simp [e]

/-- Part 3: the equation. -/
theorem edge_equation {x : ℝ} (hx : 0 ≤ x) :
    1 + 3 / 8 * ∫ y in Ioi (0 : ℝ), exp (-|x - y|) * u y = u x := by
  have hl : ∫ y in Ioc 0 x, exp (-|x - y|) * u y = 4 - 4 * exp (-x / 2) := by
    rw [← left_part, intervalIntegral.integral_of_le hx]
    refine setIntegral_congr_fun measurableSet_Ioc fun y hy => ?_
    simp only [abs_of_nonneg (sub_nonneg.2 hy.2)]
  have hc : EqOn (fun y => exp (-(y - x)) * u y)
      (fun y => exp (-|x - y|) * u y) (Ioi x) := fun y (hy : x < y) => by
    simp only [abs_of_nonpos (sub_nonpos.2 hy.le), neg_sub]
  have hr := right_part hx
  rw [setIntegral_congr_fun measurableSet_Ioi hc] at hr
  have hi : IntegrableOn (fun y => exp (-|x - y|) * u y) (Ioc 0 x) := by
    unfold u
    exact ((by fun_prop : Continuous _).integrableOn_Icc).mono_set Ioc_subset_Icc_self
  rw [← Ioc_union_Ioi_eq_Ioi hx, setIntegral_union (Ioc_disjoint_Ioi le_rfl)
    measurableSet_Ioi hi ((right_integrable hx).congr_fun hc measurableSet_Ioi), hl, hr]
  unfold u; ring
```
:::
