---
title: "Số hạng chính trong trường hợp một biến"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/04-hos-stationary-phase.md
source_hash: "2e9919f9"
translator: agent
reviewed_by: ""
---

## Định lý

Theo @cor:hos-localization chỉ một lân cận nhỏ của các điểm tới hạn là đáng kể. Ở đó pha gần giống $\varphi(x_0) + \frac12 \varphi''(x_0) (x - x_0)^2$. Vì vậy trước hết ta xét pha $x^2$ với một biên độ tổng quát, rồi đổi biến. Đó là **phương pháp pha dừng**. Với $\lambda > 0$ ta có tích phân chính xác
$$ \int_{-\infty}^\infty e^{i\lambda x^2 - x^2} \, dx = \Big( \frac{\pi}{1 - i\lambda} \Big)^{1/2} = \Big( \frac\pi\lambda \Big)^{1/2} e^{i\pi/4} \, \Big( 1 + \frac i\lambda \Big)^{-1/2} , $$ {#eq:hos-gauss}
trong đó ta lấy các căn có phần thực dương. Lý do là $\int e^{-zx^2} \, dx$ và $(\pi/z)^{1/2}$ chỉnh hình với $\operatorname{Re} z > 0$ và bằng nhau khi $z$ thực. Ta lấy $z = 1 - i\lambda = -i\lambda (1 + \frac i\lambda)$.

::: lemma lem:hos-quadratic-line (Pha $x^2$) {lean="none: new; Mathlib has the Gaussian integrals but not this expansion"}
Cho $b$ là một hàm Schwartz trên $\mathbb{R}$. Khi đó có một hằng số $C$ sao cho
$$ \Big| \int e^{i\lambda x^2} \, b(x) \, dx - \Big( \frac\pi\lambda \Big)^{1/2} e^{i\pi/4} \, b(0) \Big| \le C \lambda^{-3/2} \qquad (\lambda \ge 1) . $$ {#eq:hos-quadratic-line}
:::

::: proof
Ta trừ khỏi $b$ một hàm có cùng giá trị tại $0$ mà ta biết tích phân của nó: $b(x) = b(0) \, e^{-x^2} + x \, g(x)$. Hàm $g$ trơn tại $0$ theo công thức Taylor, và nó là một hàm Schwartz. Theo @eq:hos-gauss phần thứ nhất có tích phân $(\frac\pi\lambda)^{1/2} e^{i\pi/4} \, b(0) \, (1 + O(\frac1\lambda))$. Trong phần thứ hai thừa số $x$ khử điểm tới hạn:
$$ \int e^{i\lambda x^2} \, x \, g(x) \, dx = \int \frac{1}{2i\lambda} \, \frac{d}{dx} \big( e^{i\lambda x^2} \big) \, g(x) \, dx = -\frac{1}{2i\lambda} \int e^{i\lambda x^2} \, g'(x) \, dx . $$ {#eq:hos-factor-x}
Còn phải chứng minh rằng tích phân cuối là $O(\lambda^{-1/2})$. Ta làm như vậy một lần nữa và viết $g'(x) = g'(0) \, e^{-x^2} + x \, h(x)$ với một hàm Schwartz $h$. Phần thứ nhất có tích phân cấp $\lambda^{-1/2}$ theo @eq:hos-gauss, và phần thứ hai có cấp $\lambda^{-1}$ theo @eq:hos-factor-x với $h$ thay cho $g$.
:::

::: theorem thm:hos-one-variable (Pha dừng trong trường hợp một biến) {lean="none: new; Mathlib has no method of stationary phase"}
Cho $\varphi$ thực và trơn trên một khoảng mở $J$, và cho $a \in C_c^\infty(J)$. Giả sử $x_0$ là điểm tới hạn duy nhất của $\varphi$ trong $\operatorname{supp} a$, giả sử $\varphi''(x_0) \ne 0$, và gọi $s = \pm 1$ là dấu của $\varphi''(x_0)$. Khi đó có một hằng số $C$ sao cho
$$ \Big| \int e^{i\lambda\varphi(x)} \, a(x) \, dx - e^{i\lambda\varphi(x_0)} \, e^{i\pi s/4} \Big( \frac{2\pi}{\lambda \, |\varphi''(x_0)|} \Big)^{1/2} a(x_0) \Big| \le C \lambda^{-3/2} \qquad (\lambda \ge 1) . $$ {#eq:hos-one-variable}
:::

Nếu $\operatorname{supp} a$ chứa nhiều điểm tới hạn, tất cả đều có $\varphi'' \ne 0$, thì chỉ có hữu hạn điểm như vậy. Ta cắt $a$ theo @eq:hos-partition, và các số hạng chính cộng lại với nhau.

::: proof (Chứng minh của @thm:hos-one-variable)
Nếu $s = -1$, ta thay $\varphi$ bằng $-\varphi$ và $a$ bằng $\bar a$ rồi lấy liên hợp phức. Vậy ta giả sử $\varphi''(x_0) > 0$.

*Phép đổi biến.* Công thức Taylor với phần dư dạng tích phân cho $\varphi(x) = \varphi(x_0) + (x - x_0)^2 \, q(x)$ với $q(x) = \int_0^1 (1 - t) \, \varphi''(x_0 + t(x - x_0)) \, dt$. Ở đây $q$ trơn và $q(x_0) = \frac12 \varphi''(x_0) > 0$. Vậy ở gần $x_0$ hàm $y(x) = (x - x_0) \sqrt{q(x)}$ trơn với $y'(x_0) = \sqrt{q(x_0)} > 0$. Theo @thm:inverse-function và @rem:inv-ck có một khoảng mở $V \ni x_0$ mà trên đó $y$ có hàm ngược trơn $x(y)$. Trên $V$ ta có $\varphi = \varphi(x_0) + y^2$.

*Hai phần.* Cho $\eta \in C_c^\infty(V)$ bằng $1$ ở gần $x_0$. Giá của $(1 - \eta) a$ không chứa điểm tới hạn nào, nên phần này của biên độ đóng góp không quá $C\lambda^{-2}$. Với phần $\eta a$ ta đặt $x = x(y)$ và được
$$ \int e^{i\lambda\varphi} \, \eta a \, dx = e^{i\lambda\varphi(x_0)} \int e^{i\lambda y^2} \, b(y) \, dy , \qquad b(y) = (\eta a)(x(y)) \, x'(y) . $$
Hàm $b$ thuộc $C_c^\infty(\mathbb{R})$, và $b(0) = \frac{a(x_0)}{y'(x_0)} = a(x_0) \, \big( \frac{2}{\varphi''(x_0)} \big)^{1/2}$. Bây giờ @eq:hos-quadratic-line cho @eq:hos-one-variable.
:::

## Hàm Airy

::: example ex:hos-airy (Số hạng chính của $\operatorname{Ai}$)
Cho $x = -r$ với $r > 0$. Trong @eq:hos-airy ta đặt $t = \sqrt r \, u$. Với $\lambda = r^{3/2}$ và $\varphi(u) = \frac{u^3}{3} - u$
$$ \operatorname{Ai}(-r) = \frac{\sqrt r}{2\pi} \int_{-\infty}^\infty e^{i\lambda\varphi(u)} \, du . $$ {#eq:hos-airy-scaled}
Các điểm tới hạn là $u = \pm 1$, với $\varphi(\pm 1) = \mp \frac23$ và $\varphi''(\pm 1) = \pm 2$. Hai số hạng chính của @eq:hos-one-variable là liên hợp phức của nhau, và
$$ \operatorname{Ai}(-r) = \pi^{-1/2} \, r^{-1/4} \cos\big( \tfrac23 r^{3/2} - \tfrac\pi4 \big) + O(r^{-7/4}) \qquad (r \ge 1) . $$ {#eq:hos-airy-main}
Với sai số ta đã dùng $\sqrt r \, \lambda^{-3/2} = r^{1/2 - 9/4}$. Với $r = 5$ giá trị của hàm là $0.35076$ và số hạng chính là $0.34968$. Với $r = 2$ hai số đó là $0.22741$ và $0.21510$ (@fig:hos-airy).
:::

::: figure fig:hos-airy {fig=n13-hos-airy width=0.9}
Hàm Airy trên $[-15, 3]$ (nét liền) và số hạng chính của @eq:hos-airy-main với $x \le -0.4$ (nét đứt). Tại $x = -5$ hai giá trị khác nhau $0.0011$. Ở gần $x = 0$ hai điểm tới hạn gặp nhau.
:::

Tích phân trong @eq:hos-airy-scaled là suy rộng, còn định lý cần một giá compact. Vậy ta phải chặn phần ở xa các điểm tới hạn. Cho $\eta \in C_c^\infty(\mathbb{R})$ bằng $1$ trên $[-2, 2]$. Định lý và một phân hoạch cho tích phân của $e^{i\lambda\varphi} \eta$. Với phần còn lại, cho $v > 0$ đủ lớn để $\eta = 0$ ở ngoài $(-v, v)$. Ta lấy tích phân từng phần trên $[-v, v]$, ở đó $\varphi' = u^2 - 1 \ge 3$ trên giá của $1 - \eta$:
$$ \int_{-v}^v e^{i\lambda\varphi} (1 - \eta) \, du = \Big[ \frac{e^{i\lambda\varphi}}{i\lambda\varphi'} \Big]_{-v}^v - \frac{1}{i\lambda} \int_{-v}^v e^{i\lambda\varphi} \Big( \frac{1 - \eta}{\varphi'} \Big)' \, du . $$
Trước hết ta cho $v \to \infty$ với $\lambda$ cố định. Các số hạng biên dần tới $0$ vì $\varphi'(\pm v) \to \infty$. Hàm $g_1 = \big( \frac{1 - \eta}{\varphi'} \big)'$ là $O(|u|^{-3})$, nên tích phân cuối hội tụ tuyệt đối trên $\mathbb{R}$. Bây giờ ta lấy tích phân từng phần lần thứ hai, với $\frac{g_1}{\varphi'}$ thay cho $\frac{1 - \eta}{\varphi'}$, và được thêm một thừa số $\frac1\lambda$. Vậy hai đầu đóng góp không quá $C\lambda^{-2}$, và @eq:hos-airy-main đúng.

::: example ex:hos-bessel (Hàm Bessel $J_0$)
Cho $J_0(r) = \frac{1}{2\pi} \int_0^{2\pi} e^{ir\sin\theta} \, d\theta$. Pha $\sin\theta$ có các điểm tới hạn $\frac\pi2$ và $\frac{3\pi}{2}$, và @exr:hos-bessel suy ra
$$ J_0(r) = \Big( \frac{2}{\pi r} \Big)^{1/2} \cos\big( r - \tfrac\pi4 \big) + O(r^{-3/2}) \qquad (r \ge 1) . $$ {#eq:hos-bessel}
Với $r = 10$ giá trị của hàm là $-0.24594$ và số hạng chính là $-0.24676$. Với $r = 100$ hai số đó là $0.019986$ và $0.020083$.
:::

## Tính tích phân

Quy tắc Simpson cần vài điểm cho mỗi sóng, nên chi phí của nó tăng như $\lambda$. Phương pháp Filon cần ít điểm hơn. Trên một khoảng ngắn có trung điểm $m$ và nửa độ dài $h$ ta đặt $x = m + ht$ và tách phần tuyến tính của pha:
$$ e^{i\lambda\varphi(x)} \, a(x) = e^{i\lambda\varphi(m)} \, e^{i\theta t} \, G(t) , \qquad \theta = \lambda h \varphi'(m) . $$ {#eq:hos-filon}
Hàm $G$ không dao động nếu $\lambda h^2 |\varphi''|$ nhỏ. Vậy có một đa thức bậc $2$ gần với $G$, và ta tính được chính xác tích phân của tích của nó với $e^{i\theta t}$.

::: algorithm alg:hos-filon (Phương pháp Filon)
Đầu vào: các hàm $a$, $\varphi$ và $\varphi'$ trên $[\alpha, \beta]$, tham số $\lambda$ và số các phần.

1. Chia $[\alpha, \beta]$ thành các phần bằng nhau có độ dài $2h$. Trên mỗi phần tính $G(-1)$, $G(0)$ và $G(1)$ từ @eq:hos-filon, và gọi $p_0 + p_1 t + p_2 t^2$ là đa thức có các giá trị này.
2. Tính $M_j = \int_{-1}^1 t^j e^{i\theta t} \, dt$ với $j = 0, 1, 2$ từ các công thức chính xác, hoặc từ chuỗi lũy thừa nếu $|\theta| < 1$.
3. Cộng $h \, e^{i\lambda\varphi(m)} (p_0 M_0 + p_1 M_1 + p_2 M_2)$ vào tổng.
:::

Mã nằm trong `examples/N13/oscillatory`. Để $\lambda h^2 |\varphi''|$ có một giá trị nhỏ cố định, ta chỉ cần khoảng $C\sqrt\lambda$ phần. Với $\int_0^1 e^{i\lambda x^2} \, dx$ và $\lambda = 10^5$ có khoảng $16000$ sóng trong $[0, 1]$. Với $4000$ phần sai số là $2 \cdot 10^{-10}$.

::: check chk:hos-stationary-phase
1. Tìm số hạng chính của $\int e^{i\lambda\cos x} \, a(x) \, dx$ với $a \in C_c^\infty((-1, 1))$.
2. Trong chứng minh của @lem:hos-quadratic-line, vì sao một lần lấy tích phân từng phần chưa cho ngay cận $O(\lambda^{-3/2})$?
3. Với tích phân Airy, vì sao ta cho $v \to \infty$ trước khi cho $\lambda \to \infty$?
:::
