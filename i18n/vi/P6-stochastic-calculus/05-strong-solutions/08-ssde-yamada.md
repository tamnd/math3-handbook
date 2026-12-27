---
title: Các hệ số Hölder
source: content/P6-stochastic-calculus/05-strong-solutions/08-ssde-yamada.md
source_hash: "c5090d38"
translator: agent
reviewed_by: ""
---

Các mô hình lãi suất và quần thể dùng nhiễu $\sigma \sqrt{X_t} \, dB_t$, với độ lớn là căn bậc hai của trạng thái. Hàm $\sqrt x$ không Lipschitz tại $0$. Với một phương trình vi phân thường, điều này nghiêm trọng: $x' = \sqrt{\lvert x \rvert}$ xuất phát từ $x(0) = 0$ có nghiệm $0$, và với mỗi $c \ge 0$ còn có nghiệm $x_c(t) = (t - c)^2/4$ khi $t \ge c$ và $0$ trước đó, vì $x_c' = (t - c)/2 = \sqrt{x_c}$ (@fig:ssde-sqrt). Khi hàm này là hệ số của nhiễu, trong trường hợp một chiều, nó không gây hại như vậy.

::: figure fig:ssde-sqrt {fig=p6-ssde-sqrt width=0.85}
Các nghiệm của $x' = \sqrt{\lvert x \rvert}$ xuất phát từ $x(0) = 0$ trên $[0, 3]$: nghiệm $0$ (nét đậm) và các nghiệm $x_c$ rời $0$ tại các thời điểm $c = 0, 0.5, 1, 1.5, 2$ (nét mảnh). Mọi điểm $(t, y)$ với $0 \le y \le t^2/4$ nằm trên nghiệm $x_c$ với $c = t - 2\sqrt y$.
:::

