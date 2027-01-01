---
title: Lời giải
source: content/C24-control-theory/05-lyapunov-control/solutions.md
source_hash: "a7f74623"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lyct-opening
1. Theo quy tắc dây chuyền, $E' = \theta' \theta'' - \theta' \sin \theta$. Thay $\theta'' = \sin \theta - u \cos \theta$ từ @eq:lyct-pendulum. Khi đó $E' = \theta' \sin \theta - u \theta' \cos \theta - \theta' \sin \theta = -u \theta' \cos \theta$.
2. Tại trạng thái đứng yên ở đáy, $E = 0 + \cos \pi - 1 = -2$. Tại trạng thái đứng yên ở đỉnh, $E = 0 + 1 - 1 = 0$. Ở đáy với $\theta' = 2$, $E = 2 - 1 - 1 = 0$. Trạng thái này có năng lượng của trạng thái đứng yên ở đỉnh. Thanh tự do giữ $E = 0$, nên từ trạng thái này nó đu lên và chậm dần, và nó dần tới đỉnh mà không tới được đỉnh.
3. Viết $\theta = \pi + s$. Khi đó $\sin \theta = -\sin s$ và $\cos \theta = -\cos s$, nên điều kiện là $\tan s = 0.2$. Thanh treo phía dưới khớp quay khi $\cos \theta < 0$, nên $s = \arctan 0.2 \approx 0.1974$ và $\theta_* = \pi + \arctan 0.2 \approx 3.3390$.
:::

::: answer chk:lyct-global
1. Không. Trên trục $x_1 = 0$ ta có $V = x_2^2 / (1 + x_2^2) < 1$, dù $|x_2|$ lớn đến đâu. Tập $\Omega_1$ được cho bởi $x_1^2 \le 1 - x_2^2/(1 + x_2^2) = 1/(1 + x_2^2)$, nên $\Omega_1 = \{ |x_1| \le 1 / \sqrt{1 + x_2^2} \}$. Nó chứa toàn bộ trục $x_2$, nên nó không bị chặn.
2. Ở đây $\dot V = x_1 x_2 + x_2 (-x_1 - x_2^3) = -x_2^4 \le 0$, và $V$ không bị chặn theo bán kính. Cho $x$ là một nghiệm trên $\mathbb{R}$ với $\dot V = 0$. Khi đó $x_2 \equiv 0$, nên $0 = x_2' = -x_1$, và $x \equiv 0$. Theo phần 2 của @thm:lyct-global gốc tọa độ ổn định tiệm cận toàn cục.
3. Hàm $\beta$ liên tục trên $[0, \infty)^2$, với $\beta(0, t) = 0$. Đạo hàm của nó theo $r$ là $(1 + 2r^2 t)^{-3/2} > 0$, nên $\beta(\cdot, t)$ tăng ngặt. Với $r > 0$ cố định nó giảm theo $t$ và dần tới $0$. Vậy $\beta$ thuộc lớp $\mathcal{KL}$.
4. Không. Bổ đề cần một giới hạn hữu hạn của $\int_0^t g$, và ở đây tích phân $\ln(1 + t)$ dần tới $\infty$. Bổ đề không nói gì về trường hợp này. Dù sao kết luận $g \to 0$ của nó vẫn đúng.
:::

::: answer chk:lyct-converse
1. Ở đây $\varphi_t(x) = e^{-t} x$, nên $V(x) = x^2 \int_0^T e^{-2t} \, dt = c x^2$ với $c = (1 - e^{-2T})/2$. Do đó $c_1 = c_2 = c$. Ngoài ra $\nabla V \cdot f = 2cx \cdot (-x) = -2c x^2$, nên $c_3 = 2c = 1 - e^{-2T}$, và $|\nabla V| = 2c |x|$, nên $c_4 = 2c$.
2. Ở đây $A^{\mathsf T} P$ có các hàng $(-\frac12, -\frac12)$ và $(\frac12, -\frac12)$, và $PA = (A^{\mathsf T} P)^{\mathsf T}$ có các hàng $(-\frac12, \frac12)$ và $(-\frac12, -\frac12)$. Tổng là $-I$.
3. Theo định lý, phần (3) cho phần (1), tính ổn định mũ. Nhưng gốc tọa độ của $x' = -x^3$ không ổn định mũ: nghiệm $x / \sqrt{1 + 2x^2 t}$ giảm như $1/\sqrt{2t}$, chậm hơn mỗi hàm mũ. Ngoài ra $Df(0) = 0$ không phải là một ma trận Hurwitz, nên phần (2) không đúng.
:::

::: answer chk:lyct-iss
1. Nghiệm là $x(t) = e^{-t} x^0 + \int_0^t e^{-(t - s)} u(s) \, ds$. Vì $|u(s)| \le \lVert u \rVert_t$ với hầu hết mọi $s \le t$, tích phân có giá trị tuyệt đối không quá $(1 - e^{-t}) \lVert u \rVert_t \le \lVert u \rVert_t$. Vậy $|x(t)| \le e^{-t} |x^0| + \lVert u \rVert_t$.
2. Ở đây $\nabla V \cdot f = -x^2 - x^4 + x^2 u \le -x^2 - x^4 + x^2 |u|$. Nếu $|x| \ge \sqrt{2 |u|}$, thì $x^2 |u| \le \frac12 x^4$, và $\nabla V \cdot f \le -x^2 - \frac12 x^4$. Vậy $\chi(s) = \sqrt{2s}$ và $\alpha(r) = r^2 + \frac12 r^4$ thỏa @eq:lyct-iss-lyapunov. Hàm $V$ không bị chặn theo bán kính, nên hệ ổn định từ đầu vào tới trạng thái theo @thm:lyct-iss.
:::

