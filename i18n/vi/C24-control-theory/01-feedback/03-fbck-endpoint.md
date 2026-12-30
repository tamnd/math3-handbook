---
title: Điểm cuối phụ thuộc vào điều khiển thế nào
source: content/C24-control-theory/01-feedback/03-fbck-endpoint.md
source_hash: "59140e7d"
translator: agent
reviewed_by: ""
---

Với $x' = u x$ và $x(0) = \xi$, điểm cuối là $x(T) = \xi e^{\int_0^T u}$. Nếu hai điều khiển khác nhau một lượng $1$ trên một khoảng độ dài $\varepsilon$ và trùng nhau ở những chỗ khác, thì các điểm cuối của chúng khác nhau nhiều nhất là theo thừa số $e^{\varepsilon}$. Vậy điểm cuối phụ thuộc vào khoảng cách tích phân $\varepsilon$ của các điều khiển, chứ không phụ thuộc vào khoảng cách lớn nhất $1$ của chúng, ít nhất là khi có một cận chung. @fig:fbck-needle vẽ điều này cho một hệ khác. Điểm cuối phụ thuộc vào điểm xuất phát và vào điều khiển thế nào, và khi nào nó có đạo hàm?

::: figure fig:fbck-needle {fig=c24-fbck-needle width=0.9}
Hệ $x' = -x + u$ từ $x(0) = 1$. (a) Điều khiển $\bar u = 0$ và một điều khiển $u_\varepsilon$ bằng $1$ trên $(0.7, 1]$ và bằng $0$ ở những chỗ khác. (b) Hai nghiệm. Các điều khiển cách nhau $1$ trên khoảng ngắn, và các nghiệm kết thúc cách nhau $0.035$ tại $T = 3$.
:::

## Bất đẳng thức Grönwall với một thừa số khả tích

::: lemma lem:fbck-gronwall (Bất đẳng thức Grönwall với một thừa số khả tích) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $T \ge 0$, cho $z \ge 0$ liên tục trên $[0, T]$, cho $\beta \ge 0$ khả tích trên $[0, T]$, và cho $\alpha \ge 0$ là một số. Nếu
$$ z(t) \le \alpha + \int_0^t \beta(s) z(s) \, ds \qquad \text{với mọi } t \in [0, T] , $$
thì $z(t) \le \alpha \exp \int_0^t \beta$ với mọi $t \in [0, T]$.
:::

