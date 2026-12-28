---
title: "Đĩa và lớp điện môi"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/08-melh-uses.md
source_hash: "5fad6d7d"
translator: agent
reviewed_by: ""
---

## Tích phân Lipschitz

Các bài toán có đối xứng quanh trục $z$ dẫn đến các tích phân theo $k > 0$ của $e^{-k|z|} J_0(kr)$. Ở đây $r$ là khoảng cách đến trục. Tích phân đơn giản nhất có dạng đóng.

::: proposition prop:melh-lipschitz (Tích phân Lipschitz) {lean="none: Mathlib không có tích phân nào của các hàm Bessel"}
Cho $\operatorname{Re} a > 0$, và cho $b$ thực. Với căn bậc hai chính
$$ \int_0^\infty e^{-ax} J_0(bx) \, dx = \frac{1}{\sqrt{a^2 + b^2}} , $$ {#eq:melh-lipschitz}
và tích phân hội tụ tuyệt đối.
:::

::: proof
Tích phân hội tụ tuyệt đối, vì $|J_0| \le 1$ (@ex:lopc-bessel). Với $b = 0$, cả hai vế là $\frac1a$. Vì $J_0$ là hàm chẵn, ta có thể lấy $b > 0$. Với $t = bx$, tích phân là $\frac1b (\mathcal{L}J_0)(\frac ab)$. Theo @eq:lopc-bessel, số này là $\frac1b \big( \frac{a^2}{b^2} + 1 \big)^{-1/2}$. Thừa số $b$ dương, nên có thể đưa vào dưới dấu căn bậc hai chính.
:::

Với $a = 1$ và $b = 2$, giá trị là $\frac{1}{\sqrt5} = 0.4472135955$. Theo ngôn ngữ của @sec:melh-hankel, hàm $\frac{e^{-ax}}{x}$ có biến đổi Hankel cấp 0 là $\frac{1}{\sqrt{a^2 + y^2}}$.

::: example ex:melh-layers (Một điện tích ở phía trên một lớp điện môi)
Ta dùng hệ đơn vị trong đó một điện tích $q$ trong không gian trống có điện thế $\frac{q}{\text{khoảng cách}}$. Cho một điện tích đơn vị nằm trên trục ở độ cao $h > 0$. Theo @prop:melh-lipschitz, điện thế của điện tích này là
$$ \frac{1}{\sqrt{r^2 + (z - h)^2}} = \int_0^\infty e^{-k|z - h|} J_0(kr) \, dk \qquad (z \ne h) . $$ {#eq:melh-charge}
Vậy điện thế ấy là một tổng của các dạng cơ sở (mode) $e^{\pm kz} J_0(kr)$. Mỗi dạng cơ sở thỏa mãn phương trình Laplace, vì $J_0(kr)$ thỏa mãn $u_{xx} + u_{yy} = -k^2 u$ theo phương trình Bessel.

Cho phần không gian $z > 0$ là trống, cho $-d < z < 0$ là một lớp có hằng số điện môi $\varepsilon \ge 1$, và cho mặt phẳng $z = -d$ là một vật dẫn có điện thế 0. Ta cần một điện thế liên tục, bằng 0 tại $z = -d$, và có một bước nhảy của $V_z$ tại $z = 0$: giới hạn từ phía trên bằng $\varepsilon$ lần giới hạn từ phía dưới. Với một giá trị $k$, ta thử $e^{-k|z-h|} + A \, e^{-k(z+h)}$ ở phía trên và $S \, e^{-kh} \, \frac{\sinh k(z + d)}{\sinh kd}$ trong lớp. Các điều kiện tại $z = 0$ là $1 + A = S$ và $1 - A = \varepsilon S \coth kd$. Vậy
$$ V = \int_0^\infty \Big( e^{-k|z-h|} + A(k) \, e^{-k(z+h)} \Big) J_0(kr) \, dk \quad (z > 0, \; z \ne h) , \qquad A(k) = \frac{1 - \varepsilon \coth kd}{1 + \varepsilon \coth kd} . $$ {#eq:melh-layer}
Vì $-1 < A(k) \le 0$, tích phân hội tụ tuyệt đối với $z > 0$, $z \ne h$. Với $\varepsilon = 1$ ta có $A(k) = -e^{-2kd}$, và theo @eq:melh-charge, phần thứ hai là điện thế của một điện tích $-1$ tại $z = -h - 2d$. Đó là ảnh của điện tích trong vật dẫn. Khi $d \to \infty$ ta được $A = \frac{1 - \varepsilon}{1 + \varepsilon}$, và đây cũng là một ảnh, tại $z = -h$. Với các giá trị khác thì không có dạng đóng, và @eq:melh-layer là một biến đổi Hankel mà ta phải tính bằng số.
:::

## Một bài toán với điều kiện hỗn hợp

::: proposition prop:melh-disc (Tích phân cho một đĩa) {lean="none: Mathlib không có tích phân nào của các hàm Bessel"}
Cho $r \ge 0$. Hiểu theo nghĩa tích phân suy rộng, ta có
$$ \int_0^\infty \frac{\sin x}{x} \, J_0(rx) \, dx = \begin{cases} \dfrac\pi2 , & 0 \le r \le 1 , \\[1ex] \arcsin \dfrac1r , & r > 1 . \end{cases} $$ {#eq:melh-disc}
Với $r > 0$, tích phân hội tụ tuyệt đối.
:::

::: proof
Với $r = 0$, khẳng định là @prop:ftr-dirichlet-integral tại điểm 0, với $x = \pi\xi$. Cho $r > 0$.

*Sự hội tụ.* Đặt $u(x) = \sqrt x \, J_0(x)$ và $q(x) = 1 + \frac{1}{4x^2}$. Theo @eq:frob-bessel-normal, $u'' + q u = 0$. Đặt $E = (u')^2 + q u^2$. Khi đó $E' = 2u'(u'' + qu) + q' u^2 = q' u^2 \le 0$, nên $u(x)^2 \le E(x) \le E(1)$ với $x \ge 1$. Do đó $|J_0(rx)| \le C (rx)^{-1/2}$ với $rx \ge 1$, và ở đó môđun của $\frac{\sin x}{x} J_0(rx)$ không vượt quá $C r^{-1/2} x^{-3/2}$. Ở gần 0, hàm này bị chặn.

*Một thừa số làm tắt dần.* Theo định lý hội tụ bị trội (@thm:mct-dominated), tích phân là giới hạn của $I_a = \int_0^\infty e^{-ax} \, \frac{\sin x}{x} \, J_0(rx) \, dx$ khi $a \to 0+$. Ta thay $\frac{\sin x}{x} = \int_0^1 \cos(tx) \, dt$ vào và đổi thứ tự lấy tích phân, việc này hợp lệ theo @thm:fub-fubini nhờ thừa số $e^{-ax}$. Với $\cos(tx) = \operatorname{Re} e^{itx}$ và @prop:melh-lipschitz,
$$ I_a = \int_0^1 \operatorname{Re} \frac{1}{\sqrt{(a - it)^2 + r^2}} \, dt . $$ {#eq:melh-disc-damped}

*Giới hạn.* Ta có $(a - it)^2 + r^2 = r^2 - t^2 + a^2 - 2iat$. Cho $a \to 0+$. Với $t < r$, căn tiến tới $\sqrt{r^2 - t^2} > 0$. Với $t > r$, căn tiến tới $-i \sqrt{t^2 - r^2}$, và phần thực của nghịch đảo tiến tới 0. Hơn nữa
$$ \big| (a - it)^2 + r^2 \big| = \big| a - i(t - r) \big| \cdot \big| a - i(t + r) \big| \ge r \, |t - r| , $$
nên hàm dưới dấu tích phân không vượt quá $\big( r |t - r| \big)^{-1/2}$ về môđun, và hàm chặn này khả tích trên $(0, 1)$ và không phụ thuộc $a$. Theo định lý hội tụ bị trội, $I_a \to \int_0^{\min(1, r)} \frac{dt}{\sqrt{r^2 - t^2}} = \arcsin \frac{\min(1, r)}{r}$.
:::

@fig:melh-disc cho thấy hàm này của $r$.

::: figure fig:melh-disc {fig=n23-melh-disc width=0.85}
Hàm của @prop:melh-disc với $0 \le r \le 4$. Hàm bằng $\frac\pi2$ cho đến $r = 1$, rồi bằng $\arcsin \frac1r$. Tại $r = 1$ hàm liên tục, và đồ thị ở phía bên phải bắt đầu với một tiếp tuyến thẳng đứng. Đường cong chấm chấm là $\frac1r$.
:::

Hàm này không đổi trên một phần của trục và thay đổi trên phần còn lại, mặc dù hàm dưới dấu tích phân giải tích theo $r$. Đó là điều cần thiết cho một bài toán cho trước điện thế trên đĩa và một điều kiện khác trên phần còn lại của mặt phẳng.

::: example ex:melh-charged-disc (Một đĩa tích điện)
Một đĩa dẫn điện mỏng có bán kính 1 nằm trong mặt phẳng $z = 0$ trong không gian trống, với tâm tại gốc tọa độ. Đĩa có điện thế $V_0$. Ta tìm một hàm $V$ liên tục trong $\mathbb{R}^3$, [[harmonic-function|điều hòa]] ở ngoài đĩa, tiến tới 0 tại vô cực và bằng $V_0$ trên đĩa. Theo nguyên lý cực đại, có nhiều nhất một hàm như vậy. Ta khẳng định rằng hàm đó là
$$ V(r, z) = \frac{2V_0}{\pi} \int_0^\infty \frac{\sin k}{k} \, J_0(kr) \, e^{-k|z|} \, dk = \frac{2V_0}{\pi} \arcsin \frac1p , \qquad p = \frac{\varrho_1 + \varrho_2}{2} , $$ {#eq:melh-disc-potential}
trong đó $\varrho_1 = \sqrt{(r - 1)^2 + z^2}$ và $\varrho_2 = \sqrt{(r + 1)^2 + z^2}$ là các khoảng cách đến điểm gần nhất và đến điểm xa nhất của vành đĩa.

*Dạng đóng.* Với $z = 0$ ta có $p = \max(1, r)$, và đây là @prop:melh-disc. Đặt $a = |z| > 0$, và trước hết cho $r > 0$. Theo @eq:melh-disc-damped, tích phân là $\int_0^1 \operatorname{Re} \big( r^2 + (a - it)^2 \big)^{-1/2} \, dt$. Hàm $i \operatorname{arsinh} \frac{a - it}{r}$ của $t$ có đạo hàm $\big( r^2 + (a - it)^2 \big)^{-1/2}$. Vậy tích phân là $-\operatorname{Im} \operatorname{arsinh} \frac{a - i}{r} = \beta$ với $r \sinh(\alpha + i\beta) = a + i$, $\alpha > 0$ và $0 < \beta < \frac\pi2$. Hai phần của phương trình này là $r \sinh \alpha \cos \beta = a$ và $r \cosh \alpha \sin \beta = 1$. Với $p = \frac{1}{\sin \beta} > 1$, hai phương trình ấy cho $r \cosh \alpha = p$ và $r \sinh \alpha = \frac{ap}{\sqrt{p^2 - 1}}$, và với $\cosh^2 - \sinh^2 = 1$ ta được
$$ \frac{r^2}{p^2} + \frac{z^2}{p^2 - 1} = 1 . $$
Đây là elip có các tiêu điểm $(\pm 1, 0)$ và bán trục lớn $p$ trong mặt phẳng của $r$ và $z$. Vậy $2p = \varrho_1 + \varrho_2$. Trường hợp $r = 0$ có được bằng cách qua giới hạn, vì cả hai vế của @eq:melh-disc-potential liên tục theo $r$.

*Các điều kiện.* Dạng đóng liên tục trong $\mathbb{R}^3$, bằng $V_0$ với $p = 1$, tức là trên đĩa, và tiến tới 0 tại vô cực. Với $z \ne 0$ ta có thể lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative). Theo @eq:bsfn-fourier với $n = 0$ và một phép tịnh tiến của $\theta$, ta có $J_0(k \sqrt{x^2 + y^2}) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{ik(x \sin\theta + y \cos\theta)} \, d\theta$. Vậy các đạo hàm cấp $m$ của hàm này theo $x$ và $y$ có môđun không vượt quá $k^m$, và thừa số $e^{-k|z|}$ cho một hàm chặn khả tích. Mỗi dạng cơ sở là điều hòa, nên $V$ điều hòa với $z \ne 0$. Ở gần một điểm của mặt phẳng có $r > 1$, dạng đóng là một hàm trơn của $x$, $y$ và $z$. Vậy kết quả của toán tử Laplace trên hàm ấy liên tục ở đó, và cũng bằng 0 trên mặt phẳng.

*Ý nghĩa.* Các mặt có điện thế không đổi là các elipxoit $p = \text{hằng số}$. Ở xa, $p$ gần bằng khoảng cách đến gốc tọa độ, nên $V \approx \frac{2V_0}{\pi \cdot \text{khoảng cách}}$, và điện tích của đĩa là $\frac{2V_0}{\pi}$. Ở gần một điểm của đĩa có $r < 1$, phương trình của elip cho $p^2 - 1 \approx \frac{z^2}{1 - r^2}$, do đó $V \approx V_0 \Big( 1 - \frac{2}{\pi} \frac{|z|}{\sqrt{1 - r^2}} \Big)$. Điện trường tại bề mặt là $\frac{2V_0}{\pi \sqrt{1 - r^2}}$ và tăng không bị chặn khi tiến đến vành đĩa.
:::

::: check chk:melh-uses
1. Tính $\int_0^\infty x \, e^{-3x} J_0(4x) \, dx$.
2. Hàm $f(x) = \frac{e^{-ax}}{x}$ với $a > 0$ có biến đổi $\mathcal{H}_0 f(y) = \frac{1}{\sqrt{a^2 + y^2}}$. Công thức @eq:melh-hankel-plancherel có đúng cho hàm $f$ này không?
3. Giá trị của $\int_0^\infty \frac{\sin x}{x} \, J_0(2x) \, dx$ là gì? Với những $b > 0$ nào thì $\int_0^\infty \frac{\sin bx}{x} \, J_0(x) \, dx = \frac\pi2$?
:::