::: answer chk:lyct-clf
1. Ở đây $a = -x^2$ và $b = x$. Với $x \ne 0$, $k(x) = -\big( -x^2 + \sqrt{2} x^2 \big) x / x^2 = -(\sqrt 2 - 1) x \approx -0.4142 \, x$. Vòng kín là $x' = -\sqrt 2 \, x$, và $\dot V = -\sqrt 2 \, x^2 = -\sqrt{a^2 + b^4}$. Luật điều khiển nhỏ hơn luật điều khiển $-(1 + \sqrt 2) x$ của @ex:lyct-sontag-linear, vì trường trôi đã giúp sẵn.
2. Ở đây $a = x_1 x_2$ và $b = x_2$. Tại $x = (1, 0)$ ta có $b = 0$ và $a = 0$, chứ không phải $a < 0$. Vậy $V$ không phải là một hàm Lyapunov điều khiển.
3. Vì $\sqrt{a^2 + \beta^2} > |a| \ge -a$, tử số $a + \sqrt{a^2 + \beta^2}$ dương, và $\phi$ cũng vậy. Với $a < 0$, @eq:lyct-phi-alt cho $\phi(a, \beta) = \beta / (\sqrt{a^2 + \beta^2} - a) \le \beta / (2|a|)$, giá trị này dần tới $0$ khi $a \to -\infty$.
:::

::: answer chk:lyct-backstepping
1. Ở đây $f(x) = x$, $g = 1$, và $\nabla V \cdot (f + g \alpha) = x (x - 2x) = -x^2 < 0$ với $x \ne 0$. Luật điều khiển @eq:lyct-backstep-law là $u = -2(x + \xi) - x - (\xi + 2x) = -5x - 3\xi$. Nó tuyến tính, nên vòng kín là $x' = x + \xi$, $\xi' = -5x - 3\xi$. Ma trận của nó có vết $-2$ và định thức $2$, nên các trị riêng là $-1 \pm i$.
2. Dọc theo vòng kín $\dot V = a - |b|^2$, và cả hai số hạng đều $\le 0$. Vậy $\dot V = 0$ buộc $a = 0$ và $b = 0$, và khi đó $u = -b^{\mathsf T} = 0$.
3. Ở đây $E = \frac12 + \cos(\pi/2) - 1 = -\frac12$. Vì $\cos \theta = 0$, luật điều khiển cho $u = kE \theta' \cos \theta = 0$ với mỗi $k$, kể cả với $k = 0.12$, và $E' = -u \theta' \cos \theta = 0$. Tại trạng thái này năng lượng không lên cũng không xuống. Khi thanh nằm ngang, động cơ không tác động được lên năng lượng.
:::

::: answer chk:lyct-brockett
1. Ánh xạ $x \mapsto -x^3$ liên tục và giảm ngặt, nên nó ánh xạ $(-r, r)$ lên $(-r^3, r^3)$. Đây là hình cầu $B_{r^3}$.
2. Ở đây $g_1 = (1, 0, -x_2)$ và $g_2 = (0, 1, x_1)$, nên $u_1 g_1 + u_2 g_2 = (u_1, u_2, x_1 u_2 - x_2 u_1)$. Các trường này tuyến tính, nên chúng Lipschitz địa phương. Tại $0$ chúng là $(1, 0, 0)$ và $(0, 1, 0)$, hai vectơ độc lập, và $m = 2 < 3$. Vectơ $e$ là $(0, 0, 1)$, sai khác một thừa số.
3. Ánh xạ là một phép quay, với $|F(x)| = |x|$ và ánh xạ ngược $(y_1, y_2) \mapsto (-y_2, y_1)$. Vậy $F(B_r) = B_r$. Các nghiệm chạy trên các đường tròn tâm $0$ và không dần tới $0$. Vậy điều kiện Brockett đúng, nhưng gốc tọa độ không ổn định tiệm cận: mệnh đề đảo của @thm:lyct-brockett sai.
:::

