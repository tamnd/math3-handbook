---
title: "Lời giải"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/solutions.md
source_hash: "0fd3307b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mhgs-opening

1. Ánh xạ $(x, y) \mapsto (x, u)$ với $u = y - x^2$ là một song ánh trên $\mathbb{R}^2$ với định thức Jacobi bằng $1$. Mật độ của $(x, u)$ là $(2\pi)^{-1} e^{-x^2/2 - u^2/2}$, nên $x$ và $u$ là các biến chuẩn tắc độc lập. Khi đó $y = x^2 + u$, và $\operatorname{Var} y = \operatorname{Var}(x^2) + \operatorname{Var} u = (3 - 1) + 1 = 3$, vì $\mathbb{E} x^4 = 3$.
2. Không. $\pi(0, 1)/\pi(0, 0) = e^{-1/2} < 1$, nên đề xuất được chấp nhận với xác suất $e^{-1/2}$. Với $(2, 0)$, số mũ là $-2 - 16/2 = -10$, nên xác suất là $e^{-10}$.
3. Nó chấp nhận $0.0018$ số đề xuất của nó, nên nó đã di chuyển khoảng $0.0018 \cdot 10^5 = 180$ lần.
:::

::: answer chk:mhgs-kernel

1. Ở những nơi $\pi(x) q(x, y) > 0$, các thừa số $q(y, x) = q(x, y)$ triệt tiêu nhau trong @eq:mhgs-alpha. Ở những nơi $q(x, y) = 0$, quy ước cho $\alpha = 1$, nhưng đề xuất không bao giờ đi tới các $y$ này, nên giá trị đó không đóng vai trò gì trong @eq:mhgs-kernel.
2. Nếu $q(x, y) > 0$, thì $\alpha(x, y) = \min(1, 0) = 0$. Xích không bao giờ chấp nhận một $y$ như vậy, nên từ một điểm có mật độ dương, nó ở lại trong $\{\pi > 0\}$.
3. Trên tập $\{\pi(x) = 0\}$, cả hai vế của @eq:mhgs-min đều bằng $0$, và số hạng $r(x) \pi(x)$ bằng $0$. Vậy tập này không thêm gì vào vế nào của đẳng thức khả nghịch. Xích có thể làm bất cứ điều gì ở đó, vì $\pi$ không cho tập này khối lượng nào.
:::

::: answer chk:mhgs-proposals

1. Với $|y| \le 1$, $\alpha(0, y) = \min(1, e^{-y^2/2}) = e^{-y^2/2}$. Với $|y| > 1$, mật độ đề xuất bằng $0$, và giá trị đó không ảnh hưởng gì.
2. Hình cầu $B(0, \rho_0)$ phải chứa $K$, nên $\rho_0 > 3$. Khi đó $m$ là số nguyên nhỏ nhất với $m > 4 \rho_0$. Với $3 < \rho_0 < 13/4$, điều này cho $m = 13$.
3. Với $\beta = 1$, $w(x) = x$. Từ $x$, một đề xuất $y$ được chấp nhận với xác suất $\min(1, y/x)$. Vậy $1 - r(x) = \int_0^\infty \min(1, y/x) e^{-y} \, dy \le 1/x$, vì kỳ vọng của $y$ bằng $1$. Từ một $x$ lớn, xích di chuyển với xác suất không quá $1/x$ ở mỗi bước.
:::

::: answer chk:mhgs-gibbs

1. Với $0 < y < 1$, $\pi(x, y)$ là hằng số theo $x$ trên $(y, 1)$ và bằng $0$ ở những nơi khác. Vậy khi biết $y$, $x$ có phân phối đều trên $(y, 1)$.
2. Không: @def:mhgs-random-scan đòi hỏi $p_2 > 0$. Hạch là $K_1$, hạch này không bao giờ thay đổi $y$. Nó giữ $\pi$ bất biến, nhưng từ một điểm xuất phát cố định, phân phối của $y$ vẫn là một khối lượng điểm, nên nó không hội tụ tới $\pi$.
3. Một. Với $\rho = 0$, một lượt quét đặt $x' = \xi_1$ và $y' = \xi_2$, độc lập với điểm xuất phát. Sau một lượt quét, trạng thái có đúng phân phối $\pi$.
:::

::: answer chk:mhgs-data-augmentation

