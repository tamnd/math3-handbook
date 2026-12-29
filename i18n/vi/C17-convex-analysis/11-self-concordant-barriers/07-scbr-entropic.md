---
title: "Mỗi tập lồi có một hàm chắn tốt"
source: content/C17-convex-analysis/11-self-concordant-barriers/07-scbr-entropic.md
source_hash: "48d31341"
translator: agent
reviewed_by: ""
---

Với góc tọa độ, hàm chắn lôgarit đến từ một tích phân:
$$ \int_{\mathbb{R}^n_+} e^{-\langle x, y \rangle} \, dy = \prod_{i=1}^n \int_0^\infty e^{-x_i y_i} \, dy_i = \frac{1}{x_1 \cdots x_n} \qquad (x_i > 0) . $$
Lôgarit của tích phân này là $-\sum_i \log x_i$. Tích phân chỉ dùng nón $(\mathbb{R}^n_+)^* = \mathbb{R}^n_+$ và không dùng danh sách bất đẳng thức nào. Cùng tích phân đó có cho một hàm chắn với mỗi nón chính thường không, và với tham số nào?

Trong mục này $K \subseteq \mathbb{R}^n$ là một nón chính thường (@def:cprg-proper-cone). Khi đó $K^*$ là chính thường và $K^{**} = K$ (@lem:scbr-dual-cone). Với $x \in \operatorname{int} K$, đặt
$$ F_K(x) = \int_{K^*} e^{-\langle x, y \rangle} \, dy , \qquad \phi_K(x) = \log F_K(x) . $$ {#eq:scbr-laplace}
Trên một không gian như $\mathbb{S}^n$, ta dùng độ đo Lebesgue của một cơ sở trực chuẩn. Một cơ sở khác nhân $F_K$ với một hằng số.

Dọc theo một đường thẳng, các đạo hàm của $\phi_K$ là các mômen. Cố định $x \in \operatorname{int} K$ và $h \in \mathbb{R}^n$. Cho $Y$ là một vectơ ngẫu nhiên có mật độ $p_x(y) = e^{-\langle x, y \rangle}/F_K(x)$ trên $K^*$ và bằng $0$ bên ngoài, và cho $X = \langle h, Y \rangle$. Với $g(t) = \phi_K(x + th)$, trong chứng minh của @thm:scbr-entropic ta chỉ ra rằng
$$ g'(0) = -\mathbb{E} X , \qquad g''(0) = \operatorname{Var} X , \qquad g'''(0) = -\mathbb{E} (X - \mathbb{E} X)^3 . $$ {#eq:scbr-moments}
Vậy tính tự tương hợp đòi hỏi $\lvert \mathbb{E} (X - \mathbb{E} X)^3 \rvert \le 2 (\operatorname{Var} X)^{3/2}$. Điều này sai với nhiều biến ngẫu nhiên. Nó đúng khi $X$ có mật độ [[log-concave-function|lõm loga]], và $p_x$ là lõm loga. Hai bổ đề chuyển điều này từ $Y$ sang $X$.

Một hàm $G \colon \mathbb{R}^n \to [0, \infty)$ là *lõm loga* nếu $G((1 - \theta) y + \theta z) \ge G(y)^{1 - \theta} G(z)^\theta$ với mọi $y, z$ và $\theta \in (0, 1)$. Một cách tương đương, $\log G$ là lõm với giá trị trong $[-\infty, \infty)$.

::: lemma lem:scbr-marginal (Các phân phối biên của hàm lõm loga) {lean="none: Mathlib không có bất đẳng thức Prekopa-Leindler"}
Cho $G \colon \mathbb{R}^n \to [0, \infty)$ là hàm Borel và lõm loga, với $G(y) \le C e^{-c \lVert y \rVert}$ cho một cặp $C, c > 0$ nào đó. Cho $1 \le k < n$, và viết $y = (s, r)$ với $s \in \mathbb{R}^k$ và $r \in \mathbb{R}^{n - k}$.

1. Hàm $H(s) = \int_{\mathbb{R}^{n-k}} G(s, r) \, dr$ là hữu hạn, Borel và lõm loga trên $\mathbb{R}^k$.
2. Nếu $G$ là mật độ của một vectơ ngẫu nhiên $Y$ và $h \ne 0$, thì $\langle h, Y \rangle$ có một mật độ lõm loga. Điều này cũng đúng với $n = 1$.
:::

::: proof
*Bước 1: Brunn-Minkowski trên đường thẳng.* Cho $\theta \in (0, 1)$, cho $A, B \subseteq \mathbb{R}$ là các tập Borel khác rỗng, và cho $C$ là một tập Borel chứa $(1 - \theta) a + \theta b$ với mọi $a \in A$, $b \in B$. Ta chỉ ra $\lvert C \rvert \ge (1 - \theta) \lvert A \rvert + \theta \lvert B \rvert$, trong đó $\lvert \cdot \rvert$ là độ đo Lebesgue. Trước hết cho $A$ và $B$ bị chặn, với $\alpha = \sup A$ và $\beta = \inf B$. Cho $\varepsilon > 0$, và lấy $a_0 \in A$, $b_0 \in B$ với $a_0 > \alpha - \varepsilon$ và $b_0 < \beta + \varepsilon$. Khi đó $C$ chứa các tập Borel $C_1 = (1 - \theta) A + \theta b_0$ và $C_2 = (1 - \theta) a_0 + \theta B$, với $\lvert C_1 \rvert = (1 - \theta) \lvert A \rvert$ và $\lvert C_2 \rvert = \theta \lvert B \rvert$. Ta có $C_1 \subseteq (-\infty, (1 - \theta) \alpha + \theta b_0]$ và $C_2 \subseteq [(1 - \theta) a_0 + \theta \beta, \infty)$, nên $C_1 \cap C_2$ nằm trong một khoảng có độ dài nhỏ hơn $\varepsilon$. Do đó $\lvert C \rvert \ge \lvert C_1 \rvert + \lvert C_2 \rvert - \varepsilon$. Với $A$ và $B$ tổng quát, áp dụng điều này cho $A \cap [-N, N]$ và $B \cap [-N, N]$, rồi cho $N \to \infty$.

*Bước 2: Prékopa-Leindler trên đường thẳng.* Cho $f, g, m \colon \mathbb{R} \to [0, \infty)$ là các hàm Borel, với $\int f, \int g < \infty$ và
$$ m((1 - \theta) s + \theta r) \ge f(s)^{1 - \theta} g(r)^\theta \qquad \text{với mọi } s, r \in \mathbb{R} . $$
Ta chỉ ra $\int m \ge (\int f)^{1 - \theta} (\int g)^\theta$. Nếu $\int f = 0$ hoặc $\int g = 0$ thì điều này là rõ. Các hàm $\min(f, N)$ và $\min(g, N)$ thỏa mãn cùng giả thiết, và tích phân của chúng tăng tới $\int f$ và $\int g$ (@thm:mct-monotone). Vậy ta có thể cho $f$ và $g$ bị chặn, với $a = \sup f > 0$ và $b = \sup g > 0$. Nếu ta chia $f$ cho $a$, $g$ cho $b$ và $m$ cho $a^{1 - \theta} b^\theta$, thì giả thiết và khẳng định không đổi. Vậy cho $\sup f = \sup g = 1$. Với $0 < \tau < 1$, các tập $\{ f > \tau \}$ và $\{ g > \tau \}$ khác rỗng. Nếu $f(s) > \tau$ và $g(r) > \tau$ thì $m((1 - \theta) s + \theta r) > \tau$. Bước 1 và công thức bánh nhiều tầng (@prop:fub-layer-cake) cho
$$ \int m \ge \int_0^1 \lvert \{ m > \tau \} \rvert \, d\tau \ge (1 - \theta) \int_0^1 \lvert \{ f > \tau \} \rvert \, d\tau + \theta \int_0^1 \lvert \{ g > \tau \} \rvert \, d\tau = (1 - \theta) \int f + \theta \int g . $$
Đẳng thức cuối dùng $f, g \le 1$. Cuối cùng $(1 - \theta) u + \theta v \ge u^{1 - \theta} v^\theta$ với $u, v \ge 0$, vì $\log$ là lõm.

*Bước 3: một biến.* Cho $J \colon \mathbb{R}^j \times \mathbb{R} \to [0, \infty)$ là hàm Borel và lõm loga, với $J_1(s) = \int J(s, r) \, dr < \infty$ với mọi $s$. Khi đó $J_1$ là Borel theo định lý Tonelli (@thm:fub-tonelli). Cho $s_0, s_1 \in \mathbb{R}^j$ và $s_\theta = (1 - \theta) s_0 + \theta s_1$. Đặt $f = J(s_0, \cdot)$, $g = J(s_1, \cdot)$ và $m = J(s_\theta, \cdot)$. Tính lõm loga của $J$ tại các điểm $(s_0, r)$ và $(s_1, r')$ chính là giả thiết của Bước 2. Vậy $J_1(s_\theta) \ge J_1(s_0)^{1 - \theta} J_1(s_1)^\theta$.

*Bước 4: phần 1.* Theo định lý Tonelli, $H$ nhận được từ $G$ khi ta lấy tích phân lần lượt theo từng tọa độ của $r$. Mỗi hàm trên đường đi là Borel. Mỗi hàm đó không lớn hơn $C \int_{\mathbb{R}^m} e^{-c \lVert r' \rVert} \, dr'$, trong đó $r' \in \mathbb{R}^m$ chứa các tọa độ đã được lấy tích phân. Số này hữu hạn, vì $e^{-c \lVert r' \rVert} \le \prod_i e^{-c \lvert r'_i \rvert/\sqrt m}$. Bước 3, dùng $n - k$ lần, cho phần 1.

*Bước 5: phần 2.* Cho $u = h/\lVert h \rVert$. Nếu $n \ge 2$, lấy một ma trận trực giao $U$ có cột đầu tiên là $u$, sao cho $\langle u, U z \rangle = z_1$. Hàm $G \circ U$ là Borel và lõm loga, và nó thỏa mãn cùng cận. Theo phép đổi biến $y = U z$ với $\lvert \det U \rvert = 1$ (@thm:cvar-change-of-variables) và định lý Tonelli, với mỗi tập Borel $E \subseteq \mathbb{R}$,
$$ \mathbb{P}(\langle u, Y \rangle \in E) = \int \mathbf{1}_E(z_1) \, G(U z) \, dz = \int_E \rho(z_1) \, dz_1 , \qquad \rho(z_1) = \int_{\mathbb{R}^{n-1}} G(U(z_1, r)) \, dr . $$
Theo phần 1 với $k = 1$, mật độ $\rho$ của $\langle u, Y \rangle$ là lõm loga. Nếu $n = 1$, lấy $\rho(t) = G(ut)$. Khi đó $\langle h, Y \rangle$ có mật độ $\rho(t/\lVert h \rVert)/\lVert h \rVert$, và mật độ này là lõm loga.
:::

::: lemma lem:scbr-third-moment (Mômen bậc ba của các mật độ lõm loga) {lean="none: Mathlib không có các mật độ lõm loga"}
Cho $X$ là một biến ngẫu nhiên có mật độ lõm loga $p$, với $\mathbb{E} \lvert X \rvert^3 < \infty$ và $\mathbb{E} X = 0$. Khi đó
$$ \lvert \mathbb{E} X^3 \rvert \le 2 \big( \mathbb{E} X^2 \big)^{3/2} . $$
Dấu bằng xảy ra với $X = Z - 1$, trong đó $Z$ có mật độ $e^{-t}$ trên $[0, \infty)$.
:::

::: proof
Cho $\sigma^2 = \mathbb{E} X^2$. Khi đó $\sigma > 0$, vì $X$ có mật độ. Biến $X/\sigma$ có mật độ $\sigma p(\sigma t)$, và mật độ này là lõm loga. Vậy ta có thể cho $\sigma = 1$. Ta chỉ ra $\mathbb{E} X^3 \le 2$. Biến $-X$ có mật độ lõm loga $p(-t)$, nên cùng cận đó cho $-X$ cho $\mathbb{E} X^3 \ge -2$.

Cho $q(t) = e^{-(t + 1)}$ với $t \ge -1$ và $q(t) = 0$ với $t < -1$. Đây là mật độ của $Z - 1$. Từ $\mathbb{E} Z^k = k!$ ta được $\int q = 1$, $\int t q = 0$, $\int t^2 q = 1$ và $\int t^3 q = 6 - 3 \cdot 2 + 3 - 1 = 2$. Cho $d = p - q$. Khi đó
$$ \int d = \int t \, d = \int t^2 d = 0 , \qquad \int t^3 d = \mathbb{E} X^3 - 2 . $$
*Dấu của $d$.* Với $t < -1$ ta có $d = p \ge 0$. Với $t \ge -1$, cho $\psi(t) = \log p(t) + t + 1$; hàm này lõm với giá trị trong $[-\infty, \infty)$. Ở đó $d > 0$ đúng tại những chỗ $\psi > 0$, và $d \le 0$ tại những chỗ $\psi \le 0$. Tập $I = \{ t \ge -1 : \psi(t) > 0 \}$ là một khoảng, vì $\psi$ lõm.

Giả sử $I$ không bị chặn trên, và cho $b = \inf I$. Đặt $P_2(t) = (t + 1)(t - b)$. Khi đó $P_2 \ge 0$ và $d \ge 0$ trên $(-\infty, -1)$, $P_2 \le 0$ và $d \le 0$ trên $(-1, b)$, và $P_2 > 0$ và $d > 0$ trên $(b, \infty)$. Vậy $P_2 d \ge 0$, nhưng $\int P_2 d = 0$. Do đó $P_2 d = 0$ hầu khắp nơi, mâu thuẫn với $d > 0$ trên $(b, \infty)$. Vậy $I$ bị chặn trên.

Cho $b = \inf I$ và $c = \sup I$, hoặc $b = c = -1$ nếu $I$ rỗng (@fig:scbr-moment). Khi đó $-1 \le b \le c < \infty$, và
$$ d \ge 0 \text{ trên } (-\infty, -1) , \quad d \le 0 \text{ trên } (-1, b) , \quad d > 0 \text{ trên } (b, c) , \quad d \le 0 \text{ trên } (c, \infty) . $$
Đa thức bậc ba $P(t) = (t + 1)(t - b)(t - c)$ có dấu $-$, $+$, $-$, $+$ trên bốn khoảng này. Vậy $P d \le 0$ ngoài một tập hữu hạn. Vì $P(t) - t^3$ có bậc không quá $2$,
$$ \mathbb{E} X^3 - 2 = \int t^3 d = \int P d \le 0 . $$
Nếu $\mathbb{E} X^3 = 2$ thì $P d = 0$ hầu khắp nơi, nên $p = q$ hầu khắp nơi. Vậy, sai khác một phép co giãn và phép phản xạ $X \mapsto -X$, trường hợp mũ là trường hợp dấu bằng duy nhất.
:::

::: figure fig:scbr-moment {fig=c17-scbr-moment width=0.7}
Mật độ chuẩn tắc $p$ và mật độ mũ dịch chuyển $q$, cả hai có trung bình $0$ và phương sai $1$. Dấu của $p - q$ là $+$, $-$, $+$, $-$, với các lần đổi dấu tại $-1$, $b$ và $c$. Đa thức bậc ba $(t + 1)(t - b)(t - c)$ có dấu ngược lại trên mỗi đoạn.
:::

::: example ex:scbr-third-moments (Tính mômen bậc ba bằng tay)
Viết $\kappa_3 = \mathbb{E}(X - \mathbb{E} X)^3$ và $\sigma^2 = \operatorname{Var} X$. Tỉ số $\kappa_3/\sigma^3$ không đổi qua phép $X \mapsto aX + b$ với $a > 0$.

1. Mật độ đều trên $[0, 1]$: mật độ này đối xứng qua $\frac12$, nên $\kappa_3 = 0$.
2. Mật độ $e^{-t}$ trên $[0, \infty)$: $\mathbb{E} X = 1$, $\sigma^2 = 1$ và $\kappa_3 = 6 - 3 \cdot 2 + 3 - 1 = 2$. Đây là cận.
3. Mật độ $2(1 - t)$ trên $[0, 1]$: $\mathbb{E} X = \frac13$, $\mathbb{E} X^2 = \frac16$, $\mathbb{E} X^3 = \frac1{10}$. Vậy $\sigma^2 = \frac1{18}$ và $\kappa_3 = \frac1{10} - \frac16 + \frac19 - \frac1{27} = \frac1{135}$. Do đó $\kappa_3/\sigma^3 = \frac{18\sqrt{18}}{135} = \frac{2\sqrt2}{5} \approx 0.566$.

Phép thử `TestThirdMoment` trong `examples/C17/barriers` tính ba tỉ số $0$, $0.565685$ và $2$ bằng tích phân số.
:::

::: example ex:scbr-skewed (Một mật độ không lõm loga)
Cho $0 < \varepsilon < \frac12$ và $0 < \delta < 1$. Cho $X = B + V$, trong đó $B$ và $V$ độc lập, $\mathbb{P}(B = 1) = \varepsilon = 1 - \mathbb{P}(B = 0)$, và $V$ phân phối đều trên $[0, \delta]$. Mật độ của $X$ bằng $\frac{1 - \varepsilon}{\delta}$ trên $[0, \delta]$ và $\frac{\varepsilon}{\delta}$ trên $[1, 1 + \delta]$, với một khe ở giữa. Nó không lõm loga. Khai triển $(B - \varepsilon + V - \frac\delta2)^3$; các số hạng chéo có kỳ vọng $0$, và $V - \frac\delta2$ đối xứng. Vậy
$$ \sigma^2 = \varepsilon (1 - \varepsilon) + \frac{\delta^2}{12} , \qquad \kappa_3 = \varepsilon (1 - \varepsilon)(1 - 2\varepsilon) . $$
Với $\varepsilon = \frac1{100}$ và $\delta \to 0$, tỉ số $\kappa_3/\sigma^3$ tiến tới $0.98/\sqrt{0.0099} \approx 9.85 > 2$. Vậy @lem:scbr-third-moment sai khi không có tính lõm loga.
:::

::: theorem thm:scbr-entropic (Một hàm chắn từ biến đổi Laplace) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $K \subseteq \mathbb{R}^n$ là một nón chính thường. Khi đó $F_K$ hữu hạn và dương trên $\operatorname{int} K$, và $\phi_K = \log F_K$ là một hàm chắn thuần nhất lôgarit với tham số $n$ cho $K$. Nói riêng, $\phi_K$ là một $n$-hàm chắn trên $\operatorname{int} K$ với tham số của hàm chắn bằng $n$.
:::

Kế hoạch của chứng minh có bốn bước.

1. $F_K$ hữu hạn và trơn, và ta có thể lấy đạo hàm dưới dấu tích phân.
2. Điều này cho @eq:scbr-moments, và hai bổ đề cho tính tự tương hợp.
3. Bổ đề Fatou cho tính đóng.
4. Một phép đổi biến cho tính thuần nhất, và @prop:scbr-homogeneous cho tham số.

::: proof
*Bước 1.* Cho $x_0 \in \operatorname{int} K$. Theo @lem:scbr-dual-cone, với $K$ và $K^*$ đổi vai trò cho nhau, có $c_0 > 0$ sao cho $\langle x_0, y \rangle \ge c_0 \lVert y \rVert$ với $y \in K^*$. Với $\lVert x - x_0 \rVert < c_0/2$ và $y \in K^*$, điều này cho $\langle x, y \rangle \ge \frac{c_0}{2} \lVert y \rVert$. Vậy với mỗi đa chỉ số $\alpha$,
$$ \big\lvert \partial_x^\alpha e^{-\langle x, y \rangle} \big\rvert = \lvert y^\alpha \rvert e^{-\langle x, y \rangle} \le \lVert y \rVert^{\lvert \alpha \rvert} e^{-c_0 \lVert y \rVert/2} \qquad (y \in K^*) . $$
Vế phải không lớn hơn một hằng số nhân $e^{-c_0 \lVert y \rVert/4}$, và hàm này khả tích như trong Bước 4 của chứng minh của @lem:scbr-marginal. Vậy $F_K(x) < \infty$. Theo @thm:mct-parameter-derivative, dùng một lần cho mỗi đạo hàm riêng, $F_K$ có đạo hàm riêng mọi cấp, $\partial^\alpha F_K(x) = \int_{K^*} (-y)^\alpha e^{-\langle x, y \rangle} \, dy$. Các đạo hàm này liên tục theo @thm:mct-parameter-continuity. Hơn nữa $F_K > 0$, vì $K^*$ có điểm trong nên có độ đo dương. Do đó $\phi_K$ thuộc lớp $C^\infty$ trên $\operatorname{int} K$.

*Bước 2.* Cố định $x \in \operatorname{int} K$ và $h \ne 0$ (với $h = 0$ thì không có gì phải chứng minh), và cho $f(t) = F_K(x + th)$. Theo Bước 1, $f^{(k)}(0) = \int_{K^*} (-\langle h, y \rangle)^k e^{-\langle x, y \rangle} \, dy$. Với $X$ như trước @eq:scbr-moments và $m_k = \mathbb{E} X^k$, điều này có nghĩa là $f^{(k)}(0)/f(0) = (-1)^k m_k$. Với $g = \log f$,
$$ g' = \frac{f'}{f} , \qquad g'' = \frac{f''}{f} - \Big( \frac{f'}{f} \Big)^2 , \qquad g''' = \frac{f'''}{f} - 3 \frac{f'' f'}{f^2} + 2 \Big( \frac{f'}{f} \Big)^3 . $$
Tại $t = 0$ điều này cho $g' = -m_1$, $g'' = m_2 - m_1^2$ và $g''' = -(m_3 - 3 m_1 m_2 + 2 m_1^3)$, tức là @eq:scbr-moments. Mật độ $p_x$ của $Y$ là Borel và lõm loga, vì $K^*$ đóng và lồi và $\log p_x$ là afin trên $K^*$. Theo Bước 1, có $c > 0$ sao cho $p_x(y) \le F_K(x)^{-1} e^{-c \lVert y \rVert}$. Theo @lem:scbr-marginal, $X$ có một mật độ lõm loga, và $X - \mathbb{E} X$ cũng vậy. Ngoài ra $\mathbb{E} \lvert X \rvert^3 \le \lVert h \rVert^3 \mathbb{E} \lVert Y \rVert^3 < \infty$. @lem:scbr-third-moment cho $\lvert g'''(0) \rvert \le 2 g''(0)^{3/2}$, và $g''(0) = \operatorname{Var} X \ge 0$. Mỗi điểm của một đường thẳng đi qua $\operatorname{int} K$ đều có thể đóng vai trò của $x$. Vậy $\phi_K$ lồi và tự tương hợp (@def:ipm-self-concordant).

*Bước 3.* Cho $x_k \in \operatorname{int} K$ tiến tới $\bar x \in \partial K$. Khi đó $\bar x \in K \setminus \operatorname{int} K$. Theo @lem:scbr-dual-cone, có $y_0 \in K^* \setminus \{ 0 \}$ với $\langle \bar x, y_0 \rangle \le 0$, nên $\langle \bar x, y_0 \rangle = 0$. Lấy một quả cầu $B(e, \rho) \subseteq K^*$. Với $\tau \ge 0$ và $z \in B(e, \rho)$, điểm $\tau y_0 + z$ nằm trong $K^*$, và $\langle \bar x, \tau y_0 + z \rangle \le M = \lVert \bar x \rVert (\lVert e \rVert + \rho)$. Các quả cầu $B(e + \tau_j y_0, \rho)$ với $\tau_j = 2 j \rho/\lVert y_0 \rVert$, $j = 0, 1, 2, \dots$, rời nhau và nằm trong $K^*$. Vậy bổ đề Fatou (@thm:mct-fatou) cho
$$ \liminf_{k \to \infty} F_K(x_k) \ge \int_{K^*} e^{-\langle \bar x, y \rangle} \, dy \ge \sum_{j \ge 0} e^{-M} \lvert B(e, \rho) \rvert = \infty . $$
Vậy $\phi_K(x_k) \to \infty$, và $\phi_K$ là đóng (@sec:scbr-functions).

*Bước 4.* Với $t > 0$, ánh xạ $y \mapsto ty$ biến $K^*$ lên chính nó và có định thức $t^n$. Theo @thm:cvar-change-of-variables,
$$ F_K(tx) = \int_{K^*} e^{-\langle x, ty \rangle} \, dy = t^{-n} \int_{K^*} e^{-\langle x, z \rangle} \, dz = t^{-n} F_K(x) . $$
Vậy $\phi_K(tx) = \phi_K(x) - n \log t$, và $\phi_K$ là một hàm chắn thuần nhất lôgarit với tham số $n$ (@def:scbr-log-homogeneous). Theo @prop:scbr-homogeneous, nó là một $n$-hàm chắn với $\lambda(x) = \sqrt n$, nên không tham số nào nhỏ hơn dùng được.
:::

Chứng minh chỉ dùng một tính chất của mật độ $p_x$: các phân phối biên của nó là lõm loga. Hằng số $2$ của tính tự tương hợp là hằng số của @lem:scbr-third-moment, và mật độ mũ đạt hằng số đó. Với $K = \mathbb{R}_+$ ta được $\phi_K = -\log x$, trong đó $p_x$ là mật độ mũ, và hằng số được đạt.

**Hai cái tên.** Hàm $\phi_K$ có một dạng hình học. Vì $e^{-a} = \int_a^\infty e^{-\tau} \, d\tau$, định lý Tonelli và Bước 4 cho
$$ F_K(x) = \int_0^\infty e^{-\tau} \, \big\lvert \{ y \in K^* : \langle x, y \rangle \le \tau \} \big\rvert \, d\tau = \int_0^\infty e^{-\tau} \tau^n \, d\tau \cdot V(x) = n! \, V(x) , $$
với $V(x) = \lvert \{ y \in K^* : \langle x, y \rangle \le 1 \} \rvert$. [[polar-set|Tập cực]] một phía của $K - x$ (@def:csep-polar) là $\{ s : \langle s, z - x \rangle \le 1 \text{ với } z \in K \}$. Vì $K$ là một nón, $s$ thuộc tập này khi và chỉ khi $-s \in K^*$ và $\langle -s, x \rangle \le 1$. Vậy $(K - x)^\circ = -\{ y \in K^* : \langle x, y \rangle \le 1 \}$, và
$$ \phi_K(x) = \log n! + \log \big\lvert (K - x)^\circ \big\rvert . $$
Với một tập lồi $Q$ có điểm trong và không chứa đường thẳng, hàm $x \mapsto \log \lvert (Q - x)^\circ \rvert$ trên $\operatorname{int} Q$ là **hàm chắn phổ dụng** của $Q$. Nesterov và Nemirovski đã chỉ ra rằng $C \log \lvert (Q - x)^\circ \rvert$, với một hằng số tuyệt đối $C$, là một hàm chắn với tham số $O(n)$ [@nemirovski1996, Section 16.2.1]. @thm:scbr-entropic nói rằng trên một nón nó là một $n$-hàm chắn. Bubeck và Eldan đưa ra điều này như một kết quả mới, và theo họ, đồng nhất thức ở trên là một kết quả của Güler [@bubeckeldan2015, Section 2.1]. Chúng tôi không mở bài báo của Güler.

Nón $K^*$ là chính thường, nên @thm:scbr-entropic cũng áp dụng cho nó: $\phi_{K^*}(s) = \log \int_K e^{-\langle s, y \rangle} \, dy$ là một hàm chắn thuần nhất lôgarit với tham số $n$ cho $K^*$. Hàm chắn liên hợp $(\phi_{K^*})_*$ của nó (@thm:scbr-conjugate) là một hàm chắn thuần nhất lôgarit với tham số $n$ cho $K^{**} = K$. Đó là **hàm chắn entropy** của $K$. Cho $p$ là mật độ trên $K$ có dạng $e^{-\langle s, y \rangle}/F_{K^*}(s)$ với trung bình $x$. Theo @eq:scbr-moments, trung bình là $-\phi_{K^*}'(s)$, nên $s$ là điểm đạt cực đại trong định nghĩa của $(\phi_{K^*})_*(x)$. Do đó
$$ (\phi_{K^*})_*(x) = -\langle s, x \rangle - \log F_{K^*}(s) = \int p \log p . $$
Đây là số đối của entropy của $p$, và cái tên đến từ đó. Bubeck và Eldan chỉ ra điều tương tự cho các vật thể lồi [@bubeckeldan2015, Section 3].

::: example ex:scbr-entropic-cones (Hàm $\phi_K$ cho ba nón)
1. $K = \mathbb{R}^n_+$: phép tính mở đầu cho $\phi_K(x) = -\sum_i \log x_i$, với $\nu = n$.
2. $K = \mathbb{S}^n_+$, một nón trong một không gian có số chiều $N = n(n+1)/2$. Với $A$ khả nghịch, ánh xạ tuyến tính $L_A(Z) = A Z A^{\mathsf T}$ trên $\mathbb{S}^n$ có $\lvert \det L_A \rvert = \lvert \det A \rvert^{n+1}$. Với $A$ đường chéo, điều này đúng vì $L_A$ nhân $Z_{ij}$ với $a_i a_j$, và mỗi $a_i$ xuất hiện $n + 1$ lần trong $\prod_{i \le j} a_i a_j$. Một ma trận trực giao $A$ giữ nguyên $\operatorname{tr}(Z^2)$, nên $\lvert \det L_A \rvert = 1$. Trường hợp tổng quát suy ra từ $A = U D V$ với $U, V$ trực giao và $D$ đường chéo, và từ $L_{AB} = L_A L_B$. Bây giờ cho $X = A A^{\mathsf T}$ xác định dương. Phép thế $Y = L_{A^{-\mathsf T}}(Z)$ biến $\mathbb{S}^n_+$ lên chính nó, với $\operatorname{tr}(XY) = \operatorname{tr}(Z)$. Vậy $F_K(X) = (\det X)^{-(n+1)/2} F_K(I)$, và
$$ \phi_K(X) = -\tfrac{n+1}{2} \log \det X + \phi_K(I) . $$
Đây là $\frac{n+1}{2}$ lần hàm chắn của @prop:scbr-standard-cones, với $\nu = \frac{n+1}{2} n = N$. Với $\mathbb{S}^2_+$ ta được $-\frac32 \log \det X$ cộng một hằng số, với $\nu = 3$.
3. $K = \mathbb{L}^3$, một nón tự đối ngẫu. Trước hết lấy tích phân theo tọa độ cuối: $\int_{\lVert y \rVert}^\infty e^{-t\sigma} \, d\sigma = e^{-t \lVert y \rVert}/t$. Quay để $x = (a, 0)$ với $a = \lVert x \rVert < t$, và dùng tọa độ cực (@thm:cvar-polar):
$$ F_K(x, t) = \frac1t \int_{\mathbb{R}^2} e^{-t \lVert y \rVert - \langle x, y \rangle} \, dy = \frac1t \int_0^{2\pi} \!\! \int_0^\infty e^{-\varrho (t + a \cos \alpha)} \varrho \, d\varrho \, d\alpha = \frac1t \int_0^{2\pi} \frac{d\alpha}{(t + a \cos \alpha)^2} . $$
Phép thế $u = \tan(\alpha/2)$ cho $\int_0^{2\pi} \frac{d\alpha}{t + a \cos \alpha} = \int_{\mathbb{R}} \frac{2 \, du}{(t + a) + (t - a) u^2} = \frac{2\pi}{\sqrt{t^2 - a^2}}$. Đạo hàm theo $t$ (@thm:mct-parameter-derivative) cho $\int_0^{2\pi} \frac{d\alpha}{(t + a \cos \alpha)^2} = \frac{2\pi t}{(t^2 - a^2)^{3/2}}$. Vậy
$$ F_K(x, t) = \frac{2\pi}{(t^2 - \lVert x \rVert^2)^{3/2}} , \qquad \phi_K(x, t) = -\tfrac32 \log (t^2 - \lVert x \rVert^2) + \log 2\pi . $$
Hàm này có $\nu = 3$, trong khi $-\log(t^2 - \lVert x \rVert^2)$ có $\nu = 2$. Vậy $\phi_K$ tốt, nhưng không phải lúc nào cũng tốt nhất.
:::

Không có giả thiết $K$ chính thường, cách xây dựng này thất bại. Với nửa mặt phẳng $K = \{ x_1 \ge 0 \}$ trong $\mathbb{R}^2$, nón đối ngẫu $K^* = \{ (\tau, 0) : \tau \ge 0 \}$ là một tia. Nó có độ đo $0$, nên $F_K = 0$ và $\phi_K = -\infty$. Thế nhưng $-\log x_1$ là một $1$-hàm chắn trên nửa mặt phẳng mở. Tích phân không tìm ra nó.

Bây giờ ta chuyển từ các nón sang các tập tổng quát. Một tập lồi đóng $C$ *không chứa đường thẳng* nếu không có $x$ và $d \ne 0$ nào sao cho $x + \tau d \in C$ với mọi $\tau \in \mathbb{R}$.

::: corollary cor:scbr-all-domains (Một hàm chắn cho mỗi tập lồi) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $C \subseteq \mathbb{R}^n$ là một tập lồi đóng có điểm trong và không chứa đường thẳng. Khi đó $\operatorname{int} C$ có một $(n+1)$-hàm chắn.
:::

::: proof
Cho $K$ là bao đóng của $K_0 = \{ (t x, t) : x \in C , \ t > 0 \}$ trong $\mathbb{R}^{n+1}$. Tập $K_0$ là một nón lồi: $t(x, 1) + t'(x', 1) = (t + t') (z, 1)$ với $z = \frac{t x + t' x'}{t + t'} \in C$. Vậy $K$ là một nón lồi đóng. Ánh xạ $(x, t) \mapsto (t x, t)$ là một phép đồng phôi của $\mathbb{R}^n \times (0, \infty)$ lên chính nó. Vậy $\{ (t x, t) : x \in \operatorname{int} C , \ t > 0 \}$ là mở, và nó nằm trong $K$. Do đó $K$ có điểm trong, và $(x, 1) \in \operatorname{int} K$ với $x \in \operatorname{int} C$.

*Các điểm của $K$.* Cho $(t_k x_k, t_k) \to (w, t)$ với $x_k \in C$. Nếu $t > 0$ thì $x_k \to w/t$, và $w/t \in C$ vì $C$ đóng. Nếu $t = 0$ thì $w$ là một hướng lùi xa, tức là $w$ thuộc [[recession-cone|nón lùi xa]] của $C$. Thật vậy, cho $x \in C$ và $\tau \ge 0$. Với $k$ đủ lớn để $\tau t_k \le 1$, điểm $(1 - \tau t_k) x + \tau t_k x_k$ nằm trong $C$. Điểm này tiến tới $x + \tau w$, nên $x + \tau w \in C$.

*$K$ là nhọn.* Cho $(w, t)$ và $(-w, -t)$ nằm trong $K$. Cả hai tọa độ cuối đều $\ge 0$, nên $t = 0$. Khi đó $w$ và $-w$ là các hướng lùi xa, nên với $x \in C$ cả đường thẳng $x + \tau w$ nằm trong $C$. Do đó $w = 0$, và $K$ là một nón chính thường.

*Phần trong.* Nếu $(x, 1) \in \operatorname{int} K$ thì $(x + v, 1) \in K$ với mọi $v$ nhỏ, nên $x + v \in C$ theo mô tả các điểm của $K$ có $t = 1$. Vậy $x \in \operatorname{int} C$. Cùng với đoạn đầu, $\{ x : (x, 1) \in \operatorname{int} K \} = \operatorname{int} C$.

Theo @thm:scbr-entropic, $\phi_K$ là một $(n+1)$-hàm chắn trên $\operatorname{int} K \subseteq \mathbb{R}^{n+1}$. Ánh xạ afin $A(x) = (x, 1)$ gặp $\operatorname{int} K$, và $A^{-1}(\operatorname{int} K) = \operatorname{int} C$. Theo @prop:scbr-barrier-rules, phần 2, $\phi_K \circ A$ là một $(n+1)$-hàm chắn trên $\operatorname{int} C$.
:::

Với hình vuông $(0, 1)^2$, hệ quả cho $\nu \le 3$. Hàm chắn lôgarit có tham số $2$ (@exr:scbr-box), và đó là tốt nhất theo @sec:scbr-lower-bounds. Với một đa diện lồi có $m$ mặt tối đa, hàm chắn lôgarit là một $m$-hàm chắn, và $m$ có thể lớn hơn $n + 1$ rất nhiều.

Có những kết quả sắc hơn; ta phát biểu chúng mà không chứng minh. Bubeck và Eldan chứng minh rằng hàm chắn entropy của một vật thể lồi trong $\mathbb{R}^n$ là một $(1 + \varepsilon_n) n$-hàm chắn, với $\varepsilon_n \le 100 \sqrt{\log(n)/n}$ khi $n \ge 80$ [@bubeckeldan2015, Theorem 1]. Lee và Yue chứng minh rằng hàm chắn phổ dụng của mỗi miền lồi chính thường trong $\mathbb{R}^n$, theo thuật ngữ của họ, là một $n$-hàm chắn [@leeyue2021]. Chewi chứng minh rằng hàm chắn entropy của mỗi vật thể lồi trong $\mathbb{R}^n$ là một $n$-hàm chắn [@chewi2023]. Theo @sec:scbr-lower-bounds, giá trị $n$ không thể cải thiện được với khối lập phương. Các hàm chắn này là tích phân trong số chiều cao, và gradient cùng ma trận Hesse của chúng khó tính. Trong thực hành, ta dùng các hàm chắn tường minh của @sec:scbr-cones và các quy tắc của @sec:scbr-parameter.

::: check chk:scbr-entropic
1. Tính $F_K$ với $K = \mathbb{R}_+$ và với $K = \mathbb{R}^2_+$ trực tiếp từ @eq:scbr-laplace.
2. Với mật độ $e^{-t}$ trên $[0, \infty)$, khoảng $I$ nào xuất hiện trong chứng minh của @lem:scbr-third-moment?
3. Nón của @cor:scbr-all-domains với $C = [0, \infty)$ là một nón trong $\mathbb{R}^2$. Đó là nón nào, và chứng minh cho hàm chắn nào trên $(0, \infty)$?
:::