::: theorem thm:ssde-yamada (Yamada và Watanabe)
Cho $d = m = 1$. Giả sử $\lvert b(t, x) - b(t, y) \rvert \le K \lvert x - y \rvert$ và $\lvert \sigma(t, x) - \sigma(t, y) \rvert \le h(\lvert x - y \rvert)$ với mọi $t$, $x$ và $y$, trong đó $h : [0, \infty) \to [0, \infty)$ là hàm tăng với $h(0) = 0$ và $h(u) > 0$ khi $u > 0$, và
$$ \int_0^\varepsilon \frac{du}{h(u)^2} = \infty \quad \text{với mọi } \varepsilon > 0 . $$ {#eq:ssde-osgood}
Khi đó @eq:ssde-sde có tính duy nhất theo quỹ đạo.
:::

::: proof
Trước hết, $h(u) \to 0$ khi $u \downarrow 0$, vì nếu không thì $h \ge c > 0$ gần $0$ và tích phân @eq:ssde-osgood sẽ hữu hạn. Vậy $\sigma$ liên tục theo $x$.

*Các hàm $\varphi_k$.* Đặt $a_0 = 1$, và chọn $a_1 > a_2 > \dots$ sao cho $\int_{a_k}^{a_{k - 1}} h(u)^{-2} \, du = k$; theo @eq:ssde-osgood, ta chọn được như vậy. Khi đó $a_k \downarrow 0$. Cho $\psi_k$ là một hàm liên tục có giá trong $(a_k, a_{k - 1})$, với $0 \le \psi_k(u) \le 2/(k h(u)^2)$ và $\int \psi_k = 1$. Hàm này tồn tại, vì cận trên có tích phân $2$ ở đó. Đặt
$$ \varphi_k(x) = \int_0^{\lvert x \rvert} \int_0^y \psi_k(u) \, du \, dy . $$
Khi đó $\varphi_k$ thuộc $C^2$, với $\lvert \varphi_k' \rvert \le 1$ và $\varphi_k''(x) = \psi_k(\lvert x \rvert)$, và $\lvert x \rvert - a_{k - 1} \le \varphi_k(x) \le \lvert x \rvert$. Vậy $\varphi_k(x) \to \lvert x \rvert$.

*Ước lượng.* Cho $X$ và $X'$ là các nghiệm mạnh với cùng $B$ và cùng giá trị ban đầu, đặt $\tau = \inf \{ t : \lvert X_t \rvert \ge N \text{ hoặc } \lvert X'_t \rvert \ge N \}$, và đặt $\Delta_t = X_{t \wedge \tau} - X'_{t \wedge \tau}$. Viết $\delta b_s = b(s, X_s) - b(s, X'_s)$ và $\delta \sigma_s = \sigma(s, X_s) - \sigma(s, X'_s)$. Công thức Itô (@thm:itof-ito) áp dụng cho $\varphi_k(\Delta_t)$ cho ta
$$ \varphi_k(\Delta_t) = \int_0^{t \wedge \tau} \varphi_k'(\Delta_s) \, \delta b_s \, ds + \int_0^{t \wedge \tau} \varphi_k'(\Delta_s) \, \delta \sigma_s \, dB_s + \frac12 \int_0^{t \wedge \tau} \psi_k(\lvert \Delta_s \rvert) \, \delta \sigma_s^2 \, ds . $$
Trong tích phân ở giữa, hàm dưới dấu tích phân bị chặn, vì $\lvert \varphi_k' \rvert \le 1$ và $\lvert \delta \sigma_s \rvert \le h(\lvert \Delta_s \rvert) \le h(2N)$, nên số hạng ở giữa có trung bình $0$. Trong số hạng cuối, $\delta \sigma_s^2 \le h(\lvert \Delta_s \rvert)^2$, nên hàm dưới dấu tích phân không lớn hơn $\frac12 \cdot 2/k = 1/k$. Trong số hạng đầu, hàm dưới dấu tích phân không lớn hơn $K \lvert \Delta_s \rvert$. Do đó
$$ \mathbb{E} \varphi_k(\Delta_t) \le K \int_0^t \mathbb{E} \lvert \Delta_s \rvert \, ds + \frac{t}{k} . $$
Khi $k \to \infty$, $\mathbb{E} \lvert \Delta_t \rvert \le K \int_0^t \mathbb{E} \lvert \Delta_s \rvert \, ds$ theo định lý hội tụ bị trội, vì $\lvert \Delta \rvert \le 2N$. @lem:ssde-gronwall với $a = 0$ cho $\Delta = 0$, và khi $N \to \infty$, hai nghiệm trùng nhau.
:::

Lập luận này chỉ dùng được trong trường hợp một chiều. Hàm $h(u) = C u^\alpha$ thỏa mãn @eq:ssde-osgood khi và chỉ khi $\alpha \ge \frac12$, và @exr:ssde-holder-alpha cho thấy $\frac12$ là ngưỡng đúng. Độ trôi vẫn phải là Lipschitz: ví dụ $x' = \sqrt{\lvert x \rvert}$ ở trên là trường hợp $\sigma = 0$.

::: example ex:ssde-cir (Phương trình Cox-Ingersoll-Ross)
Cho $\kappa, \theta, \sigma > 0$, và xét
$$ dX_t = \kappa (\theta - X_t) \, dt + \sigma \sqrt{\lvert X_t \rvert} \, dB_t , \qquad X_0 = x \ge 0 . $$ {#eq:ssde-cir}
Độ trôi là Lipschitz, và $\lvert \sigma \sqrt{\lvert x \rvert} - \sigma \sqrt{\lvert y \rvert} \rvert \le \sigma \sqrt{\lvert x - y \rvert}$, nên @thm:ssde-yamada với $h(u) = \sigma \sqrt u$ cho tính duy nhất theo quỹ đạo. Một nghiệm tồn tại và ở lại trong $[0, \infty)$; cả hai kết quả được phát biểu ở đây mà không chứng minh [@karatzasshreve1991, Sections 5.2 to 5.4]. Quá trình Bessel bình phương có số chiều $d$ của @def:itof-bessel giải $dZ = d \, dt + 2 \sqrt Z \, dW$, và định lý với $h(u) = 2 \sqrt u$ cho thấy phương trình này cũng có tính duy nhất theo quỹ đạo.

Nghiệm có đạt tới $0$ không? Ta tìm một hàm $s$ trên $(0, \infty)$ sao cho $\mathcal{L} s = 0$, tức là $\frac12 \sigma^2 x \, s''(x) + \kappa(\theta - x) s'(x) = 0$. Với $\nu = 2\kappa\theta/\sigma^2$, nghiệm của nó là
$$ s'(x) = x^{-\nu} e^{2\kappa x/\sigma^2} . $$
Theo công thức Itô, $s(X_t)$ là một martingale địa phương khi $X$ còn ở trong $[a, b]$ với $0 < a < x < b$, nên $X$ rời đoạn này tại $a$ với xác suất $(s(b) - s(x))/(s(b) - s(a))$. Khi $a \downarrow 0$, xác suất này dần tới $0$ nếu $s(0+) = -\infty$, tức là nếu $\int_0 x^{-\nu} \, dx = \infty$. Điều này có nghĩa là $\nu \ge 1$, hay $2 \kappa \theta \ge \sigma^2$. Với $\kappa = \theta = 1$, giá trị $\sigma = \frac12$ cho $\nu = 8$, và nghiệm không bao giờ đạt tới $0$. Giá trị $\sigma = 2$ cho $\nu = \frac12$, và nghiệm chạm $0$ hết lần này đến lần khác (@fig:ssde-cir). @exr:ssde-cir-feller hoàn tất lập luận.
:::

::: figure fig:ssde-cir {fig=p6-ssde-cir width=0.95}
Các quỹ đạo của phương trình Cox-Ingersoll-Ross với $\kappa = \theta = 1$ xuất phát từ $1$ trên $[0, 5]$, lấy từ phân phối chuyển tiếp chính xác. (a) $\sigma = \frac12$, nên $2\kappa\theta \ge \sigma^2$: các quỹ đạo không chạm $0$. (b) $\sigma = 2$: các quỹ đạo xuống tới $0$ rồi lại rời khỏi nó.
:::

::: check chk:ssde-yamada
1. $h(u) = u \log(1/u)$ với $u$ nhỏ có thỏa mãn @eq:ssde-osgood không?
2. Vì sao chứng minh của @thm:ssde-yamada không cần $\mathbb{E} \lvert X_0 \rvert^2 < \infty$?
:::