1. $(1 + \rho^2)/(1 - \rho^2) = (5/4)/(3/4) = 5/3$.
2. Cho $\pi_X$ đối xứng với phương sai $1$, và $\varphi(x) = x$. Khi đó $\langle \varphi, P\varphi \rangle_{\pi_X} = \mathbb{E}[X_0 \cdot (-X_0)] = -1 < 0$. Định lý cho $\ge 0$ với mọi hạch bổ sung dữ liệu, nên xích này không phải là một xích bổ sung dữ liệu.
3. Ở đây $\pi(x \mid y) = \pi_X(x)$ với hầu mọi $y$. Vậy $P(x, dx') = \pi_X(x') \, \lambda_X(dx')$, và xích rút các điểm độc lập cùng phân phối từ $\pi_X$.
:::

::: answer chk:mhgs-slice

1. Mức $U$ đều trên $(0, 1)$, và $S(U) = (0, 1)$. Vậy $X'$ đều trên $(0, 1)$, độc lập với $x$: xích thực hiện các lần rút độc lập cùng phân phối từ $\pi$.
2. $e^{-z^2/2} > u$ nghĩa là $z^2 < -2 \log u$. Vậy $S(u) = (-\sqrt{-2 \log u}, \sqrt{-2 \log u})$.
3. Với một mức $u$ cố định, mỗi bước rút từ phân phối đều trên $S(u)$. Xích đó có phân phối đều trên $S(u)$ làm phân phối bất biến, chứ không phải $\pi$. Chứng minh của @prop:mhgs-slice-invariant cần mức được rút từ phân phối có điều kiện của nó khi biết $x$ ở mỗi bước.
:::

::: answer chk:mhgs-peskun

1. Hai bất đẳng thức cho $P(x, y) = Q(x, y)$ với $x \ne y$. Mỗi hàng có tổng bằng $1$, nên $P(x, x) = 1 - \sum_{y \ne x} P(x, y) = Q(x, x)$.
2. Nếu $Q = I$ tối giản, thì $E$ chỉ có một điểm. Mọi hạch $P$ đều có $P \succeq I$, vì $I$ bằng $0$ ngoài đường chéo. Định lý Peskun cần $Q$ tối giản, nên nó không nói gì ở đây. Với một hàm $f$ không hằng, trung bình dọc theo $Q$ là $f(X_0)$, và $n$ nhân với phương sai của nó tiến tới $\infty$.
3. $\pi(0) P_M(0, 2) = \frac16 \cdot \frac12 = \frac1{12}$ và $\pi(2) P_M(2, 0) = \frac12 \cdot \frac16 = \frac1{12}$.
:::

::: answer chk:mhgs-scaling

1. Theo @eq:mhgs-acceptance-limit, $a_d(\ell) = \mathbb{E}[2\Phi(-\frac{\ell}{2}\sqrt{R/d})]$, và hàm dưới dấu kỳ vọng nằm trong $[0, 1]$. Vì $R > 0$ hầu chắc chắn, hàm này tiến tới $2\Phi(0) = 1$ khi $\ell \to 0$ và tới $0$ khi $\ell \to \infty$. Định lý hội tụ bị trội cho hai giới hạn.
2. Bước nên tăng. Theo bảng, $0.62$ trong số chiều $1000$ ứng với $\ell \approx 1$, và giá trị tốt nhất là $\ell = 2.38$. Vậy bước nên tăng với thừa số khoảng $2.4$.
:::

::: answer chk:mhgs-next

1. Mật độ đề xuất dương trên $(0, \infty)$, nên $P(x, A) > 0$ với mọi $x$ và mọi $A$ có $\pi(A) > 0$. Khi đó $P$ là $\pi$-tối giản. Nó không tuần hoàn: trong một chu kỳ tuần hoàn $E_1, \ldots, E_d$ với $d \ge 2$, một điểm $x \in E_1$ sẽ có $P(x, E_1) = 0$, nhưng $\pi(E_1) > 0$. Định lý của Tierney cùng với @thm:gssc-orey cho sự hội tụ theo biến phân toàn phần. Kết quả này không cho tốc độ nào. Những lần ở lâu ở đuôi làm cho sự hội tụ chậm và phương sai của các trung bình lớn.
:::

## Bài tập

::: solution exr:mhgs-symmetric-alpha
Ở những nơi $\pi(x) q(x, y) > 0$, các thừa số $q(y, x) = q(x, y)$ triệt tiêu nhau, và $\alpha(x, y) = \min(1, \pi(y)/\pi(x))$. Nếu cũng có $\pi(y) > 0$, thì $\pi(y) q(y, x) > 0$, và $\alpha(y, x) = \min(1, \pi(x)/\pi(y))$. Một trong hai tỉ số $\pi(y)/\pi(x)$ và $\pi(x)/\pi(y)$ không nhỏ hơn $1$, nên một trong hai giá trị bằng $1$.

Với phân phối hình học, $\pi(x + 1)/\pi(x) = \theta < 1$ với $x \ge 0$. Với $x \ge 1$, bước đi lên được chấp nhận với xác suất $\theta$ và bước đi xuống luôn được chấp nhận:
$$ P(x, x + 1) = \frac{\theta}{2} , \qquad P(x, x - 1) = \frac12 , \qquad P(x, x) = \frac{1 - \theta}{2} . $$
Tại $x = 0$, đề xuất $-1$ có $\pi(-1) = 0$, nên $\alpha(0, -1) = 0$. Do đó $P(0, 1) = \theta/2$ và $P(0, 0) = 1 - \theta/2$. Để kiểm tra, $\pi(x) \theta/2 = (1 - \theta)\theta^{x+1}/2 = \pi(x + 1)/2$ với $x \ge 0$.
:::

::: solution exr:mhgs-three-states
Các tỉ số là $\pi(1)/\pi(0) = 1$, $\pi(2)/\pi(0) = \pi(2)/\pi(1) = 2$ và $\pi(0)/\pi(2) = \pi(1)/\pi(2) = 1/2$. Mỗi đề xuất có xác suất $1/2$, nên
$$ P = \begin{pmatrix} 0 & 1/2 & 1/2 \\ 1/2 & 0 & 1/2 \\ 1/4 & 1/4 & 1/2 \end{pmatrix} . $$
Cân bằng chi tiết: $\pi(0) P(0, 1) = \frac14 \cdot \frac12 = \pi(1) P(1, 0)$, và $\pi(0) P(0, 2) = \frac18 = \frac12 \cdot \frac14 = \pi(2) P(2, 0)$. Cặp $(1, 2)$ giống như cặp $(0, 2)$. Cuối cùng,
$$ P^2(0, 0) = P(0, 1) P(1, 0) + P(0, 2) P(2, 0) = \frac14 + \frac18 = \frac38 . $$
:::

::: solution exr:mhgs-bivariate-conditional
Mật độ của $(X, Y)$ tỉ lệ với $e^{-Q/2}$ với
$$ (1 - \rho^2) \, Q = \frac{x^2}{\sigma_1^2} - \frac{2 \rho x y}{\sigma_1 \sigma_2} + \frac{y^2}{\sigma_2^2} = \Bigl( \frac{x}{\sigma_1} - \frac{\rho y}{\sigma_2} \Bigr)^2 + (1 - \rho^2) \frac{y^2}{\sigma_2^2} . $$
Vậy $Q = (x - \rho \sigma_1 y/\sigma_2)^2 / (\sigma_1^2 (1 - \rho^2)) + y^2/\sigma_2^2$. Với $y$ cố định, mật độ theo $x$ tỉ lệ với $\exp(-(x - \rho \sigma_1 y/\sigma_2)^2/(2 \sigma_1^2 (1 - \rho^2)))$. Đây là phân phối chuẩn đã nêu. Với $\sigma_1 = \sigma_2 = 1$, kỳ vọng là $\rho y$ và phương sai là $1 - \rho^2$, tức là bước cập nhật thứ nhất của @eq:mhgs-gibbs-normal. Bước thứ hai suy ra theo tính đối xứng.
:::

::: solution exr:mhgs-independence-rejection
Ở đây $w(x) = 2x$, và theo @eq:mhgs-independence-alpha, $\alpha(x, y) = \min(1, y/x)$. Vậy
$$ 1 - r(x) = \int_0^x \frac{y}{x} \, dy + \int_x^1 dy = \frac{x}{2} + 1 - x , \qquad r(x) = \frac{x}{2} . $$
Trọng số thỏa mãn $w \le 2$, và $\sup w = 2$, nên $M = 2$. Theo @exr:gssc-independence-doeblin và @thm:gssc-doeblin, $d_{TV}(\mu P^n, \pi) \le (1 - 1/2)^n = 2^{-n}$ với mọi phân phối xuất phát $\mu$.
:::

::: solution exr:mhgs-barker
Cho $a = \pi(x) q(x, y)$ và $b = \pi(y) q(y, x)$. Nếu $a + b > 0$, thì $\pi(x) q(x, y) a_B(x, y) = ab/(a + b)$, một biểu thức đối xứng theo $x$ và $y$. Nếu $a + b = 0$, cả hai vế đều bằng $0$. Ngoài ra $0 \le a_B \le 1$, nên $P_{a_B}$ khả nghịch theo nhận xét sau @thm:mhgs-detailed-balance.

Cho $a > 0$ và $t = b/a$. Khi đó $a_B = t/(1 + t)$ và $\alpha = \min(1, t)$. Nếu $t \le 1$, thì $1 \le 1 + t \le 2$ cho $t/2 \le a_B \le t$. Nếu $t > 1$, thì $1/2 < a_B < 1$. Trong cả hai trường hợp, $\alpha/2 \le a_B \le \alpha$.

Trên một tập hữu hạn, cho $P$ tối giản. Khi đó phân phối bất biến $\pi$ của nó dương trên $E$. Với $x \ne y$, ta được $P_{a_B}(x, y) \ge P(x, y)/2$, nên $P_{a_B}$ có cùng các phần tử dương ngoài đường chéo và là tối giản. Theo @prop:mhgs-metropolis-optimal, $P \succeq P_{a_B}$, và @thm:mhgs-peskun cho $\sigma^2(f, P) \le \sigma^2(f, P_{a_B})$.
:::

::: solution exr:mhgs-scan-not-reversible
Các phân phối có điều kiện là như nhau cho cả hai tọa độ. Khi tọa độ kia bằng $0$, tọa độ này bằng $0$ với xác suất $(1/2)/(1/2 + 1/6) = 3/4$. Khi tọa độ kia bằng $1$, tọa độ này bằng $0$ hoặc $1$, mỗi giá trị với xác suất $1/2$. Một lượt quét từ $x$ rút $a$ khi biết $x_2$ rồi rút $b$ khi biết $a$, nên $K(x, (a, b)) = \pi_1(a \mid x_2) \pi_2(b \mid a)$. Các hàng chỉ phụ thuộc vào $x_2$. Theo thứ tự $(0, 0), (0, 1), (1, 0), (1, 1)$, chúng là
$$ x_2 = 0 : \ \Bigl( \frac{9}{16}, \frac{3}{16}, \frac18, \frac18 \Bigr) , \qquad x_2 = 1 : \ \Bigl( \frac38, \frac18, \frac14, \frac14 \Bigr) . $$
Phân phối của $x_2$ dưới $\pi$ là $(2/3, 1/3)$. Vậy $\pi K = \frac23 (\frac{9}{16}, \frac{3}{16}, \frac18, \frac18) + \frac13 (\frac38, \frac18, \frac14, \frac14) = (\frac12, \frac16, \frac16, \frac16) = \pi$.

Nhưng $\pi(0, 1) K((0, 1), (1, 0)) = \frac16 \cdot \frac14 = \frac{1}{24}$, trong khi $\pi(1, 0) K((1, 0), (0, 1)) = \frac16 \cdot \frac{3}{16} = \frac{1}{32}$. Vậy $K$ không khả nghịch.
:::

::: solution exr:mhgs-palindrome
*Gợi ý.* Với $\varphi = \mathbf{1}_A$ và $\psi = \mathbf{1}_B$, ta có $\langle \varphi, R\psi \rangle_\pi = \int_A R(x, B) \, \pi(dx)$. Vậy đẳng thức cho các hàm chỉ thị chính là tính khả nghịch. Theo tính tuyến tính, nó mở rộng cho các hàm đơn giản. Mỗi hàm đo được bị chặn là giới hạn đều của các hàm đơn giản, và $|\langle \varphi, R\psi \rangle_\pi| \le \|\varphi\|_\infty \|\psi\|_\infty$. Vậy đẳng thức mở rộng cho mọi hàm đo được bị chặn.

*Tích đối xứng gương.* Cho $S = R_1 \cdots R_m R_m \cdots R_1$. Mỗi $R_i$ ánh xạ các hàm đo được bị chặn thành các hàm đo được bị chặn. Chuyển lần lượt từng thừa số trong $2m$ thừa số của $S$ sang vế trái, bắt đầu từ bên trái:
$$ \langle \varphi, R_1 R_2 \cdots R_1 \psi \rangle_\pi = \langle R_1 \varphi, R_2 \cdots R_1 \psi \rangle_\pi = \langle R_2 R_1 \varphi, R_3 \cdots R_1 \psi \rangle_\pi = \cdots . $$
Cuối cùng, vế trái mang $R_1 R_2 \cdots R_m R_m \cdots R_1$ theo thứ tự này, tức là lại là $S$. Vậy $\langle \varphi, S\psi \rangle_\pi = \langle S\varphi, \psi \rangle_\pi$, và $S$ khả nghịch.

*Trường hợp Gibbs.* Phân phối $K_d(x, \cdot)$ chỉ phụ thuộc vào $x_{-d}$, và $K_d$ không thay đổi $x_{-d}$. Vậy
$$ K_d K_d(x, B) = \int \pi_d(z \mid x_{-d}) \, K_d((x_{-d}, z), B) \, \lambda_d(dz) = K_d(x, B) \int \pi_d(z \mid x_{-d}) \, \lambda_d(dz) = K_d(x, B) . $$
Do đó $K_1 \cdots K_d K_d \cdots K_1 = K_1 \cdots K_{d-1} K_d K_{d-1} \cdots K_1$, một phép quét khả nghịch gồm $2d - 1$ lần cập nhật.
:::

::: solution exr:mhgs-da-mixture
Cho $\phi$ là mật độ chuẩn tắc. Mật độ đồng thời là $\pi(x, y) = \frac12 \phi(x - (2y - 1)\mu)$, và $\pi_X(x) = \frac12 (\phi(x + \mu) + \phi(x - \mu))$. Vì $\phi(x - \mu)/\phi(x + \mu) = e^{2\mu x}$,
$$ \pi(1 \mid x) = \frac{1}{1 + e^{-2\mu x}} , \qquad \pi(0 \mid x) = \frac{1}{1 + e^{2\mu x}} . $$
Theo @eq:mhgs-da-kernel, $P(x, dx') = \bigl( \pi(0 \mid x) \phi(x' + \mu) + \pi(1 \mid x) \phi(x' - \mu) \bigr) dx'$.

Từ $Y = 0$, một lượt quét rút $X \sim \mathcal{N}(-\mu, 1)$ rồi rút $Y' = 1$ với xác suất $\pi(1 \mid X)$. Cho $W = 2\mu X$. Khi đó $W \sim \mathcal{N}(-v/2, v)$ với $v = 4\mu^2$, và $a = \mathbb{E}[(1 + e^{-W})^{-1}]$.

Với $t \le 0$, $(1 + e^{-t})^{-1} = e^t/(1 + e^t)$ nằm giữa $e^t/2$ và $e^t$. Với $t > 0$, nó nằm trong $[1/2, 1]$. Vậy $\frac12 \min(1, e^t) \le (1 + e^{-t})^{-1} \le \min(1, e^t)$. Đẳng thức trong chứng minh của @prop:mhgs-gaussian-acceptance cho $\mathbb{E} \min(1, e^W) = 2\Phi(-\sqrt{v}/2) = 2\Phi(-\mu)$. Lấy kỳ vọng, $\Phi(-\mu) \le a \le 2\Phi(-\mu)$. Với $\mu = 3$, một lượt quét đổi mốt với xác suất không quá $2\Phi(-3) = 0.0027$.
:::

::: solution exr:mhgs-slice-bimodal
(a) Với $f(x) = 1$, mức $U$ nằm trong $(0, 1)$, và $S(U) = (-3, -1) \cup (1, 3)$. Điểm mới đều trên tập có độ dài $4$ này, nên nó nằm trong khoảng kia với xác suất $2/4 = 1/2$.

(b) Cho $x \in (1, 3)$. Khoảng đầu tiên là $(L, L + 1)$ với $L \in (x - 1, x) \subset (0, 3)$. Bước mở rộng dần chỉ dời $L$ sang trái một khoảng $1$ chừng nào $f(L) > u$, tức là chừng nào $L \in (1, 3)$. Từ một $L$ như vậy, giá trị tiếp theo nằm trong $(0, 2)$. Vậy $L$ ở lại trong $(0, 3)$, và tương tự $R$ ở lại trong $(1, 4)$. Bước thu hẹp rút các điểm trong $(L, R) \subset (0, 4)$ và chỉ chấp nhận các điểm có $f > u$, tức là các điểm nằm trong $(1, 3)$. Vậy điểm mới nằm trong $(1, 3)$, và bằng quy nạp, xích không bao giờ rời khỏi đó.

(c) Cho $w = 3$, $m \ge 1$ và $x \in (1, 2)$. Khoảng đầu tiên $(L, L + 3)$ có $L$ đều trên $(x - 3, x)$, và $(x - 3, -1)$ là một phần khác rỗng của $(-3, -1)$. Với một xác suất dương, $L \in (x - 3, -1)$. Khi đó điểm đầu tiên của bước thu hẹp nằm trong $(L, -1)$ với một xác suất dương, và nó được chấp nhận, vì ở đó $f = 1 > u$. Vậy xích chuyển sang $(-3, -1)$ với một xác suất dương.
:::

::: solution exr:mhgs-gibbs-variance
Ở đây $Pg(x) = \mathbb{E}[g(\rho^2 x + \sqrt{1 - \rho^4} \, \zeta)] = \rho^2 x/(1 - \rho^2)$. Vậy $g(x) - Pg(x) = x(1 - \rho^2)/(1 - \rho^2) = x$. Hàm $f(x) = x$ có kỳ vọng $0$ dưới $\pi = \mathcal{N}(0, 1)$, nên $\bar f = f$, và $\pi(g) = 0$. Khi đó $\langle x, g \rangle_\pi = 1/(1 - \rho^2)$ và $\langle x, x \rangle_\pi = 1$, và
$$ \frac{2}{1 - \rho^2} - 1 = \frac{1 + \rho^2}{1 - \rho^2} . $$
:::

::: solution exr:mhgs-two-state-peskun
Một hạch trên $\{0, 1\}$ được xác định bởi $a = P(0, 1)$ và $b = P(1, 0)$ trong $[0, 1]$. Tính khả nghịch tại cặp duy nhất nói rằng $pa = (1 - p)b$, nên $b = pa/(1 - p)$. Vì $p \le 1/2$, ta có $b \le a \le 1$ với mọi $a \in [0, 1]$.

Hạch là tối giản khi và chỉ khi $a > 0$. Khi đó $\bar f = \mathbf{1}_{\{1\}} - (1 - p)$ có $\bar f(0) = -(1 - p)$ và $\bar f(1) = p$. Không gian $L^2_0$ có số chiều $1$, nên $P\bar f = \lambda \bar f$, và vết của $P$ cho $\lambda = 1 - a - b = 1 - a/(1 - p)$. Phương trình Poisson có nghiệm $g = \bar f/(1 - \lambda)$, và $\langle \bar f, \bar f \rangle_\pi = p(1 - p)^2 + (1 - p)p^2 = p(1 - p)$. Theo @lem:mhgs-variance-formula,
$$ \sigma^2(\mathbf{1}_{\{1\}}, P) = p(1 - p) \frac{1 + \lambda}{1 - \lambda} = p(1 - p) \Bigl( \frac{2(1 - p)}{a} - 1 \Bigr) . $$
Biểu thức này giảm theo $a$, nên nó nhỏ nhất khi $a = 1$, và khi đó nó bằng $p(1 - p)(1 - 2p)$. Hạch Metropolis đề xuất trạng thái kia và chấp nhận bước đi từ $0$ với xác suất $\min(1, (1 - p)/p) = 1$, nên nó có $a = 1$. Với $p = 1/2$, phương sai bằng $0$: xích luân phiên giữa hai trạng thái.
:::

::: solution exr:mhgs-acceptance-compute
Hàm `HighDimRun` trong `examples/C13/mcmc` xử lý trường hợp $d = 1000$ và $\ell = 2.38$ với hạt giống $(2026, 78)$. Nó chấp nhận $0.240$ số đề xuất với sai số chuẩn $0.0031$, so với $a_{1000}(2.38) = 0.2343$. Các trường hợp khác thay đổi hai hằng số trong hàm. Mỗi tỉ lệ sẽ nằm cách giá trị trong bảng không quá vài sai số chuẩn.

Về các bước nhảy, tọa độ thứ nhất dời một lượng $(\ell/\sqrt{d}) Z_1$ khi đề xuất được chấp nhận. Vậy $d$ nhân với trung bình bình phương bước nhảy là $\ell^2 \, \mathbb{E}[Z_1^2 \alpha(X, Y)]$. Theo tính đối xứng giữa các tọa độ, có thể thay $Z_1^2$ bởi $R/d$ với $R = |Z|^2$. Khi biết $Z$, kỳ vọng của $\alpha$ là $2\Phi(-\frac{\ell}{2}\sqrt{R/d})$, theo chứng minh của @prop:mhgs-gaussian-acceptance. Do đó
$$ d \, \mathbb{E}[(\Delta X_1)^2] = \ell^2 \, \mathbb{E}\Bigl[ \frac{R}{d} \, 2\Phi\Bigl( -\frac{\ell}{2} \sqrt{R/d} \Bigr) \Bigr] . $$
Hiệu với $\ell^2 a_d(\ell)$ không vượt quá $\ell^2 \mathbb{E}|R/d - 1| \le \ell^2 \sqrt{2/d}$. Vậy hai đại lượng này gần bằng nhau khi $d$ lớn, và giới hạn của chúng là tốc độ $h(\ell)$ của @thm:mhgs-optimal-scaling.
:::

::: solution exr:mhgs-rwm-gap
Cho $\delta \le 2$ và $x \in (1, 3)$. Đề xuất $y$ nằm trong $(x - \delta, x + \delta) \subset (-1, 5)$. Nếu $y \in (1, 3)$, thì $\pi(y) = \pi(x)$ và $y$ được chấp nhận. Nếu không, $\pi(y) = 0 < \pi(x)$ và $\alpha(x, y) = 0$. Vậy $P(x, (1, 3)) = 1$, và bằng quy nạp $P^n(x, (1, 3)) = 1$ với mọi $n$. Vì $\pi((-3, -1)) = 1/2$, xích không $\pi$-tối giản.

Với $x \in (1, 3)$, $\alpha(x, y)$ là như nhau đối với $\pi$ và đối với mật độ đều $\pi'$ trên $(1, 3)$, vì cả hai đều là hằng số trên $(1, 3)$ và bằng $0$ bên ngoài khoảng đó. Vậy $P$ trùng trên $(1, 3)$ với hạch Metropolis của $\pi'$. Theo @thm:mhgs-detailed-balance, $\pi' P = \pi'$, và $\pi' \ne \pi$.

Cho $\delta > 2$. Bên trong giá, $\pi$ là hằng số, nên $P(x, dy) \ge (2\delta)^{-1} dy$ trên $(x - \delta, x + \delta) \cap \{\pi > 0\}$. Với $x \in (1, 3)$, khoảng này chứa $(1, 3)$, vì $\delta > 2$. Tương tự, nó chứa $(-3, -1)$ với $x \in (-3, -1)$. Với $z \in (1, \min(3, \delta - 1))$, nó cắt $(-3, -1)$ theo một khoảng có độ dài dương, vì $z - \delta < -1$. Cho $A$ có $\pi(A) > 0$, và cho $x \in (1, 3)$.

- Nếu $\lambda(A \cap (1, 3)) > 0$, thì $P(x, A) \ge \lambda(A \cap (1, 3))/(2\delta) > 0$.
- Nếu không, $\lambda(A \cap (-3, -1)) > 0$. Xích đi vào $(1, \min(3, \delta - 1))$ với một xác suất dương, rồi vào $(-3, -1)$, rồi vào $A$. Vậy $P^3(x, A) > 0$.

Trường hợp $x \in (-3, -1)$ là ảnh đối xứng gương của trường hợp trên. Với $x$ nằm ngoài giá, $\alpha(x, \cdot) = 1$, nên xích thực hiện các bước đều với độ dài tới $\delta$ cho đến khi nó đi vào giá. Điều này xảy ra sau hữu hạn bước với một xác suất dương. Vậy xích là $\pi$-tối giản.
:::

::: solution exr:mhgs-two-block-spectrum
Theo @eq:mhgs-two-block, $\langle \varphi, P\varphi \rangle_{\pi_X} = \int (E\varphi)^2 \pi_Y \, d\lambda_Y \ge 0$. Theo bất đẳng thức Cauchy-Schwarz cho phân phối $\pi(\cdot \mid y)$, $(E\varphi)^2 \le E(\varphi^2)$. Trong chứng minh của @thm:mhgs-two-block, $\int E(\varphi^2) \pi_Y \, d\lambda_Y = \langle \varphi, \varphi \rangle_{\pi_X}$. Điều này cho cận trên. Các bước tương tự cho $|\langle \varphi, P\psi \rangle_{\pi_X}| \le \|\varphi\| \|\psi\|$, nên $P$ là một toán tử tự liên hợp bị chặn trên $L^2(\pi_X)$.

Làm việc trong không gian phức $L^2(\pi_X)$, nơi các cận đúng cho $\langle \varphi, P\varphi \rangle$ theo cùng cách đó. Cho $\lambda < 0$. Khi đó $\langle \varphi, (P - \lambda)\varphi \rangle \ge |\lambda| \|\varphi\|^2$, và bất đẳng thức Cauchy-Schwarz cho $\|(P - \lambda)\varphi\| \ge |\lambda| \|\varphi\|$. Vậy $P - \lambda$ là đơn ánh và có ảnh đóng. Phần bù trực giao của ảnh là hạt nhân của $(P - \lambda)^* = P - \lambda$, tức là $\{0\}$. Vậy $P - \lambda$ là toàn ánh, với một nghịch đảo có chuẩn không vượt quá $1/|\lambda|$. Với $\lambda > 1$, lập luận tương tự dùng được với $\langle \varphi, (\lambda - P)\varphi \rangle \ge (\lambda - 1)\|\varphi\|^2$.

Cho $\lambda = s + it$ với $t \ne 0$. Vì $\langle \varphi, (P - s)\varphi \rangle$ là số thực, phần ảo của $\langle \varphi, (P - \lambda)\varphi \rangle$ là $-t\|\varphi\|^2$. Vậy $\|(P - \lambda)\varphi\| \ge |t| \|\varphi\|$, và lập luận trên áp dụng được với $(P - \lambda)^* = P - \bar\lambda$. Do đó phổ nằm trong $[0, 1]$.
:::

::: solution exr:mhgs-tierney-peskun
Ta đi theo [@tierney1998, Lemma 3 and Theorem 4]. Ta giả thiết đường chéo $\Delta = \{(x, x)\}$ là đo được, như với một tập con Borel của $\mathbb{R}^d$.

(a) Với $\pi$-hầu mọi $x$, cho $N(x, \cdot) = P_1(x, \cdot \setminus \{x\}) - P_2(x, \cdot \setminus \{x\})$. Theo thứ tự Peskun, đây là một độ đo, với $N(x, \{x\}) = 0$ và $N(x, E) \le 1$. Cả hai hàng đều có khối lượng $1$, nên $P_1(x, \cdot) - P_2(x, \cdot) = N(x, \cdot) - N(x, E) \delta_x$. Các độ đo $\pi(dx) P_i(x, dy)$ là đối xứng, và các thu hẹp của chúng lên $\Delta^c$ cũng vậy. Do đó $\mu_N(dx, dy) = \pi(dx) N(x, dy)$ là một độ đo đối xứng trên $\Delta^c$. Nó thỏa mãn $\int f(x)^2 \, d\mu_N \le \|f\|^2$, nên theo tính đối xứng và bất đẳng thức Cauchy-Schwarz, $f(x) f(y)$ khả tích đối với $\mu_N$. Khi đó
$$ \langle f, (P_1 - P_2) f \rangle_\pi = \int f(x) \bigl( f(y) - f(x) \bigr) \, \mu_N(dx, dy) = -\frac12 \int \bigl( f(x) - f(y) \bigr)^2 \, \mu_N(dx, dy) \le 0 . $$
Bước ở giữa lấy trung bình của tích phân này với tích phân trong đó $x$ và $y$ đổi chỗ cho nhau.

(b) Một hạch Markov $\pi$-khả nghịch $H$ là tự liên hợp trên $L^2(\pi)$ với $\|H\| \le 1$. Với $0 \le \lambda < 1$, chuỗi Neumann $\sum_k \lambda^k H^k$ hội tụ theo chuẩn tới $(I - \lambda H)^{-1}$, toán tử này tự liên hợp với chuẩn không vượt quá $1/(1 - \lambda)$. Vì $(I + \lambda H)(I - \lambda H)^{-1} = 2(I - \lambda H)^{-1} - I$,
$$ v_\lambda(f, H) = 2 \langle f, (I - \lambda H)^{-1} f \rangle_\pi - \|f\|^2 . $$
Với $\beta \in [0, 1]$, cho $H_\beta = P_2 + \beta(P_1 - P_2)$, một hạch Markov $\pi$-khả nghịch, và $A_\beta = I - \lambda H_\beta$. Với $\beta, \beta' \in [0, 1]$,
$$ A_{\beta'}^{-1} - A_\beta^{-1} = A_{\beta'}^{-1} (A_\beta - A_{\beta'}) A_\beta^{-1} = (\beta' - \beta) \lambda \, A_{\beta'}^{-1} (P_1 - P_2) A_\beta^{-1} . $$
Chuẩn của các nghịch đảo không vượt quá $1/(1 - \lambda)$, nên $\beta \mapsto A_\beta^{-1}$ liên tục theo chuẩn, và do đó khả vi với đạo hàm $\lambda A_\beta^{-1} (P_1 - P_2) A_\beta^{-1}$. Cho $W(\beta) = \langle f, A_\beta^{-1} f \rangle_\pi$ và $u = A_\beta^{-1} f$. Vì $A_\beta^{-1}$ tự liên hợp, $W'(\beta) = \lambda \langle u, (P_1 - P_2) u \rangle_\pi \le 0$, theo (a) áp dụng cho $u$. Vậy $W(1) \le W(0)$, tức là $v_\lambda(f, P_1) \le v_\lambda(f, P_2)$.

(c) Cho $\lambda \uparrow 1$ trong (b). Các giới hạn trong $[0, \infty]$ giữ nguyên thứ tự, nên $v(f, P_1) \le v(f, P_2)$.
:::

::: solution exr:mhgs-lean-detailed-balance
Với $i \ne j$, $(D_\pi M)(i, j) = \pi_i M(i, j) = Q(i, j) \min(\pi_i, \pi_j)$. Biểu thức này đối xứng theo $i$ và $j$, vì $Q$ và $\min$ đối xứng. Các phần tử trên đường chéo không cần kiểm tra. Vậy $D_\pi M$ đối xứng, và đây là cân bằng chi tiết.

Chứng minh Lean đi theo cùng các bước. Sau `ext i j`, mục tiêu là $\pi_j M(j, i) = \pi_i M(i, j)$. Trường hợp $i = j$ được đóng bằng `rw [h]`. Trong trường hợp còn lại, bổ đề `mul_div_cancel₀` loại bỏ $\pi_j$ và $\pi_i$, và `min_comm` hoàn tất. Người viết đã kiểm tra các tên `diagonal_mul`, `transpose_apply`, `of_apply`, `mul_div_cancel₀` và `min_comm` trong mã nguồn Mathlib tại commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Tệp biên dịch không có lỗi với Lean 4 v4.36.0 và commit Mathlib này; việc kiểm tra được thực hiện một lần trên một máy chủ biên dịch.

```lean
example {n : Type*} [Fintype n] [DecidableEq n] (Q : Matrix n n ℝ) (hQ : Qᵀ = Q)
    (π : n → ℝ) (hπ : ∀ i, 0 < π i) :
    (diagonal π * metropolis Q π)ᵀ = diagonal π * metropolis Q π := by
  ext i j
  rw [transpose_apply, diagonal_mul, diagonal_mul]
  by_cases h : i = j
  · rw [h]
  · have hQji : Q j i = Q i j := congrFun (congrFun hQ i) j
    simp only [metropolis, of_apply, ite_eq_right h, ite_eq_right (Ne.symm h)]
    rw [mul_div_cancel₀ _ (hπ j).ne', mul_div_cancel₀ _ (hπ i).ne', hQji, min_comm]
```
:::