::: answer chk:lyct-safety
1. Biên là $x = \pm 1$, tại đó $\nabla h = -2x \ne 0$. Tại $x = 1$, $\nabla h \cdot F = -2 \cdot 0 = 0$, và tại $x = -1$, $\nabla h \cdot F = 2 \cdot 2 = 4$. Cả hai đều $\ge 0$, nên $[-1, 1]$ bất biến dương theo @thm:lyct-nagumo. Thật vậy, mỗi nghiệm dần tới $1$.
2. Ở đây $h = 50 - 1.8 \cdot 25 = 5$ và $\frac{d}{dt} h = (20 - 25) - 1.8 u = -5 - 1.8 u$. Điều kiện $-5 - 1.8 u \ge -0.5 \cdot 5 = -2.5$ cho $u \le -2.5/1.8 \approx -1.389$. Vậy $K(x) = \{ u \le -1.389 \}$: chiếc xe phải phanh.
3. Ở đây $\nabla h = -2x$, nên $\nabla h \cdot F_\varepsilon = \nabla h \cdot F + \varepsilon |\nabla h|^2 = 2 x_2^2 + 4 \varepsilon |x|^2 = 2 x_2^2 + 4 \varepsilon$ trên đường tròn. Giá trị này dương, nên bước 1 của chứng minh áp dụng được cho $F_\varepsilon$.
:::

## Bài tập

::: solution exr:lyct-cubic-rate
1. Theo Mục 5.3, $\varphi_t(x) = x / \sqrt{1 + 2x^2 t}$. Với $x \ne 0$ và $t > 0$, $\varphi_t(x)^2 = x^2 / (1 + 2x^2 t) < x^2 / (2x^2 t) = 1/(2t)$. Với $x = 0$ nghiệm là $0$. Vậy $|\varphi_t(x)| \le 1/\sqrt{2t}$.
2. Từ $x = 1$ ta cần $1 / \sqrt{1 + 2t} = 0.01$, nên $1 + 2t = 10^4$ và $t = 4999.5$. Với $x' = -x$ ta cần $e^{-t} = 0.01$, nên $t = \ln 100 \approx 4.605$. Sự giảm theo bậc ba mất thời gian lâu hơn khoảng một nghìn lần.
:::

::: solution exr:lyct-which-k
(a) Hàm $r^{1/3}$ liên tục và tăng ngặt, với giá trị $0$ tại $0$, và nó dần tới $\infty$. Nó thuộc lớp $\mathcal{K}_\infty$.

(b) Hàm $1 - e^{-r}$ liên tục, với đạo hàm $e^{-r} > 0$ và giá trị $0$ tại $0$. Nó thuộc lớp $\mathcal{K}$. Nó luôn nhỏ hơn $1$, nên nó không thuộc lớp $\mathcal{K}_\infty$.

(c) Đạo hàm của $r - \sin r$ là $1 - \cos r \ge 0$, và nó bằng $0$ chỉ tại các điểm $2\pi j$. Với $r < s$ hiệu của các giá trị là $\int_r^s (1 - \cos \sigma) \, d\sigma > 0$, vì hàm dưới dấu tích phân liên tục, $\ge 0$ và không bằng $0$ trên toàn bộ $[r, s]$. Vậy hàm này tăng ngặt, và nó $\ge r - 1$. Nó thuộc lớp $\mathcal{K}_\infty$.

(d) Hàm $r (1 + \cos r)$ bằng $0$ tại $r = \pi$ và dương tại $r = \pi/2$. Vậy nó không tăng, và nó không thuộc lớp $\mathcal{K}$.
:::

::: solution exr:lyct-clf-square
Ở đây $a = x \cdot x^2 = x^3$ và $b = x$. Hàm $V$ thuộc lớp $C^2$, không bị chặn theo bán kính và dương ngoài $0$. Với $x \ne 0$ ta có $b \ne 0$, nên điều kiện của @def:lyct-clf đúng, và $V$ là một hàm Lyapunov điều khiển. Vì $\sqrt{x^6 + x^4} = x^2 \sqrt{1 + x^2}$, luật điều khiển Sontag là
$$ k(x) = -\frac{x^3 + x^2 \sqrt{1 + x^2}}{x^2} \, x = -x^2 - x \sqrt{1 + x^2} \qquad (x \ne 0) . $$
Vòng kín là $x' = x^2 + k(x) = -x \sqrt{1 + x^2}$, và $\dot V = -x^2 \sqrt{1 + x^2} = -\sqrt{a^2 + b^4}$. Luật điều khiển dần tới $0$ khi $x \to 0$, nên nó liên tục tại $0$, và $V$ có tính chất điều khiển nhỏ theo phần 2 của @thm:lyct-sontag. Trực tiếp: với $0 < |x| < \delta$ giá trị $u = -x^2 - 2x$ có $|u| < \delta^2 + 2\delta$ và $a + bu = -2x^2 < 0$.
:::

::: solution exr:lyct-disk-three
Trong mỗi trường hợp trường là một đa thức, nên nó Lipschitz địa phương, và $\nabla h = -2x \ne 0$ trên đường tròn $|x| = 1$. Theo @thm:lyct-nagumo hình tròn bất biến dương khi và chỉ khi $\nabla h \cdot F = -2 x \cdot F \ge 0$ trên đường tròn.