::: proof
Với $T = 0$, khẳng định chính là giả thiết. Cho $T > 0$, $w(t) = \alpha + \int_0^t \beta z$ và $b(t) = \int_0^t \beta$. Theo @thm:ldiff-ftc, $w$ liên tục tuyệt đối với $w' = \beta z \le \beta w$ hầu khắp nơi, vì $z \le w$. Hàm $e^{-b}$ liên tục tuyệt đối, vì $|e^{-b(t)} - e^{-b(t')}| \le |b(t) - b(t')|$, và đạo hàm của nó là $-\beta e^{-b}$ hầu khắp nơi. Vậy $v = w e^{-b}$ liên tục tuyệt đối với $v' = (w' - \beta w) e^{-b} \le 0$ hầu khắp nơi. Theo phần 2 của @thm:ldiff-ftc, $v(t) \le v(0) = \alpha$. Do đó $z \le w \le \alpha e^{b}$.
:::

Bổ đề này mở rộng [[gronwall-inequality|bất đẳng thức Grönwall]] của @thm:dep-gronwall, vốn dùng các hàm liên tục.

## Tính liên tục theo điều khiển

::: proposition prop:fbck-continuity (Điểm cuối phụ thuộc liên tục vào điều khiển) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x' = f(x, u)$ là một hệ điều khiển với $U = \mathbb{R}^m$, và cho $T > 0$ và $r > 0$. Cho $u$ và $u_k$, với $k \ge 1$, là các ánh xạ đo được $[0, T] \to \mathbb{R}^m$ với $|u| \le r$ và $|u_k| \le r$ hầu khắp nơi, và với $\int_0^T |u_k - u| \to 0$. Cho $x$ là một nghiệm của $x' = f(x, u)$ trên $[0, T]$ với $x(0) = x^0$. Cho $x_k^0 \in X$ với $x_k^0 \to x^0$, và cho $x_k$ là nghiệm cực đại của $x' = f(x, u_k)$ trên $[0, T]$ với $x_k(0) = x_k^0$. Khi đó với mọi $k$ đủ lớn, $x_k$ sống trên toàn bộ $[0, T]$, và $\max_{[0, T]} |x_k - x| \to 0$.
:::

::: proof
Cho $K = x([0, T])$. Lấy $\rho$, $K_\rho$ và $L$ như trong Bước 1 của chứng minh @thm:fbck-caratheodory, với tập $K$ này và số $r$ này, và cho $M_0$ là giá trị lớn nhất của $|f|$ trên $K \times \overline{B}(0, r)$.

Trước hết, $\delta_k = \int_0^T |f(x(s), u_k(s)) - f(x(s), u(s))| \, ds \to 0$. Thật vậy, cho $\varepsilon > 0$. Hàm $f$ liên tục đều trên tập compact $K \times \overline{B}(0, r)$, nên có một $\eta > 0$ với $|f(y, v) - f(y, w)| \le \varepsilon$ với $y \in K$, $|v|, |w| \le r$ và $|v - w| < \eta$. Tập $E_k$ nơi $|u_k - u| \ge \eta$ có độ đo không quá $\frac1\eta \int_0^T |u_k - u|$. Hầu khắp nơi, hàm dưới dấu tích phân của $\delta_k$ không quá $\varepsilon$ ngoài $E_k$ và không quá $2 M_0$ trên $E_k$. Vậy
$$ \delta_k \le \varepsilon T + \frac{2 M_0}{\eta} \int_0^T |u_k - u| , $$
và $\delta_k < \varepsilon (T + 1)$ với $k$ lớn.

Cho $J_k$ là khoảng của $x_k$, cho $z_k = |x_k - x|$ trên $J_k$, và cho $k$ lớn đến mức $z_k(0) < \rho$. Cho $\tau_k$ là cận trên đúng của các $t \in J_k$ với $z_k \le \rho$ trên $[0, t]$, tức là thời điểm đầu tiên nghiệm rời khỏi ống. Với $t \in J_k$ và $t < \tau_k$, @eq:fbck-integral-form và @eq:fbck-lipschitz với $\xi = x(s)$ cho
$$ z_k(t) \le |x_k^0 - x^0| + \delta_k + \int_0^t L z_k(s) \, ds . $$
Theo @lem:fbck-gronwall, $z_k(t) \le \varepsilon_k = (|x_k^0 - x^0| + \delta_k) e^{L T}$. Cho $k$ lớn đến mức $\varepsilon_k < \rho / 2$.

Trước hết giả sử $\tau_k \in J_k$. Khi đó $z_k(\tau_k) \le \varepsilon_k < \rho$ do tính liên tục. Nếu $\tau_k < T$, thì $J_k$ chứa các thời điểm sau $\tau_k$, vì $J_k$ mở tương đối trong $[0, T]$, và $z_k < \rho$ tại các thời điểm đó gần $\tau_k$. Điều này trái với cách chọn $\tau_k$, nên $\tau_k = T$. Tiếp theo giả sử $\tau_k \notin J_k$. Khi đó $\tau_k = \sup J_k$, và $x_k(t)$ ở lại trong tập compact $K_\rho$ với mọi $t < \tau_k$, trái với phần 3 của @thm:fbck-caratheodory. Vậy $J_k = [0, T]$, và $z_k \le \varepsilon_k$ trên $[0, T]$, với $\varepsilon_k \to 0$.
:::

Trong @fig:fbck-needle, $\bar u$ và $u_\varepsilon$ có khoảng cách tích phân $\varepsilon = 0.3$. Công thức biến thiên hằng số cho $x_\varepsilon(3) - \bar x(3) = \int_{0.7}^{1} e^{-(3 - s)} \, ds = e^{-3} (e - e^{0.7}) = 0.0351$. Với một xung kim trên $(1 - \varepsilon, 1]$, hiệu này xấp xỉ $\varepsilon e^{-2}$ khi $\varepsilon \to 0$.

Cận chung $r$ là cần thiết. Lấy $f(x, u) = u^2$, $x^0 = 0$, $u = 0$, và $u_k = k$ trên $[0, k^{-2}]$ và bằng $0$ sau đó, với $k^{-2} \le T$. Khi đó $\int_0^T |u_k| = 1/k \to 0$, nhưng $x_k(T) = \int_0^T u_k^2 = 1$ với mọi $k$, trong khi $x(T) = 0$.

## Đạo hàm theo điểm xuất phát

Kết quả tiếp theo cố định $u$ và không cần đạo hàm của $f$ theo $u$. Vì lý do này, Mục 9.3 và 10.6 dùng nó.

::: proposition prop:fbck-start (Điểm cuối như một hàm của điểm xuất phát) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x' = f(x, u)$ là một hệ điều khiển, cho $t_0 < T$, và cho $u$ là một điều khiển chấp nhận được trên $[t_0, T]$. Với $\xi \in X$, cho $x(\cdot\,; \xi)$ là nghiệm cực đại với $x(t_0; \xi) = \xi$, và cho $O$ là tập các $\xi$ mà với chúng nghiệm này sống trên toàn bộ $[t_0, T]$. Khi đó $O$ mở, và $F(\xi) = x(T; \xi)$ là một ánh xạ lớp $C^1$ trên $O$ với
$$ DF(\xi) = \Phi_\xi(T, t_0) , $$
trong đó $\Phi_\xi$ là ma trận nghiệm chính của $A_\xi(t) = D_x f(x(t; \xi), u(t))$. Ánh xạ $\xi \mapsto x(\cdot\,; \xi)$ từ $O$ vào $C([t_0, T]; \mathbb{R}^n)$ cũng thuộc lớp $C^1$, với đạo hàm $\eta \mapsto \Phi_\xi(\cdot, t_0) \eta$.
:::

Như với $f(x(t), u(t))$, hàm $A_\xi$ đo được và bị chặn hầu khắp nơi, nên $\Phi_\xi$ tồn tại theo @prop:fbck-linear. Phương trình $h' = A_\xi(t) h$ là [[variational-equation|phương trình biến phân]] dọc theo $x(\cdot\,; \xi)$.

::: proof
Cố định $\bar \xi \in O$ với nghiệm $\bar x$. Cho $K = \bar x([t_0, T])$ và $r \ge \operatorname{ess\,sup} |u|$, và lấy $\rho$, $K_\rho$ và $L$ như trong Bước 1 của chứng minh @thm:fbck-caratheodory trên $[t_0, T]$. Cho $Y = C([t_0, T]; \mathbb{R}^n)$ với chuẩn max. Tập $W$ các $(\xi, y) \in \mathbb{R}^n \times Y$ với $\lVert y - \bar x \rVert < \rho$ là tập mở, và $y(t) \in K_\rho$ khi $(\xi, y) \in W$. Trên $W$, đặt
$$ G(\xi, y)(t) = y(t) - \xi - \int_{t_0}^t f(y(s), u(s)) \, ds . $$

*Các không điểm.* Với $(\xi, y) \in W$, $G(\xi, y) = 0$ khi và chỉ khi $y$ thỏa @eq:fbck-integral-form trên $[t_0, T]$ với $y(t_0) = \xi$. Khi đó $\xi \in K_\rho \subseteq X$, và $y = x(\cdot\,; \xi)$ theo phần 1 của @thm:fbck-caratheodory.

*$G$ thuộc lớp $C^1$.* Cho $N(y) = \int_{t_0}^{\cdot} f(y(s), u(s)) \, ds$ và $D N(y) h = \int_{t_0}^{\cdot} D_x f(y(s), u(s)) h(s) \, ds$. Cho $\varepsilon > 0$. Hàm $D_x f$ liên tục đều trên $K_\rho \times \overline{B}(0, r)$, nên có một $\delta > 0$ với $\lVert D_x f(y_1, v) - D_x f(y_2, v) \rVert \le \varepsilon$ với $y_1, y_2 \in K_\rho$, $|y_1 - y_2| \le \delta$ và $|v| \le r$. Cho $(\xi, y)$ và $(\xi, y + h)$ nằm trong $W$, với $\lVert h \rVert \le \delta$. Với mỗi $s$, đoạn thẳng từ $y(s)$ tới $y(s) + h(s)$ nằm trong hình cầu lồi $B(\bar x(s), \rho)$. Vậy @eq:bder-mean-value với toán tử $D_x f(y(s), u(s))$ cho, với hầu hết $s$,
$$ |f(y + h, u) - f(y, u) - D_x f(y, u) h| (s) \le \varepsilon |h(s)| . $$
Lấy tích phân ta được $\lVert N(y + h) - N(y) - D N(y) h \rVert \le (T - t_0) \varepsilon \lVert h \rVert$, nên ánh xạ tuyến tính bị chặn $D N(y)$ là đạo hàm của $N$. Ngoài ra $\lVert D N(y + h) - D N(y) \rVert \le (T - t_0) \varepsilon$, nên $N$ thuộc lớp $C^1$ (@def:bder-c1). Với hàm hằng $\iota \xi$, $G(\xi, y) = y - \iota \xi - N(y)$ thuộc lớp $C^1$ trên $W$.

*Đạo hàm riêng theo $y$ khả nghịch.* Cho $\bar A(s) = D_x f(\bar x(s), u(s))$ và $\bar \Phi = \Phi_{\bar \xi}$. Khi đó $D_2 G(\bar \xi, \bar x) h = h - \int_{t_0}^{\cdot} \bar A h$. Cho $g \in Y$. Khi đó $h \in Y$ thỏa $h - \int_{t_0}^{\cdot} \bar A h = g$ khi và chỉ khi $k = h - g$ thỏa $k = \int_{t_0}^{\cdot} (\bar A k + \bar A g)$, tức là $k' = \bar A k + \bar A g$ với $k(t_0) = 0$. Theo @prop:fbck-linear có đúng một $k$ như vậy, cụ thể là $k(t) = \int_{t_0}^t \bar \Phi(t, s) \bar A(s) g(s) \, ds$. Vậy $D_2 G(\bar \xi, \bar x)$ là một song ánh của $Y$. Nghịch đảo $g \mapsto g + k$ của nó bị chặn, vì $\lVert k \rVert \le (T - t_0) C L \lVert g \rVert$ với $C = \max \lVert \bar \Phi \rVert$ trên $[t_0, T]^2$.

*Hàm ẩn.* @thm:bder-implicit-function tại $(\bar \xi, \bar x)$ cho các tập mở $U_0 \ni \bar \xi$ và $W_0 \ni (\bar \xi, \bar x)$ và một ánh xạ $g : U_0 \to Y$ thuộc lớp $C^1$ với $g(\bar \xi) = \bar x$. Vì $g$ liên tục, sau khi thu nhỏ $U_0$ ta có $(\xi, g(\xi)) \in W_0$, và do đó $G(\xi, g(\xi)) = 0$, với $\xi \in U_0$. Theo bước về các không điểm, $g(\xi) = x(\cdot\,; \xi)$ và $U_0 \subseteq O$. Vậy $O$ mở, và $\xi \mapsto x(\cdot\,; \xi)$ cùng giá trị $F$ của nó tại $T$ thuộc lớp $C^1$ gần $\bar \xi$. Theo @eq:bder-implicit-derivative, $h = D g(\bar \xi) \eta$ thỏa $h - \int_{t_0}^{\cdot} \bar A h = \iota \eta$. Vậy $h' = \bar A h$ và $h(t_0) = \eta$, và $h = \bar \Phi(\cdot, t_0) \eta$.
:::

## Ánh xạ điểm cuối

Bây giờ điều khiển cũng thay đổi. Ta cần một đạo hàm của $f$ theo $u$, và các điều khiển trong $L^\infty(0, T; \mathbb{R}^m)$ với chuẩn $\lVert v \rVert_\infty = \operatorname{ess\,sup} |v|$. Một phần tử của [[lp-space|không gian]] này là một lớp các hàm, và mọi hàm của lớp đó có cùng các nghiệm.

::: theorem thm:fbck-variational (Ánh xạ điểm cuối) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x' = f(x, u)$ là một hệ điều khiển với $U = \mathbb{R}^m$ và với $f$ thuộc lớp $C^1$ trên $X \times \mathbb{R}^m$, và cho $T > 0$. Với $\xi \in X$ và $u \in L^\infty(0, T; \mathbb{R}^m)$, cho $x(\cdot\,; \xi, u)$ là nghiệm cực đại với $x(0) = \xi$. Cho $\Omega$ là tập các cặp $(\xi, u)$ mà với chúng nghiệm này sống trên toàn bộ $[0, T]$. Khi đó $\Omega$ mở trong $\mathbb{R}^n \times L^\infty(0, T; \mathbb{R}^m)$, và **ánh xạ điểm cuối** $E_T(\xi, u) = x(T; \xi, u)$ thuộc lớp $C^1$ trên $\Omega$. Đạo hàm của nó là
$$ D E_T(\xi, u)(\eta, v) = \Phi(T, 0) \eta + \int_0^T \Phi(T, s) B(s) v(s) \, ds , $$ {#eq:fbck-endpoint-derivative}
trong đó $x = x(\cdot\,; \xi, u)$, $A(s) = D_x f(x(s), u(s))$, $B(s) = D_u f(x(s), u(s))$, và $\Phi$ là ma trận nghiệm chính của $A$.
:::

Chứng minh đi theo chứng minh của @prop:fbck-start, với điều khiển là một biến thứ hai. Bước 1 cố định một nghiệm và một ống quanh nó. Bước 2 chỉ ra rằng ánh xạ hợp $(u, y) \mapsto f(y(\cdot), u(\cdot))$ thuộc lớp $C^1$ vào $L^\infty$, nhờ tính liên tục đều của $Df$ trên một tập compact. Bước 3 lấy nghịch đảo của đạo hàm riêng theo $y$ như trước. Bước 4 áp dụng định lý hàm ẩn và giải phương trình tuyến tính cho đạo hàm.

::: proof
*Bước 1.* Cố định $(\bar \xi, \bar u) \in \Omega$ với nghiệm $\bar x$. Cho $K = \bar x([0, T])$ và $r = \lVert \bar u \rVert_\infty + 1$, lấy $\rho$ và $K_\rho$ như trước, và cho $Q = K_\rho \times \overline{B}(0, r)$, một tập compact. Cho $Y = C([0, T]; \mathbb{R}^n)$ và $L^\infty_k = L^\infty(0, T; \mathbb{R}^k)$. Tập $W$ các $(\xi, u, y) \in \mathbb{R}^n \times L^\infty_m \times Y$ với $\lVert u - \bar u \rVert_\infty < 1$ và $\lVert y - \bar x \rVert < \rho$ là tập mở. Với $(\xi, u, y) \in W$, $(y(s), u(s)) \in Q$ với hầu hết $s$.

*Bước 2.* Với $(\xi, u, y) \in W$, cho $\mathcal{N}(u, y) = f(y(\cdot), u(\cdot))$. Hàm này đo được, bị chặn hầu khắp nơi bởi $\max_Q |f|$, và chỉ thay đổi trên một tập có độ đo không khi $u$ thay đổi như vậy, nên $\mathcal{N}(u, y) \in L^\infty_n$. Đặt $D \mathcal{N}(u, y)(v, h) = D_x f(y, u) h + D_u f(y, u) v$, lấy tại từng $s$. Trên $\mathbb{R}^{n + m}$ ta dùng chuẩn $|y| + |v|$. Cho $\varepsilon > 0$. Nhờ tính liên tục đều của $D f$ trên $Q$, có một $\delta > 0$ với $\lVert D f(p) - D f(p') \rVert \le \varepsilon$ với $p, p' \in Q$ và $|p - p'| \le \delta$. Cho $(\xi, u + v, y + h)$ cũng nằm trong $W$, với $\lVert v \rVert_\infty + \lVert h \rVert \le \delta$. Với hầu hết mọi $s$, đoạn thẳng từ $(y, u)(s)$ tới $(y + h, u + v)(s)$ nằm trong tập lồi $B(\bar x(s), \rho) \times \overline{B}(0, r) \subseteq Q$. Vậy @eq:bder-mean-value cho
$$ \lVert \mathcal{N}(u + v, y + h) - \mathcal{N}(u, y) - D \mathcal{N}(u, y)(v, h) \rVert_\infty \le \varepsilon ( \lVert v \rVert_\infty + \lVert h \rVert ) . $$
Ánh xạ $D \mathcal{N}(u, y)$ tuyến tính và bị chặn từ $L^\infty_m \times Y$ vào $L^\infty_n$, và khoảng cách của nó tới $D \mathcal{N}(u + v, y + h)$ không quá $\varepsilon$. Vậy $\mathcal{N}$ thuộc lớp $C^1$. Ánh xạ $(\mathcal{J} g)(t) = \int_0^t g$ tuyến tính từ $L^\infty_n$ vào $Y$, với chuẩn không quá $T$. Theo @thm:bder-chain-rule,
$$ G(\xi, u, y) = y - \iota \xi - \mathcal{J} \mathcal{N}(u, y) $$
thuộc lớp $C^1$ trên $W$, và $G(\bar \xi, \bar u, \bar x) = 0$.

*Bước 3.* Với $\bar A(s) = D_x f(\bar x(s), \bar u(s))$, đạo hàm riêng của $G$ theo $y$ là $h \mapsto h - \mathcal{J}(\bar A h)$. Như trong chứng minh của @prop:fbck-start, nó là một song ánh của $Y$ có nghịch đảo bị chặn.

*Bước 4.* @thm:bder-implicit-function, với không gian Banach $\mathbb{R}^n \times L^\infty_m$ cho biến thứ nhất, cho một tập mở $U_0 \ni (\bar \xi, \bar u)$ và một ánh xạ $g : U_0 \to Y$ thuộc lớp $C^1$. Sau khi thu nhỏ $U_0$, ta có $G(\xi, u, g(\xi, u)) = 0$ với $(\xi, u) \in U_0$. Khi đó $y = g(\xi, u)$ thỏa @eq:fbck-integral-form với các giá trị trong $K_\rho \subseteq X$. Vậy $\xi = y(0) \in X$, $y = x(\cdot\,; \xi, u)$ theo tính duy nhất, và $U_0 \subseteq \Omega$. Vậy $\Omega$ mở, và $E_T$, giá trị của $g$ tại $T$, thuộc lớp $C^1$ gần $(\bar \xi, \bar u)$. Theo @eq:bder-implicit-derivative, $h = D g(\bar \xi, \bar u)(\eta, v)$ thỏa $h - \mathcal{J}(\bar A h) = \iota \eta + \mathcal{J}(\bar B v)$, với $\bar B(s) = D_u f(\bar x(s), \bar u(s))$. Vậy $h' = \bar A h + \bar B v$ hầu khắp nơi và $h(0) = \eta$, và @eq:fbck-variation tại $t = T$ cho @eq:fbck-endpoint-derivative.
:::

Ta lấy $L^\infty$ chứ không lấy $L^2$: với $u \in L^2$, hàm $f(x, u(\cdot))$ không nhất thiết khả tích, chẳng hạn với $f(x, u) = u^4$ và $u(t) = t^{-1/3}$ trên $(0, T]$.

## Ví dụ

Với $x' = u x$, mỗi nghiệm $x(t) = \xi e^{\int_0^t u}$ sống trên $[0, T]$, nên $\Omega = \mathbb{R} \times L^\infty(0, T)$ và $E_T(\xi, u) = \xi e^{\int_0^T u}$. Ở đây $A = u$, $B = x$ và $\Phi(T, s) = e^{\int_s^T u}$, nên @eq:fbck-endpoint-derivative cho
$$ \begin{aligned} D E_T(\xi, u)(\eta, v) &= e^{\int_0^T u} \eta + \int_0^T e^{\int_s^T u} \, \xi e^{\int_0^s u} \, v(s) \, ds \\ &= e^{\int_0^T u} ( \eta + \xi \int_0^T v ) . \end{aligned} $$
Đạo hàm của $\varepsilon \mapsto (\xi + \varepsilon \eta) e^{\int_0^T (u + \varepsilon v)}$ tại $\varepsilon = 0$ cho cùng kết quả.

Khi không có đạo hàm theo $u$, ánh xạ điểm cuối có thể không khả vi. Với $x' = |u|$ và $x(0) = 0$, ta có $E_T(0, u) = \int_0^T |u|$. Cho $v \ne 0$ trong $L^\infty(0, T)$, nên $c = \int_0^T |v| > 0$, và $E_T(0, \varepsilon v) = |\varepsilon| c$. Một đạo hàm $\ell$ tại $u = 0$ sẽ cần $\ell(v) = c$ khi xét $\varepsilon > 0$ và $\ell(v) = -c$ khi xét $\varepsilon < 0$. @prop:fbck-start vẫn áp dụng được, với $D_x f = 0$ và $DF = 1$.

::: check chk:fbck-endpoint
1. Với $x' = -x + u$ và $x(0) = 0$, viết $E_T(0, u)$ và $D E_T(0, u)(0, v)$.
2. Trong @lem:fbck-gronwall, cho $\alpha = 0$. Từ đó suy ra gì về $z$?
3. Với $x' = u^2 x$ và $x(0) = 1$, cho $u_k = 1$ trên $[0, 1/k]$ và $u_k = 0$ sau đó. $x_k(T)$ có hội tụ không, và hội tụ tới đâu?
:::
