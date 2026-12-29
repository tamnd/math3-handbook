---
title: "Định lý Borell"
source: content/D9-boolean-functions/10-majority-is-stablest/04-mjst-borell.md
source_hash: "5c422984"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng các nửa không gian là những tập ổn định nhất trong không gian Gauss. Chứng minh của Mossel và Neeman [@mosselneeman2015], ở dạng các bài tập của O'Donnell [@odonnell2014, Exercises 11.26 to 11.29], cho hai hàm chuyển động theo toán tử nhiễu và theo dõi một đại lượng tăng dần.

Với $t \ge 0$, cho $P_t = U_{e^{-t}}$ là nửa nhóm của Chương 9, tức toán tử nhiễu Gauss của @def:gsip-noise với $\rho = e^{-t}$. Với $r = e^{-t}$ và $\sigma_t = \sqrt{1 - r^2}$,
$$ P_t h(x) = \mathbb{E}\big[ h(r x + \sigma_t W) \big] , $$
trong đó $W$ có phân phối $\gamma_n$. Theo phần 3 của @prop:gsip-noise, $P_0 h = h$ và $P_t P_u = P_{t + u}$ hầu khắp nơi. Giá trị $P_t h(x)$ là một trung bình của các giá trị của $h$, nên $P_t$ giữ nguyên các cận của $h$. Phần 4 của @prop:gsip-noise nói rằng $P_t h$ trơn với $t > 0$. Ta cũng cần các cận cho các đạo hàm của nó. Với một hàm $u$ có đạo hàm đến cấp hai, đặt
$$ L u(x) = \Delta u(x) - \langle x, \nabla u(x) \rangle , $$
trong đó $\Delta u = \sum_i \partial_i^2 u$. Toán tử $L$ đẩy $P_t$ tiến lên theo thời gian, như phần 4 của bổ đề sau đây chỉ ra.

## Bốn tính chất của nửa nhóm

::: lemma lem:mjst-semigroup (Các tính chất của nửa nhóm) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $G \sim \gamma_n$.

1. Cho $u$ khả vi hai lần với các đạo hàm cấp $1$ và cấp $2$ liên tục và bị chặn. Cho $v$ bị chặn và khả vi với gradient liên tục và bị chặn. Khi đó $\mathbb{E}[v(G) \, L u(G)] = -\mathbb{E}[\langle \nabla v(G), \nabla u(G) \rangle]$.
2. Cho $h$ đo được với $\lvert h \rvert \le 1$, và cho $t_0 > 0$. Với $t \ge t_0$, hàm $P_t h$ có các đạo hàm riêng liên tục ở mọi cấp, và mỗi đạo hàm riêng bị chặn bởi một số chỉ phụ thuộc vào $n$, $t_0$ và cấp của nó.
3. Cho $u$ có các đạo hàm riêng cấp $1$ và cấp $2$ liên tục và bị chặn. Khi đó $\partial_i P_s u = e^{-s} P_s(\partial_i u)$ với $s \ge 0$, và do đó $\Delta P_s u = e^{-2s} P_s(\Delta u)$.
4. Cho $h$ như trong phần 2. Khi đó với mỗi $x$ và $t > 0$, $\frac{\partial}{\partial t} P_t h(x) = L P_t h(x)$.
:::