1. Ở đây $x \cdot F = -x_1 x_2 + x_2 x_1 = 0$. Điều kiện đúng, và hình tròn bất biến dương. Các nghiệm chạy trên các đường tròn.
2. Ở đây $x \cdot F = -x_1^2 + x_1 x_2^2 - x_2^2 = -1 + x_1 (1 - x_1^2)$ trên đường tròn. Trên $[-1, 1]$ hàm $s - s^3$ có giá trị lớn nhất $2/(3\sqrt 3) \approx 0.385$ tại $s = 1/\sqrt 3$. Vậy $\nabla h \cdot F \ge 2(1 - 0.385) > 0$, và hình tròn bất biến dương.
3. Ở đây $x \cdot F = x_1 x_2 - x_1 x_2 + x_2^2 = x_2^2$, nên $\nabla h \cdot F = -2 < 0$ tại $(0, 1)$. Điều kiện không đúng, và hình tròn không bất biến dương. Nghiệm xuất phát từ $(0, 1)$ có $(|x|^2)' = 2 x_2^2 = 2 > 0$ tại $t = 0$, nên nó rời khỏi hình tròn ngay lập tức.
:::

::: solution exr:lyct-spikes
1. Với mỗi số nguyên $k \ge 2$ đặt $T_k(t) = k \max \{ 0, 1 - k^3 |t - k| \}$, một tam giác có chiều cao $k$ trên khoảng $[k - k^{-3}, k + k^{-3}]$. Các khoảng này rời nhau, vì $k^{-3} \le \frac18$. Đặt $g = \sum_{k \ge 2} T_k$. Gần mỗi điểm có nhiều nhất một số hạng khác $0$, nên $g$ liên tục, và $g \ge 0$, $g(k) = k$. Diện tích của $T_k$ là $\frac12 \cdot 2k^{-3} \cdot k = k^{-2}$. Vậy $\int_0^t g$ không giảm và bị chặn bởi $\sum_{k \ge 2} k^{-2} = \pi^2/6 - 1 \approx 0.645$. Do đó nó có một giới hạn hữu hạn. Nhưng $g(k) = k \to \infty$. Hàm này không liên tục đều: $g(k) - g(k + k^{-3}) = k$.
2. Nếu $|g'| \le L$, thì $|g(s) - g(t)| \le L |s - t|$ theo định lý giá trị trung bình, nên $g$ liên tục đều. Theo @lem:lyct-barbalat, $g(t) \to 0$. Không cần đến dấu của $g$.
:::

::: solution exr:lyct-iss-product
Trường $f(x, u) = -x^3 + xu$ liên tục, có đạo hàm liên tục theo $x$, và $f(0, 0) = 0$. Với $V = \frac12 x^2$,
$$ \nabla V \cdot f = -x^4 + x^2 u \le -x^4 + x^2 |u| . $$
Nếu $|x| \ge \sqrt{2|u|}$, thì $x^2 |u| \le \frac12 x^4$ và $\nabla V \cdot f \le -\frac12 x^4$. Vậy @eq:lyct-iss-lyapunov đúng với $\chi(s) = \sqrt{2s}$ và $\alpha(r) = \frac12 r^4$, và hệ ổn định từ đầu vào tới trạng thái theo @thm:lyct-iss.

Chứng minh cho $\gamma(s) = \alpha_1^{-1}(2 \alpha_2(\chi(s)))$. Ở đây $\alpha_2(\chi(s)) = \frac12 \cdot 2s = s$ và $\alpha_1^{-1}(y) = \sqrt{2y}$, nên $\gamma(s) = \sqrt{4s} = 2 \sqrt s$. Với đầu vào hằng $u = s > 0$ phương trình $-x^3 + sx = 0$ có các nghiệm $0$ và $\pm \sqrt s$. Nghiệm xuất phát tại $\sqrt s$ ở lại đó, và cận @eq:lyct-iss cho $\sqrt s \le \beta(\sqrt s, t) + \gamma(s)$ với mọi $t$. Cho $t \to \infty$, mỗi $\gamma$ hợp lệ có $\gamma(s) \ge \sqrt s$. Chứng minh chỉ mất thừa số $2$.
:::

::: solution exr:lyct-small-input
1. Phương trình tuyến tính theo $x$: $x' = (-1 + u(t)) x$. Hàm $x(t) = x(0) \exp \int_0^t (-1 + u(s)) \, ds$ liên tục tuyệt đối trên mỗi khoảng compact và thỏa mãn phương trình hầu khắp nơi, nên nó là nghiệm. Nếu $|u| \le \frac12$ hầu khắp nơi, tích phân không quá $-t/2$, và $|x(t)| \le e^{-t/2} |x(0)|$.
2. Đầu vào $u = 1$ cho $x' = 0$, nên $x(t) = x(0)$ với mọi $t$. Vậy với $x(0) \ne 0$ không có cận $C e^{-\mu t} |x(0)|$ nào với $\mu > 0$ đúng, và cũng không có cận nào khác dần tới $0$ đúng.
3. Ở đây $f(0, u) = 0$ với mọi $u$, nên đầu vào không bao giờ đẩy trạng thái ra xa $0$. Nó chỉ thay đổi tốc độ giảm. Số hạng $\gamma(\lVert u \rVert_t)$ của @eq:lyct-iss cần cho các đầu vào đẩy trạng thái ra khỏi $0$, như trong $x' = -x + u$.
:::

