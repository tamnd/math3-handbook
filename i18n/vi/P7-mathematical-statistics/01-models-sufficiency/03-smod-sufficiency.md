---
title: "Thống kê đủ"
source: content/P7-mathematical-statistics/01-models-sufficiency/03-smod-sufficiency.md
source_hash: "717cf667"
translator: agent
reviewed_by: ""
---

Cái máy của Ben trong @sec:smod-opening là một phân phối có điều kiện không chứa tham số. Với một phân phối có mật độ, một xác suất có điều kiện chỉ được xác định sai khác các tập không đáng kể, và các tập này có thể phụ thuộc vào $\theta$. Vì vậy định nghĩa tổng quát đòi hỏi một [[probability-kernel|hạch xác suất]] dùng được cho mọi $\theta$ (@def:cexp-kernel). Ta viết $P_\theta^T$ cho phân phối của $T = T(X)$ dưới $P_\theta$.

## Phân phối có điều kiện của một vectơ

Một biến ngẫu nhiên thực có một phân phối có điều kiện chính quy (@thm:cexp-regular-exists). Bổ đề tiếp theo gói một vectơ vào một số.

::: lemma lem:smod-one-number (Một số cho một vectơ) {lean="none: Mathlib có phát biểu tổng quát cho không gian Borel chuẩn, MeasurableEquiv"}
Với mọi $k \ge 1$ có các ánh xạ đo được Borel $J \colon \mathbb{R}^k \to (0, 1)$ và $L \colon (0, 1) \to \mathbb{R}^k$ với $L(J(x)) = x$ với mọi $x \in \mathbb{R}^k$.
:::

::: proof
Hàm $a(x) = 1/(1 + e^{-x})$ là một song ánh từ $\mathbb{R}$ lên $(0, 1)$, và nó có nghịch đảo liên tục $a^{-1}(s) = \ln \frac{s}{1 - s}$. Mỗi $s \in (0, 1)$ có đúng một khai triển nhị phân $s = \sum_{i \ge 1} d_i(s) \, 2^{-i}$ với vô hạn chữ số $1$. Các chữ số của nó là những hàm đo được của $s$, vì $\{d_i = 1\}$ là hợp hữu hạn của các khoảng.

Với $x \in \mathbb{R}^k$, hãy chia các chữ số của $k$ số $a(x_1), \ldots, a(x_k)$ vào một dãy: chữ số thứ $i$ của $a(x_j)$ vào vị trí $(i - 1)k + j$. Gọi $J(x)$ là số có dãy chữ số này. Dãy có vô hạn chữ số $1$, nên nó là khai triển của $J(x)$. Nó cũng có một chữ số $0$, vì $a(x_1) < 1$, nên $0 < J(x) < 1$. Ánh xạ $J$ là một chuỗi các hàm đo được, do đó đo được.

Với $s \in (0, 1)$ đặt $s_j = \sum_{i \ge 1} d_{(i-1)k + j}(s) \, 2^{-i}$, và lấy tọa độ thứ $j$ của $L(s)$ là $a^{-1}(s_j)$ nếu $0 < s_j < 1$, và là $0$ trong trường hợp còn lại. Ánh xạ này đo được. Với $s = J(x)$ ta được $s_j = a(x_j)$, nên $L(J(x)) = x$.
:::

::: lemma lem:smod-regular-vector (Phân phối có điều kiện của một vectơ) {lean="none: Mathlib có kết quả này là ProbabilityTheory.condDistrib, cho không gian Borel chuẩn"}
Cho $B$ là một tập con Borel của $\mathbb{R}^k$, cho $X$ là một vectơ ngẫu nhiên nhận giá trị trong $B$, và cho $Y$ là một phần tử ngẫu nhiên của một không gian đo được $(E, \mathcal{E})$. Khi đó $X$ có một phân phối có điều kiện chính quy $\kappa$ khi biết $Y$ sao cho $\kappa(y, \cdot)$ là một độ đo xác suất trên $B$ với mọi $y \in E$. Hai phân phối có điều kiện chính quy của $X$ khi biết $Y$ trùng nhau với $\mathbb{P}_Y$-hầu mọi $y$.
:::