::: proof
*Phần 1.* Trước hết cho $n = 1$, và cho $\varphi$ là mật độ của $N(0, 1)$. Vì $\varphi'(x) = -x \varphi(x)$, ta có $(u' \varphi)' = (u'' - x u') \varphi = (L u) \varphi$. Tích phân từng phần trên $[-R, R]$ (@thm:integration-by-parts) cho
$$ \int_{-R}^{R} v \, (L u) \, \varphi \, dx = \Big[ v u' \varphi \Big]_{-R}^{R} - \int_{-R}^{R} v' u' \varphi \, dx . $$
Số hạng trong ngoặc vuông dần tới $0$ khi $R \to \infty$, vì $v$ và $u'$ bị chặn. Các hàm dưới dấu tích phân bị chặn bởi các hằng số nhân với $(1 + \lvert x \rvert) \varphi(x)$, một hàm khả tích, nên cả hai tích phân đều hội tụ. Với $n \ge 1$, số hạng $v \, (\partial_i^2 u - x_i \partial_i u)$ là trường hợp $n = 1$ theo biến $x_i$, với các biến khác cố định. Ta lấy tích phân theo $x_i$ trước, nhờ định lý Fubini (@thm:fub-fubini), rồi lấy tổng theo $i$.

*Phần 2.* Đặt $r = e^{-t}$ và $\sigma = \sigma_t$. Khi đó $P_t h(x) = \int h(y) \, k(x, y) \, dy$ với nhân
$$ k(x, y) = (2\pi \sigma^2)^{-n/2} \exp\Big( -\frac{\lvert y - r x \rvert^2}{2 \sigma^2} \Big) . $$
Đặt $z = (y - r x)/\sigma$. Mỗi đạo hàm theo $x_i$ của $k$ là $(r/\sigma) z_i k$, và mỗi đạo hàm theo $x_i$ của $z_j$ là $-(r/\sigma)$ hoặc $0$. Vậy đạo hàm riêng $\partial^\alpha$ theo $x$ cấp $m = \lvert \alpha \rvert$ của $k$ là $(r/\sigma)^m Q(z) \, k$, với một đa thức $Q$ có bậc không quá $m$ chỉ phụ thuộc vào $\alpha$. Với $x$ trong một hình cầu $\lvert x \rvert \le R$, ta có $\lvert y - r x \rvert^2 \ge \lvert y \rvert^2/2 - R^2$, nên các đạo hàm này bị chặn bởi một hàm khả tích của $y$. Theo @thm:mct-parameter-derivative, áp dụng một lần cho mỗi đạo hàm, ta có thể lấy đạo hàm dưới dấu tích phân. Trở lại biến $z$,
$$ \begin{aligned} \partial^\alpha P_t h(x) &= \Big( \frac{r}{\sigma} \Big)^{m} \, \mathbb{E}\big[ h(r x + \sigma W) \, Q(W) \big] , \\ \lvert \partial^\alpha P_t h(x) \rvert &\le \Big( \frac{r}{\sigma} \Big)^{m} \mathbb{E} \lvert Q(W) \rvert . \end{aligned} $$
Thương $r/\sigma = 1/\sqrt{e^{2t} - 1}$ giảm theo $t$, nên cận tại $t_0$ dùng được cho mọi $t \ge t_0$. Theo @thm:mct-dominated, các đạo hàm này liên tục.

*Phần 3.* Ở đây $P_s u(x) = \mathbb{E}[u(e^{-s} x + \sigma_s W)]$, và đạo hàm theo $x_i$ của hàm dưới dấu tích phân là $e^{-s} (\partial_i u)(e^{-s} x + \sigma_s W)$, một hàm bị chặn. Vậy @thm:mct-parameter-derivative cho công thức thứ nhất. Áp dụng công thức này hai lần, ta được công thức thứ hai.

*Phần 4.* Cố định $t > 0$ và $x$, và đặt $u = P_{t/2} h$. Khi đó $P_{t + \tau} h = P_{t/2 + \tau} u$ hầu khắp nơi với $\lvert \tau \rvert < t/2$. Theo phần 2, cả hai vế đều liên tục theo $x$, nên chúng bằng nhau tại mọi điểm. Cũng theo phần 2, các đạo hàm mọi cấp của $u$ liên tục và bị chặn. Đặt $W_s = e^{-s} x + \sigma_s W$. Vì $\frac{d}{ds} \sigma_s = e^{-2s}/\sigma_s$,
$$ \frac{d}{ds} u(W_s) = -e^{-s} \langle x, \nabla u(W_s) \rangle + \frac{e^{-2s}}{\sigma_s} \langle W, \nabla u(W_s) \rangle . $$
Với $s$ trong $[t/4, t]$, đạo hàm này bị chặn bởi một hằng số nhân với $1 + \lvert W \rvert$, một hàm khả tích. Vậy $\frac{d}{ds} P_s u(x)$ là trung bình của vế phải. Áp dụng phần 1 cho hàm $z \mapsto z_i$, với $L z_i = -z_i$, và cho $v(z) = \partial_i u(e^{-s} x + \sigma_s z)$, ta được $\mathbb{E}[W_i v(W)] = \mathbb{E}[\partial_i v(W)] = \sigma_s \mathbb{E}[\partial_i^2 u(W_s)]$. Do đó
$$ \frac{d}{ds} P_s u(x) = -\langle x, e^{-s} P_s(\nabla u)(x) \rangle + e^{-2s} P_s(\Delta u)(x) = L P_s u(x) , $$
theo phần 3. Tại $s = t/2$, đây chính là khẳng định.
:::

## Định lý

::: theorem thm:mjst-borell (Định lý Borell cho hai hàm) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $n \ge 1$ và $0 \le \rho < 1$. Cho $f, g \colon \mathbb{R}^n \to [0, 1]$ đo được, và cho $(G, G')$ là một cặp tương quan với hệ số $\rho$ trong $\mathbb{R}^n$. Khi đó
$$ \mathbb{E}\big[ \Lambda_\rho(f(G), g(G')) \big] \le \Lambda_\rho\big( \mathbb{E}[f(G)], \ \mathbb{E}[g(G')] \big) . $$ {#eq:mjst-borell}
:::

Ta gọi đây là **định lý Borell về độ ổn định với nhiễu**.

::: proof
Ta viết $J = \Lambda_\rho$, $\sigma = \sqrt{1 - \rho^2}$, $\mu = \mathbb{E}[f(G)]$ và $\nu = \mathbb{E}[g(G')]$.

*Bước 1: các giá trị trong $[\varepsilon, 1 - \varepsilon]$.* Cho $0 < \varepsilon < \frac{1}{2}$, và cho $f$ và $g$ nhận giá trị trong $[\varepsilon, 1 - \varepsilon]$. Đặt $f_t = P_t f$, $g_t = P_t g$ và
$$ \Psi(t) = \mathbb{E}\big[ J(f_t(G), g_t(G')) \big] \qquad (t \ge 0) . $$
Các giá trị của $f_t$ và $g_t$ nằm trong $[\varepsilon, 1 - \varepsilon]$. Trên hình vuông $[\varepsilon, 1 - \varepsilon]^2$, các đạo hàm cấp $1$ và cấp $2$ của $J$ liên tục theo @lem:mjst-matrix, nên chúng bị chặn.

*Bước 2: $\Psi$ không giảm trên $(0, \infty)$.* Cố định $t_0 > 0$, và cho $t > t_0$. Theo phần 4 của @lem:mjst-semigroup và quy tắc dây chuyền, đạo hàm theo $t$ của hàm dưới dấu tích phân trong $\Psi$ là
$$ J_a(f_t(G), g_t(G')) \, L f_t(G) + J_b(f_t(G), g_t(G')) \, L g_t(G') . $$
Theo @eq:mjst-derivatives, các đạo hàm cấp một của $J$ nằm trong $[0, 1]$. Theo phần 2 của @lem:mjst-semigroup, $\lvert L f_t(x) \rvert \le c(1 + \lvert x \rvert)$ với $t \ge t_0$, với một hằng số $c$, và điều tương tự đúng với $g_t$. Vậy @thm:mct-parameter-derivative áp dụng được, và $\Psi'(t)$ là trung bình của tổng này.

Xét số hạng thứ nhất. Vì $G' = \rho G + \sigma W$ với $W$ độc lập với $G$, định lý Fubini viết trung bình của số hạng này dưới dạng $\mathbb{E}[v(G) \, L f_t(G)]$, với
$$ v(x) = \mathbb{E}\big[ J_a\big( f_t(x), \ g_t(\rho x + \sigma W) \big) \big] . $$
Ở đây $v$ bị chặn, và theo @thm:mct-parameter-derivative, gradient của nó là
$$ \nabla v(x) = \mathbb{E}\big[ J_{aa} \, \nabla f_t(x) + \rho J_{ab} \, \nabla g_t(\rho x + \sigma W) \big] , $$
trong đó $J_{aa}$ và $J_{ab}$ được lấy tại $(f_t(x), g_t(\rho x + \sigma W))$. Gradient này liên tục và bị chặn. Phần 1 của @lem:mjst-semigroup, cùng định lý Fubini một lần nữa, cho
$$ \mathbb{E}[v(G) \, L f_t(G)] = -\mathbb{E}\Big[ J_{aa} \lvert \nabla f_t(G) \rvert^2 + \rho J_{ab} \langle \nabla f_t(G), \nabla g_t(G') \rangle \Big] , $$
với $J_{aa}$ và $J_{ab}$ tại $(f_t(G), g_t(G'))$. Cặp $(G', G)$ cũng tương quan với hệ số $\rho$, nên số hạng thứ hai cho cùng kết quả khi đổi vai trò của $G$ và $G'$. Vậy với $u = \nabla f_t(G)$ và $w = \nabla g_t(G')$, hai vectơ trong $\mathbb{R}^n$,
$$ \Psi'(t) = -\mathbb{E}\Big[ J_{aa} \lvert u \rvert^2 + 2 \rho J_{ab} \langle u, w \rangle + J_{bb} \lvert w \rvert^2 \Big] \ge 0 , $$
theo phần 2 của @lem:mjst-matrix tại điểm $(f_t(G), g_t(G'))$, vì $\rho \ge 0$. Vậy $\Psi$ không giảm trên $(t_0, \infty)$, và $t_0 > 0$ là tùy ý.

*Bước 3: hai giới hạn.* Vì $h_0 = 1$, ta có $\hat{f}(0) = \mu$. Theo phần 2 của @prop:gsip-eigen và @eq:gsip-expansion,
$$ \lVert f_t - f \rVert_2^2 = \sum_\alpha \big( 1 - e^{-t \lvert \alpha \rvert} \big)^2 \hat{f}(\alpha)^2 , \qquad \lVert f_t - \mu \rVert_2^2 = \sum_{\alpha \ne 0} e^{-2t \lvert \alpha \rvert} \hat{f}(\alpha)^2 . $$
Mỗi số hạng không vượt quá $\hat{f}(\alpha)^2$, và $\sum_\alpha \hat{f}(\alpha)^2 = \lVert f \rVert_2^2 \le 1$. Định lý hội tụ bị trội cho chuỗi (@thm:mct-dominated) cho $\lVert f_t - f \rVert_2 \to 0$ khi $t \to 0$ và $\lVert f_t - \mu \rVert_2 \to 0$ khi $t \to \infty$. Điều tương tự đúng với $g$ và $\nu$. Vì $G$ và $G'$ có phân phối $\gamma_n$, phần 4 của @prop:mjst-lambda và bất đẳng thức Cauchy-Schwarz cho
$$ \begin{aligned} \lvert \Psi(t) - \Psi(0) \rvert &\le \lVert f_t - f \rVert_2 + \lVert g_t - g \rVert_2 , \\ \lvert \Psi(t) - J(\mu, \nu) \rvert &\le \lVert f_t - \mu \rVert_2 + \lVert g_t - \nu \rVert_2 . \end{aligned} $$
Theo Bước 2, $\Psi(t) \le \Psi(t')$ với $0 < t < t'$. Cho $t \to 0$ rồi cho $t' \to \infty$, ta được $\Psi(0) \le J(\mu, \nu)$, chính là @eq:mjst-borell.

*Bước 4: mọi giá trị trong $[0, 1]$.* Với $f$ và $g$ tổng quát, đặt $f^\varepsilon = \varepsilon + (1 - 2\varepsilon) f$ và $g^\varepsilon = \varepsilon + (1 - 2\varepsilon) g$. Hai hàm này nhận giá trị trong $[\varepsilon, 1 - \varepsilon]$, và $\lvert f^\varepsilon - f \rvert \le \varepsilon$ và $\lvert g^\varepsilon - g \rvert \le \varepsilon$. Theo cận trong phần 4 của @prop:mjst-lambda, mỗi vế của @eq:mjst-borell thay đổi không quá $2\varepsilon$. Cho $\varepsilon \to 0$.
:::

Chứng minh không cần $f$ và $g$ trơn, và dấu của $\rho$ chỉ có vai trò ở Bước 2.

::: corollary cor:mjst-borell-stability (Các nửa không gian là những tập ổn định nhất) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $n \ge 1$, cho $f, g \colon \mathbb{R}^n \to [0, 1]$ đo được với các trung bình $\mu$ và $\nu$, và cho $(G, G')$ là một cặp tương quan với hệ số $\rho$.

1. Nếu $0 \le \rho < 1$, thì $\mathbb{E}[f(G) g(G')] \le \Lambda_\rho(\mu, \nu)$. Nói riêng, $\Pr[G \in A, G' \in B] \le \Lambda_\rho(\gamma_n(A), \gamma_n(B))$ với các tập đo được $A$ và $B$, với dấu bằng cho các nửa không gian song song như trong phần 1 của @prop:mjst-lambda.
2. Nếu $-1 < \rho < 0$, thì $\mathbb{E}[f(G) g(G')] \ge \Lambda_\rho(\mu, \nu)$.
:::

::: proof
*Phần 1.* Theo phần 5 của @prop:mjst-lambda, $\Lambda_\rho(a, b) \ge ab$ với $\rho \ge 0$. Áp dụng điều này với $a = f(G)$ và $b = g(G')$, lấy trung bình, và dùng @thm:mjst-borell. Với $f = 1_A$ và $g = 1_B$, tích $f(G) g(G')$ là hàm chỉ thị của biến cố.

*Phần 2.* Cặp $(G, -G')$ tương quan với hệ số $\lvert \rho \rvert$, vì $-G' = \lvert \rho \rvert G + \sqrt{1 - \rho^2} \, (-W)$ và $-W$ có phân phối $\gamma_n$. Đặt $\tilde{g}(y) = 1 - g(-y)$, với giá trị trong $[0, 1]$. Trung bình của nó là $\mathbb{E}[\tilde{g}(-G')] = 1 - \nu$, vì $-G'$ và $G'$ có cùng phân phối. Khi đó $f(G) g(G') = f(G) - f(G) \tilde{g}(-G')$, và phần 1 với $\lvert \rho \rvert$ cho
$$ \mathbb{E}[f(G) g(G')] \ge \mu - \Lambda_{\lvert \rho \rvert}(\mu, 1 - \nu) = \Lambda_\rho(\mu, \nu) , $$
theo @eq:mjst-reflection.
:::

Với $f = g$, phần 1 nói rằng độ ổn định với nhiễu Gauss của một hàm có giá trị trong $[0, 1]$ và có trung bình $\mu$ không vượt quá $\Lambda_\rho(\mu, \mu)$, và một nửa không gian đạt giá trị này. Borell chứng minh định lý này năm 1985 bằng một phương pháp khác [@borell1985], và phần ghi chú có thêm về lịch sử.

::: example ex:mjst-flow (Khoảng dịch dần về nửa đường thẳng)
Lấy $n = 1$, $\rho = \frac{1}{2}$ và $f = g = 1_I$ cho khoảng $I = [-c, c]$ của @ex:mjst-two-sets. Khi đó $f_t(x) = \Phi((c - rx)/\sigma_t) - \Phi((-c - rx)/\sigma_t)$ với $r = e^{-t}$. Chương trình `examples/D9/stablest` lấy tổng trên một lưới có bước $0.05$ trên $[-8, 8]^2$ theo $G$ và $W$. Chương trình tìm được $\Psi(0) = 0.27660$, $\Psi(0.5) = 0.3292$ và $\Psi(2) = 0.3333$. Dòng này đưa độ ổn định của khoảng tới độ ổn định của nửa đường thẳng. @fig:mjst-flow vẽ các hàm $f_t$.
:::

::: figure fig:mjst-flow {fig=d9-mjst-flow width=0.9 panels=2}
Dòng của @ex:mjst-flow cho khoảng $[-0.674, 0.674]$ và $\rho = \frac{1}{2}$. (a) Các hàm $f_t = P_t 1_I$ trên $x \ge 0$, vì chúng là hàm chẵn: $t = 0$ (bậc thang), $t = 0.1$ (nét liền), $t = 0.5$ (nét đứt) và $t = 2$ (chấm chấm, gần hằng số $\frac{1}{2}$). (b) Số $\Psi(t)$, trên một trục bắt đầu từ $0.27$, tăng từ $0.27660$ đến đường nét đứt $\frac{1}{3}$.
:::

::: check chk:mjst-borell

Cho $f = g = 1_H$ với nửa không gian $H = (-\infty, 0]$ trên đường thẳng, và $\rho = \frac{1}{2}$. Hãy tìm cả hai vế của @eq:mjst-borell. Vì sao các Bước 1 đến 3 không áp dụng được cho hàm $f$ này, và bước nào bao quát nó?
:::