::: solution exr:lyct-swing-sharp
Lấy $\theta = \pi$ và $\theta' = 2/\sqrt 3$, nên $\theta'^2 = \frac43$. Khi đó $E = \frac23 - 1 - 1 = -\frac43$, giá trị này nằm trong $[-2, 0]$, và $|\cos \theta| = 1$. Vậy
$$ |k E \theta' \cos \theta| = k \cdot \frac43 \cdot \frac{2}{\sqrt 3} = \frac{8}{3 \sqrt 3} \, k = \Big( \frac43 \Big)^{3/2} k \approx 1.5396 \, k . $$
Chứng minh của phần 4 dùng $|\cos \theta| \le 1$ và $\frac12 \theta'^2 \le 2 - r$ với $r = -E$. Cả hai đều là đẳng thức ở đáy, $\theta = \pi$, và giá trị $r = \frac43$ là điểm tại đó $2r^2 (2 - r)$ lớn nhất. Vậy cận của phần 4 là giá trị lớn nhất của $|u|$ trên tập $-2 \le E \le 0$.
:::

::: solution exr:lyct-square-brockett
1. Cho $N$ là một lân cận của $(0, 0)$. Mỗi giá trị $(x_2^2, u)$ có thành phần thứ nhất $\ge 0$, nên không có điểm $(-\varepsilon, 0)$ nào với $\varepsilon > 0$ nằm trong ảnh của $N$. Cho $k$ Lipschitz địa phương với $k(0) = 0$. Trường vòng kín $F(x) = (x_2^2, k(x))$ Lipschitz địa phương với $F(0) = 0$, và $F(B_r)$ nằm trong nửa mặt phẳng $y_1 \ge 0$, nên nó không chứa hình cầu nào tâm $0$. Theo @thm:lyct-brockett gốc tọa độ không ổn định tiệm cận đối với $x' = F(x)$.
2. Với mỗi điều khiển chấp nhận được, nghiệm có $x_1(t) = x_1(0) + \int_0^t x_2(s)^2 \, ds \ge x_1(0) > 0$. Vậy $x(t)$ không dần tới $0$. Không có điều khiển nào lái trạng thái về $0$, dù nó đến từ một luật điều khiển hay không, và dù luật điều khiển đó liên tục hay không.
3. Đạo hàm của $(x_2^2, u)$ tại $(0, 0)$ cho $A = 0$ và $b = e_2$. Khi đó $[b, Ab]$ có các cột $e_2$ và $0$, với hạng $1 < 2$. Phần tuyến tính không điều khiển được.
:::

::: solution exr:lyct-swing-compute
Điểm xuất phát có $E(0) = \frac12 \cdot 0.01 - 2 = -1.995$. Các bước Runge-Kutta với độ dài bước $0.001$ cho các số sau. Chương trình kiểm tra ở mỗi bước xem trạng thái, với góc trong $(-\pi, \pi]$, có nằm trong $Q$ hay không.