::: proof
Cho $\kappa'$ là một phân phối có điều kiện chính quy của biến thực $J(X)$ khi biết $Y$ (@thm:cexp-regular-exists). Với một tập Borel $C \subseteq \mathbb{R}^k$ đặt $\kappa''(y, C) = \kappa'(y, L^{-1}(C))$. Vì $X = L(J(X))$, biến cố $X \in C$ chính là biến cố $J(X) \in L^{-1}(C)$. Vậy với mọi $D \in \mathcal{E}$
$$ \mathbb{P}(X \in C, Y \in D) = \int_D \kappa''(y, C) \, \mathbb{P}_Y(dy) . $$
Với $C = B$ và $D = E$, vế trái bằng $1$. Vậy tập $E_0 = \{y : \kappa''(y, B) = 1\}$ có $\mathbb{P}(Y \in E_0) = 1$. Đặt $\kappa(y, \cdot) = \kappa''(y, \cdot)$ với $y \in E_0$. Với $y \notin E_0$, lấy $\kappa(y, \cdot)$ là khối lượng điểm tại một điểm cố định của $B$.

Cho $\kappa_1$ và $\kappa_2$ là hai phân phối có điều kiện chính quy của $X$ khi biết $Y$. Các phân phối của $J$ dưới $\kappa_1(y, \cdot)$ và $\kappa_2(y, \cdot)$ đều là phân phối có điều kiện chính quy của $J(X)$ khi biết $Y$. Theo @thm:cexp-regular-exists, chúng trùng nhau với hầu mọi $y$. Với các $y$ này, các phân phối của $L \circ J$ cũng trùng nhau, và chúng là $\kappa_1(y, \cdot)$ và $\kappa_2(y, \cdot)$.
:::

## Định nghĩa

::: definition def:smod-sufficient (Thống kê đủ)
Cho $\{P_\theta : \theta \in \Theta\}$ là một mô hình trên $\mathcal{X}$, và cho $T$ là một thống kê nhận giá trị trong một không gian đo được $\mathcal{T}$. Thống kê $T$ là [[sufficient-statistic|đủ]] cho mô hình nếu có một hạch xác suất $\kappa$ từ $\mathcal{T}$ đến $\mathcal{X}$ là một phân phối có điều kiện chính quy của $X$ khi biết $T$ dưới mọi $P_\theta$:
$$ P_\theta(X \in B, \, T \in C) = \int_C \kappa(t, B) \, P_\theta^T(dt) \qquad (\theta \in \Theta) $$ {#eq:smod-sufficient}
với mọi tập đo được $B \subseteq \mathcal{X}$ và $C \subseteq \mathcal{T}$.
:::

Định nghĩa của P2 (@def:pest-sufficient) đòi hỏi một hàm $q_B$ cho mỗi tập $B$. Với một mô hình bị trội trên một tập con Borel của $\mathbb{R}^m$, hai định nghĩa tương đương: hãy lấy một phân phối có điều kiện chính quy $\kappa$ dưới $P^*$.

::: example ex:smod-ordered (Mẫu đã sắp xếp)
Cho $X_1, \ldots, X_n$ là các biến thực độc lập, tất cả có cùng phân phối $P$, và cho $P$ là một độ đo xác suất bất kỳ trên $\mathbb{R}$. *Mẫu đã sắp xếp* là $T = (X_{(1)}, \ldots, X_{(n)})$ với $X_{(1)} \le \cdots \le X_{(n)}$. Gọi $\kappa(t, B)$ là tỉ lệ các cách sắp xếp lại nằm trong $B$ trong số $n!$ cách sắp xếp lại của vectơ $t$. Với mỗi hoán vị $\sigma$, vectơ $X_\sigma = (X_{\sigma(1)}, \ldots, X_{\sigma(n)})$ có cùng phân phối với $X$, và nó có cùng mẫu đã sắp xếp. Vậy
$$ P(X \in B, \, T \in C) = \frac{1}{n!} \sum_\sigma P(X_\sigma \in B, \, T \in C) = \int_C \kappa(t, B) \, P^T(dt) . $$
Do đó mẫu đã sắp xếp là đủ cho mô hình này, một mô hình không bị trội.
:::

Hạch $\kappa(t, \cdot)$ là một phân phối trên tập $T = t$, như trong @fig:smod-orbits.

::: figure fig:smod-orbits {fig=p7-smod-orbits width=0.85 panels=2}
(a) Bốn kết quả của hai lần tung, với $1$ là mặt ngửa. Số lần ngửa chia chúng thành ba tập. Trong tập ở giữa, mỗi kết quả có xác suất có điều kiện $\frac12$. (b) Hai giá trị $x_1$ và $x_2$ từ phân phối $N(0, \sigma^2)$. Thống kê $x_1^2 + x_2^2$ không đổi trên mỗi đường tròn. Mật độ ở đó cũng không đổi, nên với mọi $\sigma$, phân phối có điều kiện trên một đường tròn là phân phối đều.
:::

## Dữ liệu mới từ thống kê

::: proposition prop:smod-simulate (Một mẫu mới từ $T$) {lean="none: Mathlib không có thống kê đủ"}
Cho $\mathcal{X}$ là một tập con Borel của $\mathbb{R}^m$, và cho $T$ là đủ với hạch $\kappa$. Khi đó có một ánh xạ đo được $r \colon \mathcal{T} \times (0, 1) \to \mathcal{X}$ với tính chất sau. Cho $U$ có phân phối đều trên $(0, 1)$, độc lập với $X$, và đặt $X' = r(T(X), U)$. Khi đó dưới mọi $P_\theta$, cặp $(X', T(X))$ có cùng phân phối với $(X, T(X))$. Nói riêng, $X'$ có phân phối $P_\theta$.
:::