- Với $k = 0.12$ năng lượng tăng ở mỗi bước. Nó vượt qua $-1$ tại $t \approx 29.5$ và $-0.1$ tại $t \approx 62.5$. Trạng thái đi vào $Q$ tại $t \approx 137.4$, tại $(\theta, \theta') \approx (0.068, -0.042)$. Giá trị lớn nhất của $|u|$ trước khi chuyển là $0.1824$, dưới cận $(4/3)^{3/2} \cdot 0.12 \approx 0.1848$. Sau khi chuyển, giá trị lớn nhất của $|u|$ là $0.053$, và trạng thái dần tới $0$.
- Với $k = 0.06$ năng lượng cũng tăng ở mỗi bước. Trạng thái đi vào $Q$ tại $t \approx 269.8$, tại $(\theta, \theta') \approx (-0.067, 0.034)$. Giá trị lớn nhất của $|u|$ trước khi chuyển là $0.09237$, thấp hơn một chút so với cận $0.09238$. Nghiệm này đi qua gần trạng thái của @exr:lyct-swing-sharp.

Giảm $k$ đi một nửa làm thời gian tăng gần gấp đôi, vì $E' = -k E (\theta' \cos \theta)^2$ có thừa số $k$. Hàm `SwingUp` của gói Go `examples/C24/lyapunov` tính cùng các số này.
:::

::: solution exr:lyct-backstep-double
1. Ở đây $n = 1$, $f = 0$, $g = 1$ và $\xi = x_2$. Điều kiện @eq:lyct-virtual đúng: $x_1 (-a x_1) = -a x_1^2 < 0$ với $x_1 \ne 0$. Luật điều khiển @eq:lyct-backstep-law là
$$ u = -a x_2 - x_1 - c (x_2 + a x_1) = -(1 + ac) x_1 - (a + c) x_2 . $$
Vòng kín $x_1' = x_2$, $x_2' = u$ có đa thức đặc trưng $s^2 + (a + c) s + (1 + ac)$. Vậy $p = a + c$ và $q = 1 + ac$.
2. Nghiệm kép $-2$ cần $p = 4$ và $q = 4$, nên $a + c = 4$ và $ac = 3$. Do đó $a = 1$, $c = 3$ hoặc $a = 3$, $c = 1$.
3. Với $a, c > 0$ ta có $p > 0$ và $q - 1 = ac > 0$. Ngoài ra $ac \le ((a + c)/2)^2 = p^2/4$. Ngược lại, cho $p > 0$ và $1 < q \le 1 + p^2/4$. Phương trình $\lambda^2 - p \lambda + (q - 1) = 0$ có biệt thức $p^2 - 4(q - 1) \ge 0$, nên các nghiệm của nó là thực. Tổng $p$ và tích $q - 1$ của chúng dương, nên cả hai nghiệm đều dương, và chúng dùng được làm $a$ và $c$. Nghiệm kép $-\frac12$ cần $q = \frac14 < 1$, nên phương pháp cuốn chiếu với các $V$ và $\alpha$ này không thể cho nó.
:::

::: solution exr:lyct-cascade-slow
1. Trường là một đa thức, nên các nghiệm duy nhất. Theo Mục 5.3, $z(t) = z_0 / \sqrt{1 + 2 z_0^2 t}$, nghiệm này tồn tại với mọi $t \ge 0$. Khi đó $x$ là nghiệm của phương trình tuyến tính $x' = (-1 + z(t)) x$, nên $x(t) = x(0) \exp(-t + I(t))$ với $I(t) = \int_0^t z$. Với $z_0 \ne 0$,
$$ I(t) = \int_0^t \frac{z_0 \, ds}{\sqrt{1 + 2 z_0^2 s}} = \frac{\sqrt{1 + 2 z_0^2 t} - 1}{z_0} , $$
và $I = 0$ với $z_0 = 0$. Nghiệm tồn tại với mọi $t \ge 0$.
2. Với $p \ge 0$ ta có $(1 + \sqrt p)^2 \ge 1 + p$, nên $\sqrt{1 + p} - 1 \le \sqrt p$. Với $p = 2 z_0^2 t$ điều này cho $|I(t)| \le \sqrt{2t}$. Khi đó
$$ -t + I(t) \le -t + \sqrt{2t} = \tfrac12 - \big( \sqrt t - \tfrac{1}{\sqrt 2} \big)^2 \le \tfrac12 , $$
nên $|x(t)| \le \sqrt e \, |x(0)|$.
3. *Tính ổn định.* Theo phần 2 và $|z(t)| \le |z_0|$, nghiệm có $|(x(t), z(t))| \le |x(t)| + |z(t)| \le (1 + \sqrt e) \, |(x(0), z_0)|$. Với $\varepsilon > 0$ lấy $\delta = \varepsilon / (1 + \sqrt e)$. *Tính hút.* Cận của phần 2 cho $-t + I(t) \le -t + \sqrt{2t} \to -\infty$, nên $x(t) \to 0$, và $z(t) \to 0$. Vậy gốc tọa độ ổn định tiệm cận toàn cục. Hệ thứ nhất $x' = -x + xu$ không ổn định từ đầu vào tới trạng thái, vì $u = 2$ cho $x(t) = x(0) e^t$. Vậy @thm:lyct-cascade không áp dụng được, nhưng kết luận của nó vẫn đúng. Tích phân của $z$ chỉ tăng như $\sqrt t$, chậm hơn sự giảm $-t$.
:::

::: solution exr:lyct-bounded-damping
1. Với một vectơ hàng $b$, $|b| / \sqrt{1 + |b|^2} < 1$, nên $|u| < 1$. Ánh xạ $y \mapsto y / \sqrt{1 + |y|^2}$ của $\mathbb{R}^m$ thuộc lớp $C^\infty$, vì $1 + |y|^2 > 0$. Hàm $b = \nabla V^{\mathsf T} G$ thuộc lớp $C^1$, vì $V$ thuộc lớp $C^2$ và $G$ thuộc lớp $C^1$. Vậy luật điều khiển thuộc lớp $C^1$, và trường vòng kín $F = f + G u$ cũng vậy. Vì $V$ đạt giá trị nhỏ nhất tại $0$, $\nabla V(0) = 0$, nên $b(0) = 0$, $u(0) = 0$ và $F(0) = 0$.
2. Dọc theo vòng kín
$$ \dot V = a + b u = a - \frac{|b|^2}{\sqrt{1 + |b|^2}} \le 0 , $$
vì $a \le 0$. Ta dùng phần 2 của @thm:lyct-global với trường $F$ thuộc lớp $C^1$. Cho $x \colon \mathbb{R} \to \mathbb{R}^n$ là nghiệm của $x' = F(x)$ với $\dot V(x(t)) = 0$ với mọi $t$. Cả hai số hạng ở trên đều $\le 0$, nên $a(x(t)) = 0$ và $b(x(t)) = 0$ với mọi $t$. Khi đó $u = 0$ dọc theo $x$, nên $x$ là nghiệm của $x' = f(x)$ trên $\mathbb{R}$, với $a = 0$ và $b = 0$ dọc theo nó. Theo giả thiết của @prop:lyct-damping, $x \equiv 0$. Vậy gốc tọa độ ổn định tiệm cận toàn cục.
3. Ở đây $a = x_1 x_2 - x_2 x_1 = 0$ và $b = x_2$. Một nghiệm tự do với $x_2 \equiv 0$ có $x_1 = -x_2' = 0$, nên các giả thiết đúng, và $u = -x_2 / \sqrt{1 + x_2^2}$. Cho $x(0) \ne 0$. Theo tính duy nhất $x(t) \ne 0$ với mọi $t$, vì $0$ là một điểm cân bằng, nên $r = |x|$ thuộc lớp $C^1$. Khi đó $(r^2)' = 2 x_1 x_2 + 2 x_2 (-x_1 + u) = 2 x_2 u$, nên $r' = x_2 u / r \ge -|u| \ge -1$, và $r(t) \ge r(0) - t$. Giả sử $|x(t)| \le C e^{-\mu t} |x(0)|$ với mọi điểm xuất phát và mọi $t \ge 0$. Lấy $|x(0)| = R$ và $t = R/2$. Khi đó $R/2 \le |x(R/2)| \le C e^{-\mu R/2} R$, nên $C e^{-\mu R/2} \ge \frac12$ với mọi $R > 0$. Điều này sai với $R$ lớn. Vậy vòng kín không ổn định mũ toàn cục.
:::

::: solution exr:lyct-cubic-error
1. Gốc tọa độ là một điểm cân bằng, nên theo tính duy nhất một nghiệm với $x(0) \ne 0$ không bao giờ tới $0$. Khi đó $y = 1/x^2$ thuộc lớp $C^1$, và
$$ y' = -\frac{2x'}{x^3} = -\frac{2(-x^3 + \gamma x)}{x^3} = 2 - 2 \gamma y . $$
Vậy $y(t) = e^{-2\gamma t} y(0) + (1 - e^{-2\gamma t}) / \gamma$, giá trị này nằm giữa $y(0)$ và $1/\gamma$ và dương. Do đó $x(t) = \operatorname{sgn}(x(0)) / \sqrt{y(t)}$ trên toàn bộ $[0, \infty)$, và $x(t) \to \operatorname{sgn}(x(0)) \sqrt \gamma$.
2. Đặt $p(x) = -x^3 + \delta$. Hàm này giảm ngặt, với không điểm duy nhất $x_* = \delta^{1/3}$. Theo tính duy nhất, một nghiệm không bao giờ vượt qua điểm cân bằng $x_*$. Cho $x(0) < x_*$. Khi đó $x' = p(x) > 0$, nên $x$ tăng và luôn nhỏ hơn $x_*$. Nó tồn tại với mọi $t \ge 0$ và có một giới hạn $L \le x_*$. Nếu $L < x_*$, thì $x' \ge p(L) > 0$ với mọi $t$, và $x \to \infty$, điều này sai. Vậy $L = x_*$. Trường hợp $x(0) > x_*$ cũng vậy với các dấu đảo ngược.
3. Giả sử có một hàm $V$ với các hằng số $c_1, \dots, c_4$ của phần (3) của @thm:lyct-converse trên một hình cầu $B_r$ cho $f(x) = -x^3$. Đặt $M = (c_4/c_3) \sqrt{c_2/c_1}$, và lấy $g = \delta$ với $\delta < (c_3/c_4) \, r \sqrt{c_1/c_2}$. Phần 2 của @prop:lyct-robust, với điểm xuất phát $x(0) = 0$, cho $\limsup |x(t)| \le M \delta$. Theo phần 2 của bài tập này giới hạn là $\delta^{1/3}$, và $\delta^{1/3} > M \delta$ khi $\delta < M^{-3/2}$. Đây là một mâu thuẫn, nên không có hàm $V$ như vậy. Điều này phù hợp với @thm:lyct-converse, vì $Df(0) = 0$ không phải là một ma trận Hurwitz. Khi không có tính ổn định mũ, một sai số nhỏ có thể đẩy trạng thái đi xa hơn nhiều so với chính độ lớn của nó.
:::