::: proof
Đặt $F(t, s) = \kappa(t, \{x : J(x) \le s\})$ với $J$ từ @lem:smod-one-number cho $k = m$. Với $t$ cố định, đây là hàm phân phối của $J$ dưới $\kappa(t, \cdot)$. Gọi $q(t, u) = \inf\{s : F(t, s) \ge u\}$ là hàm phân vị của nó. Các giá trị của $J$ nằm trong $(0, 1)$, nên $0 < q(t, u) < 1$. Vì $q(t, u) \le s$ nghĩa là $F(t, s) \ge u$, ánh xạ $q$ đo được theo cặp $(t, u)$. Với $t$ cố định, $q(t, U)$ có hàm phân phối $F(t, \cdot)$ (@prop:omeas-quantile), nên $L(q(t, U))$ có phân phối $\kappa(t, \cdot)$. Đặt $r(t, u) = L(q(t, u))$ nếu điểm này nằm trong $\mathcal{X}$, còn nếu không thì lấy $r(t, u)$ là một điểm cố định của $\mathcal{X}$. Trường hợp thứ hai có xác suất $0$ với mỗi $t$. Vì $U$ độc lập với $T(X)$, định lý Tonelli (@thm:fub-tonelli) cho
$$ P_\theta(X' \in B, \, T \in C) = \int_C \mathbb{P}(r(t, U) \in B) \, P_\theta^T(dt) = \int_C \kappa(t, B) \, P_\theta^T(dt) , $$
và theo @eq:smod-sufficient, số này là $P_\theta(X \in B, T \in C)$.
:::

## Định lý phân tích nhân tử

Với một mô hình bị trội, mật độ cho thấy $T$ có đủ hay không. Chứng minh đi qua $P^*$.

::: lemma lem:smod-star (Mật độ đối với $P^*$) {lean="none: Mathlib không có thống kê đủ"}
Cho $\{P_\theta\}$ là một mô hình bị trội trên một tập con Borel $\mathcal{X}$ của $\mathbb{R}^m$, cho $P^* = \sum_j 2^{-j} P_{\theta_j}$ như trong @lem:smod-halmos-savage, và cho $T$ là một thống kê. Khi đó $T$ là đủ khi và chỉ khi với mỗi $\theta$ có một hàm đo được $g_\theta \colon \mathcal{T} \to [0, \infty)$ với
$$ \frac{dP_\theta}{dP^*} = g_\theta(T) \qquad P^*\text{-hầu chắc chắn} . $$ {#eq:smod-star}
:::

::: proof
Cho $T$ là đủ với hạch $\kappa$. Lấy @eq:smod-sufficient với mỗi $\theta_j$, nhân với $2^{-j}$ rồi cộng lại. Vậy $\kappa$ cũng là một phân phối có điều kiện chính quy của $X$ khi biết $T$ dưới $P^*$. Mọi tập $P^*$-không đáng kể đều là $P_\theta$-không đáng kể, nên $P_\theta^T \ll P^{*T}$. Gọi $g_\theta$ là một mật độ của $P_\theta^T$ đối với $P^{*T}$. Theo @thm:cexp-disintegration cho $P^*$ và hàm $g_\theta(t) \mathbf{1}_B(x)$, ta có
$$ P_\theta(B) = \int \kappa(t, B) \, g_\theta(t) \, P^{*T}(dt) = \int_B g_\theta(T) \, dP^* $$
với mọi tập đo được $B$. Đó là @eq:smod-star.

Ngược lại, cho @eq:smod-star đúng. Theo @lem:smod-regular-vector, $X$ có một phân phối có điều kiện chính quy $\kappa$ khi biết $T$ dưới $P^*$. Đây là chỗ duy nhất mà chứng minh cần một tập con Borel của $\mathbb{R}^m$. Với tập đo được $C \subseteq \mathcal{T}$, @eq:smod-star cho $P_\theta(T \in C) = \int_C g_\theta \, dP^{*T}$, nên $g_\theta$ là một mật độ của $P_\theta^T$ đối với $P^{*T}$. Lại theo @thm:cexp-disintegration
$$ \begin{aligned} P_\theta(X \in B, \, T \in C) &= \int \mathbf{1}_B(X) \mathbf{1}_C(T) \, g_\theta(T) \, dP^* \\ &= \int_C \kappa(t, B) \, g_\theta(t) \, P^{*T}(dt) = \int_C \kappa(t, B) \, P_\theta^T(dt) . \end{aligned} $$
Hạch $\kappa$ đã được chọn dưới $P^*$ trước khi có $\theta$ nào, nên nó dùng được cho mọi $\theta$.
:::

::: theorem thm:smod-factorization (Định lý phân tích nhân tử, mô hình bị trội) {lean="none: Mathlib không có thống kê đủ"}
Cho $\{P_\theta\}$ là một mô hình trên một tập con Borel $\mathcal{X}$ của $\mathbb{R}^m$ với các mật độ $p_\theta$ đối với một độ đo σ-hữu hạn $\mu$, và cho $T$ là một thống kê nhận giá trị trong $\mathcal{T}$. Khi đó $T$ là đủ khi và chỉ khi có các hàm đo được $h \colon \mathcal{X} \to [0, \infty)$ và $g_\theta \colon \mathcal{T} \to [0, \infty)$ sao cho với mỗi $\theta \in \Theta$
$$ p_\theta(x) = g_\theta(T(x)) \, h(x) \qquad \text{với } \mu\text{-hầu mọi } x . $$ {#eq:smod-factorization}
Tập ngoại lệ không đáng kể có thể phụ thuộc vào $\theta$. Hàm $h$ thì không.
:::

::: proof
Cho $P^*$ như trong @lem:smod-halmos-savage, và đặt $p^* = \frac{dP^*}{d\mu}$, nhận giá trị trong $[0, \infty)$. Quy tắc dây chuyền (@prop:radn-chain-rule) nói rằng $p_\theta = \frac{dP_\theta}{dP^*} \, p^*$ $\mu$-hầu khắp nơi. Nếu $T$ là đủ thì @eq:smod-star cho @eq:smod-factorization với $h = p^*$. Ở đây một tập ngoại lệ của $P^*$ gồm một tập $\mu$-không đáng kể và những điểm có $p^* = 0$, và tại những điểm đó cả hai vế bằng $0$.

Ngược lại, cho @eq:smod-factorization đúng. Đặt $g^*(t) = \sum_j 2^{-j} g_{\theta_j}(t)$, nhận giá trị trong $[0, \infty]$. Gộp đếm được tập không đáng kể, ta được $p^* = \sum_j 2^{-j} p_{\theta_j} = g^*(T) \, h$ $\mu$-hầu khắp nơi, với $\infty \cdot 0 = 0$. Đặt $g_\theta'(t) = g_\theta(t)/g^*(t)$ ở nơi $0 < g^*(t) < \infty$, và $g_\theta'(t) = 0$ ở những nơi khác. Ta khẳng định rằng với mỗi $\theta$
$$ p_\theta = g_\theta'(T) \, p^* \qquad \mu\text{-hầu khắp nơi} . $$ {#eq:smod-claim}
Ở nơi $0 < g^*(T) < \infty$, vế phải là $g_\theta(T) \, h = p_\theta$. Tập $\{g^*(T) = 0\}$ có $p^* = 0$ hầu khắp nơi, nên nó là một tập $P^*$-không đáng kể. Do đó nó là $P_\theta$-không đáng kể, và $p_\theta = 0$ hầu khắp nơi trên nó. Ở nơi $g^*(T) = \infty$, giá trị hữu hạn của $p^*$ buộc $h = 0$ hầu khắp nơi, nên $p_\theta = g_\theta(T) \, h = 0$. Khẳng định được chứng minh. Theo @eq:smod-claim, $P_\theta(B) = \int_B g_\theta'(T) \, dP^*$ với mọi $B$, và $T$ là đủ theo @lem:smod-star.
:::

P2 chứng minh điều này cho các không gian đếm được (@thm:pest-factorization).

::: example ex:smod-uniform-interval (Hai số cho một tham số)
Cho $X_1, \ldots, X_n$ là một mẫu từ phân phối đều trên $(\theta - \frac12, \theta + \frac12)$, với $\theta \in \mathbb{R}$. Đối với độ đo Lebesgue trên $\mathbb{R}^n$, mật độ là
$$ p_\theta(x) = \mathbf{1}\big\{ x_{(n)} - \tfrac12 < \theta < x_{(1)} + \tfrac12 \big\} . $$ {#eq:smod-interval-density}
Vậy $T(x) = (x_{(1)}, x_{(n)})$ là đủ, với $h = 1$.
:::

::: pitfall pit:smod-larger-model (Đủ cho mô hình nào?)
Với một mẫu từ $N(\theta, 1)$, tổng $\sum_i X_i$ là đủ, vì $\sum_i (x_i - \theta)^2 = \sum_i x_i^2 - 2\theta \sum_i x_i + n\theta^2$ và chỉ có số hạng ở giữa chứa cả $x$ và $\theta$. Bây giờ cho phương sai cũng chưa biết. Khi biết tổng, phân phối của $\sum_i (X_i - \bar X)^2$ phụ thuộc vào $\sigma$, nên với $n \ge 2$ tổng không đủ trong mô hình lớn hơn.
:::

::: check chk:smod-sufficiency
1. Cho $X_1, \ldots, X_n$ là một mẫu từ $N(m, \sigma^2)$ với cả hai tham số chưa biết. Tìm một thống kê đủ có hai thành phần, và các hàm $g_\theta$ và $h$.
2. Thống kê $T(x) = x$ có đủ không? Hạch của nó là gì, và @prop:smod-simulate cho điều gì?
3. Cho mô hình chỉ có một phân phối, $N(0, 1)$, và cho $T$ là hằng. Chứng minh rằng $T$ là đủ. Mật độ nào là một hàm của $T$: mật độ đối với $P^*$ hay mật độ đối với độ đo Lebesgue?
:::