::: solution exr:lyct-wall
Với một điều khiển chấp nhận được $u$ có $|u| \le 1$, nghiệm là $v(t) = v_0 + \int_0^t u$ và $x(t) = x_0 + \int_0^t v$.

1. Một điểm xuất phát ngoài $S$ có $x_0 < 0$, hoặc có $v_0 < 0$ và $0 \le x_0 < \frac12 v_0^2$. Trong trường hợp thứ nhất $x(0) < 0$. Trong trường hợp thứ hai $v(t) \le v_0 + t$ với mọi $t$. Tại $T = -v_0 > 0$,
$$ x(T) \le x_0 + v_0 T + \tfrac12 T^2 = x_0 - \tfrac12 v_0^2 < 0 . $$
2. Dùng $u = 1$ chừng nào $v < 0$ và $u = 0$ sau đó. *Trường hợp $v_0 \ge 0$.* Khi đó $x_0 \ge 0$, điều khiển là $u = 0$, $v \equiv v_0 \ge 0$, và $x(t) = x_0 + v_0 t \ge 0$. *Trường hợp $v_0 < 0$.* Khi đó $x_0 \ge \frac12 v_0^2$. Trên $[0, T]$ với $T = -v_0$ ta có $v = v_0 + t \le 0$ và $x(t) = x_0 + v_0 t + \frac12 t^2$. Hàm này giảm tới $x(T) = x_0 - \frac12 v_0^2 \ge 0$. Sau $T$ vận tốc bằng $0$ và $x$ giữ nguyên tại $x(T) \ge 0$. Cùng với phần 1, $S$ là tập lớn nhất mà từ đó có thể giữ $x \ge 0$.
3. Viết hệ dưới dạng @eq:lyct-affine với $f(x, v) = (v, 0)$ và $G = (0, 1)^{\mathsf T}$. Với $h = x$ ta được $a = v$ và $b = 0$ tại mọi điểm. Vậy định nghĩa đòi hỏi $a + \alpha(h) > 0$ trên toàn bộ $D$. Nhưng $D \supseteq C$ chứa $(0, -1)$, tại đó $a + \alpha(0) = -1 < 0$. Vậy với mọi $D$ và mọi $\alpha$, hàm $h$ đều không phải là một hàm chắn điều khiển. Điều khiển tác động lên $h$ chỉ qua $v$, chậm hơn một bậc đạo hàm, như trong trường hợp thất bại ở cuối Mục 5.8.
:::

::: solution exr:lyct-clf-square-plus
1. Hàm $W$ thuộc lớp $C^2$, $W(0) = 0$, $W > 0$ ngoài $0$, và $W \ge V$, nên $W$ không bị chặn theo bán kính. Đặt $\lambda = 1 + 2V$, nên $\lambda \ge 1 > 0$. Khi đó $\nabla W = \lambda \nabla V$, do đó $a_W = \lambda a$ và $b_W = \lambda b$. Với $x \ne 0$ có $b_W(x) = 0$ ta được $b(x) = 0$, nên $a(x) < 0$ và $a_W(x) = \lambda a(x) < 0$.
2. Với mỗi $u$, $a_W + b_W u = \lambda (a + bu)$ cùng dấu với $a + bu$. Vậy $\delta$ và các giá trị nhỏ $u$ dùng được cho $V$ cũng dùng được cho $W$.
3. Với $\beta > 0$, $\phi(\lambda a, \lambda^2 \beta) = (a + \sqrt{a^2 + \lambda^2 \beta^2}) / (\lambda \beta)$. Vậy với $b \ne 0$,
$$ k_W = -\phi(\lambda a, \lambda^2 |b|^2) \, \lambda b^{\mathsf T} = -\frac{a + \sqrt{a^2 + \lambda^2 |b|^4}}{|b|^2} \, b^{\mathsf T} , \qquad k_V = -\frac{a + \sqrt{a^2 + |b|^4}}{|b|^2} \, b^{\mathsf T} . $$
Tại mỗi $x \ne 0$ có $b(x) \ne 0$ ta có $\lambda > 1$, nên $k_W(x) \ne k_V(x)$. Với $x' = x + u$ và $V = \frac12 x^2$ ta có $a = x^2$, $b = x$ và $\lambda = 1 + x^2$. Vậy $k_V(x) = -(1 + \sqrt 2) x$ và
$$ k_W(x) = -\Big( 1 + \sqrt{1 + (1 + x^2)^2} \Big) x . $$
Chẳng hạn $k_V(1) \approx -2.414$ và $k_W(1) = -(1 + \sqrt 5) \approx -3.236$. Cả hai luật điều khiển có hệ số góc $-(1 + \sqrt 2)$ tại $0$.
:::

::: solution exr:lyct-lean-sontag
Vì $b \ne 0$, $b \cdot (-(a + s)/b) = -(a + s)$ với $s = \sqrt{a^2 + b^4}$, nên $a + bk = -s$. Vì $b^4 > 0$, $a^2 + b^4 > 0$, nên $s > 0$ và $a + bk < 0$. Cuối cùng $(-s)^2 = s^2 = a^2 + b^4$ theo `Real.sq_sqrt`, định lý này cần $a^2 + b^4 \ge 0$. Lean với Mathlib chấp nhận chứng minh này.

```lean
import Mathlib

/-- The scalar form of Sontag's formula. For real `a` and `b ≠ 0`, the value
`k = -(a + √(a² + b⁴)) / b` gives `a + b k = -√(a² + b⁴)`, a negative number
whose square is `a² + b⁴`. -/
theorem sontag_scalar (a b : ℝ) (hb : b ≠ 0) :
    a + b * (-(a + Real.sqrt (a ^ 2 + b ^ 4)) / b) = -Real.sqrt (a ^ 2 + b ^ 4) ∧
      a + b * (-(a + Real.sqrt (a ^ 2 + b ^ 4)) / b) < 0 ∧
      (a + b * (-(a + Real.sqrt (a ^ 2 + b ^ 4)) / b)) ^ 2 = a ^ 2 + b ^ 4 := by
  have hk : a + b * (-(a + Real.sqrt (a ^ 2 + b ^ 4)) / b) = -Real.sqrt (a ^ 2 + b ^ 4) := by
    rw [mul_div_assoc', mul_div_cancel_left₀ _ hb]
    ring
  have hb4 : 0 < b ^ 4 := Even.pow_pos (by decide) hb
  have hpos : 0 < a ^ 2 + b ^ 4 := by positivity
  refine ⟨hk, ?_, ?_⟩
  · rw [hk]
    exact neg_neg_of_pos (Real.sqrt_pos.mpr hpos)
  · rw [hk, neg_sq, Real.sq_sqrt hpos.le]
```
:::
