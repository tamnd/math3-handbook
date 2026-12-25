---
title: "Các phép toán"
source: content/N8-fourier-analysis/08-tempered-distributions/03-tdis-operations.md
source_hash: "e74c705e"
translator: agent
reviewed_by: ""
---

Đạo hàm của hàm dấu là gì? Với một hàm khả vi $g$ có độ tăng đa thức và $g'$ cũng cùng loại, tích phân từng phần cho $\int g' \varphi = -\int g \varphi'$. Vế phải không cần đạo hàm của $g$. Với $g = \operatorname{sgn}$ nó là
$$ -\int_0^\infty \varphi'(x) \, dx + \int_{-\infty}^0 \varphi'(x) \, dx = 2 \varphi(0) . $$ {#eq:tdis-sign-derivative}
Vậy đạo hàm của $\operatorname{sgn}$ hẳn phải là $2\delta$. Mọi phép toán trên $\mathcal{S}'(\mathbb{R}^n)$ đều đến từ khuôn mẫu này.

## Chuyển phép toán sang hàm thử

Cho $A : \mathcal{S}(\mathbb{R}^n) \to \mathcal{S}(\mathbb{R}^n)$ tuyến tính, và giả sử với mỗi $N$ có $C$ và $M$ với $q_N(A\varphi) \le C q_M(\varphi)$ với mọi $\varphi$. Nếu $T$ ôn hòa với cận $|T(\varphi)| \le C' q_N(\varphi)$, thì $|T(A \varphi)| \le C C' q_M(\varphi)$. Vậy $\varphi \mapsto T(A\varphi)$ lại ôn hòa. Ta dùng bốn ánh xạ $A$.

::: proposition prop:tdis-operations (Đạo hàm, tích, tịnh tiến, ánh xạ tuyến tính) {lean="none: Mathlib has derivatives and products with functions of temperate growth, but not translations and linear changes of variables of tempered distributions"}
Cho $T \in \mathcal{S}'(\mathbb{R}^n)$, cho $\beta$ là một đa chỉ số, $g$ một hàm tăng ôn hòa, $h \in \mathbb{R}^n$, và $B$ một ma trận thực $n \times n$ khả nghịch. Các đối tượng sau là phân bố ôn hòa.

1. Đạo hàm $\partial^\beta T$, với $(\partial^\beta T)(\varphi) = (-1)^{|\beta|} \, T(\partial^\beta \varphi)$.
2. Tích $g T$, với $(g T)(\varphi) = T(g \varphi)$.
3. Bản tịnh tiến $T(\cdot - h)$, ánh xạ $\varphi$ tới $T(\varphi(\cdot + h))$.
4. Hợp thành $T(B \, \cdot)$, ánh xạ $\varphi$ tới $|\det B|^{-1} \, T(\varphi(B^{-1} \, \cdot))$.

Nếu $T$ là một hàm $f$ như trong phần 1 của @prop:tdis-examples, các phần 2 đến 4 cho các hàm $gf$, $f(x - h)$ và $f(Bx)$. Nếu $f$ thuộc lớp $C^1$, và $f$ và $\partial_j f$ bị chặn bởi các đa thức, thì phần 1 cho hàm $\partial_j f$. Hơn nữa $\partial_j (g T) = (\partial_j g) \, T + g \, \partial_j T$.
:::

::: proof
Ta kiểm tra cận cho mỗi $A$. Với $\partial^\beta$, $q_N(\partial^\beta \varphi) \le q_{N + |\beta|}(\varphi)$. Với phép nhân, quy tắc Leibniz và @eq:tdis-temperate chặn $|x^\alpha \partial^\beta(g \varphi)|$ bởi một tổng hữu hạn các số hạng $C (1 + |x|^2)^{m + |\alpha|} |\partial^\gamma \varphi|$ với $\gamma \le \beta$, và @eq:tdis-weight chặn các số hạng này bởi $C' q_M(\varphi)$. Với phép tịnh tiến, $x^\alpha = ((x + h) - h)^\alpha$ là một đa thức của $x + h$. Vậy các nửa chuẩn của $\varphi(\cdot + h)$ bị chặn bởi các nửa chuẩn của $\varphi$. Với $B$, quy tắc dây chuyền và $|x| \le \lVert B \rVert \, |B^{-1} x|$ cho cận.

Nếu $T = f$ là một hàm, phần 2 là @eq:tdis-function, và các phần 3 và 4 là các phép đổi biến. Trong phần 1, $\int \partial_j (f \varphi) \, dx = 0$, vì $f \varphi$ và đạo hàm của nó theo $x_j$ khả tích. Điều này cho $-\int f \, \partial_j \varphi = \int (\partial_j f) \, \varphi$. Cuối cùng, $(\partial_j (gT))(\varphi) = -T(g \, \partial_j \varphi) = -T(\partial_j(g \varphi)) + T((\partial_j g) \varphi)$, và đây là quy tắc tích.
:::

Trên $C_c^\infty(\mathbb{R}^n)$ đạo hàm này là đạo hàm của @def:lcvx-derivative. Theo @eq:tdis-sign-derivative, $\operatorname{sgn}' = 2\delta$ trong $\mathcal{S}'(\mathbb{R})$. Đây là bốn tích trên $\mathbb{R}$:
$$ x \, \delta = 0 , \qquad x \, \delta' = -\delta , \qquad x \operatorname{pv} \tfrac1x = 1 , \qquad g \, \delta_a = g(a) \, \delta_a . $$ {#eq:tdis-products}
Với tích thứ hai, $(x \delta')(\varphi) = -(x\varphi)'(0) = -\varphi(0)$. Với tích thứ ba, $\operatorname{pv} \frac1x$ tại $x \varphi$ là $\int_0^\infty (\varphi(x) + \varphi(-x)) \, dx = \int \varphi$.

Chỉ các hàm tăng ôn hòa mới được phép nhân. Nếu có một phép nhân kết hợp và giao hoán với các quy tắc @eq:tdis-products, thì $(\delta \cdot x) \cdot \operatorname{pv} \frac1x = 0$, trong khi $\delta \cdot (x \cdot \operatorname{pv} \frac1x) = \delta$.

## Tích chập với một hàm Schwartz

Với một hàm $f$ và $\varphi \in \mathcal{S}(\mathbb{R}^n)$, tích chập là $\int f(y) \varphi(x - y) \, dy$, tức giá trị của $f$ tại hàm thử $y \mapsto \varphi(x - y)$. Với $T \in \mathcal{S}'(\mathbb{R}^n)$ ta định nghĩa, như trong N7,
$$ (T * \varphi)(x) = T\big( \varphi(x - \cdot) \big) , \qquad x \in \mathbb{R}^n . $$ {#eq:tdis-convolution}
Chẳng hạn $\delta_a * \varphi = \varphi(\cdot - a)$. Ta viết $\tilde \varphi(y) = \varphi(-y)$.

::: proposition prop:tdis-convolution-smooth (Tích chập là hàm trơn) {lean="none: Mathlib has no convolution of a tempered distribution with a Schwartz function"}
Cho $T \in \mathcal{S}'(\mathbb{R}^n)$ và $\varphi \in \mathcal{S}(\mathbb{R}^n)$.

1. Hàm $T * \varphi$ có đạo hàm mọi cấp và là hàm tăng ôn hòa. Với mỗi $\beta$, $\partial^\beta (T * \varphi) = T * \partial^\beta \varphi = (\partial^\beta T) * \varphi$.
2. Với tư cách một phân bố ôn hòa, $(T * \varphi)(\psi) = T(\tilde \varphi * \psi)$ với mọi $\psi \in \mathcal{S}(\mathbb{R}^n)$.
:::

::: proof
Phần 1. Cho $|T(\theta)| \le C q_N(\theta)$ với $\theta \in \mathcal{S}(\mathbb{R}^n)$. Vì $1 + |y| \le (1 + |x|)(1 + |x - y|)$, với $|\alpha| \le N$ ta có
$$ |y^\alpha| \le (1 + |x|)^N (1 + |x - y|)^N . $$ {#eq:tdis-shift}
Do đó $q_N(\varphi(x - \cdot)) \le C' (1 + |x|)^N q_{2N}(\varphi)$, theo @eq:tdis-weight, và
$$ |(T * \varphi)(x)| \le C'' \, (1 + |x|)^N q_{2N}(\varphi) . $$ {#eq:tdis-growth}
Với đạo hàm theo hướng $e_j$, cho $0 < |t| \le 1$ và
$$ \theta_t(y) = \tfrac1t \big( \varphi(x + t e_j - y) - \varphi(x - y) \big) - \partial_j \varphi(x - y) . $$
Theo công thức Taylor, $|\partial^\gamma \theta_t(y)| \le 2|t| \, \sup_{|r| \le 1} |\partial_j^2 \partial^\gamma \varphi(x - y + r e_j)|$. Cùng với @eq:tdis-shift, điều này cho $q_N(\theta_t) \le C''' |t| (1 + |x|)^N q_{2N + 2}(\varphi)$, và đại lượng này dần tới $0$ cùng với $t$. Vậy $T(\theta_t) \to 0$, tức là $\partial_j (T * \varphi)(x)$ tồn tại và bằng $(T * \partial_j \varphi)(x)$. Theo @eq:tdis-growth cho $\partial_j \varphi$ thay cho $\varphi$, và bằng quy nạp theo cấp, mọi đạo hàm tồn tại và tăng nhiều nhất như $(1 + |x|)^N$. Cuối cùng $\partial_{y_j} \big( \varphi(x - y) \big) = -(\partial_j \varphi)(x - y)$ cho $(\partial_j T) * \varphi = T * \partial_j \varphi$.

Phần 2. Ta phải đưa $T$ ra ngoài tích phân $\int T(\varphi(x - \cdot)) \, \psi(x) \, dx$. Với $t > 0$ đặt
$$ S_t(y) = t^n \sum_{k \in \mathbb{Z}^n} \psi(t k) \, \varphi(t k - y) , $$
một tổng Riemann cho $\int \psi(x) \varphi(x - y) \, dx = (\tilde \varphi * \psi)(y)$. Với $\alpha$ và $\beta$ cố định, xét $F_y(x) = y^\alpha \partial_y^\beta \big( \psi(x) \varphi(x - y) \big)$. Theo @eq:tdis-shift và sự giảm của $\psi$, $|F_y(x)|$ và $|\nabla_x F_y(x)|$ không vượt quá $M (1 + |x|^2)^{-n}$, với $M$ không phụ thuộc vào $y$. Vậy chuỗi cho $S_t$ hội tụ theo mỗi nửa chuẩn. Trên một hình lập phương cạnh $t \le 1$, các giá trị của $F_y$ khác nhau nhiều nhất là $\sqrt n \, t$ nhân với gradient lớn nhất. Tổng trên các hình lập phương cho $\lVert S_t - \tilde \varphi * \psi \rVert_{\alpha, \beta} \le C M t$. Do đó $S_t \to \tilde \varphi * \psi$ trong $\mathcal{S}(\mathbb{R}^n)$, và
$$ T(\tilde \varphi * \psi) = \lim_{t \to 0} T(S_t) = \lim_{t \to 0} t^n \sum_k \psi(tk) \, (T * \varphi)(tk) = \int \psi \, (T * \varphi) \, dx . $$
Bước cuối đúng vì $\psi \, (T * \varphi)$ nằm trong $\mathcal{S}(\mathbb{R}^n)$, theo phần 1.
:::

## Hội tụ yếu-sao

Như với đối ngẫu của một không gian định chuẩn (@def:wtop-weak-star), tôpô yếu-sao của $\mathcal{S}'(\mathbb{R}^n)$ là tôpô có các tập mở là hợp của các tập
$$ V(T; \varphi_1, \dots, \varphi_r; \varepsilon) = \{ S \in \mathcal{S}'(\mathbb{R}^n) : |S(\varphi_i) - T(\varphi_i)| < \varepsilon \text{ với } i = 1, \dots, r \} , $$ {#eq:tdis-weak-star}
với $T \in \mathcal{S}'(\mathbb{R}^n)$, $\varphi_1, \dots, \varphi_r \in \mathcal{S}(\mathbb{R}^n)$ và $\varepsilon > 0$. Một dãy hay một lưới $T_k$ hội tụ tới $T$ trong tôpô này khi và chỉ khi $T_k(\varphi) \to T(\varphi)$ với mọi $\varphi \in \mathcal{S}(\mathbb{R}^n)$. Ta viết $T_k \to T$ trong $\mathcal{S}'(\mathbb{R}^n)$.

Theo @eq:tdis-gauss-limit, $G_\delta \to \delta_0$ trong $\mathcal{S}'(\mathbb{R})$ khi $\delta \to 0$. Theo bổ đề Riemann-Lebesgue (@thm:ftr-riemann-lebesgue), $e^{2\pi i k x} \to 0$ khi $k \to \infty$, dù mọi hàm này có giá trị tuyệt đối $1$. Nếu $g_k \to g$ hầu khắp nơi và $|g_k| \le G$ với một $G$ cố định như trong phần 1 của @prop:tdis-examples, thì $g_k \to g$ trong $\mathcal{S}'(\mathbb{R}^n)$, theo định lý hội tụ bị trội.

Các phép toán của @prop:tdis-operations giữ nguyên giới hạn: nếu $T_k \to T$, thì $T_k(A \varphi) \to T(A \varphi)$ với mỗi $\varphi$. Vậy $\partial^\beta T_k \to \partial^\beta T$ luôn đúng. Với các hàm, sự hội tụ của $g_k$ không nói gì về $g_k'$. Trong $\mathcal{S}'$ thì có.

::: check chk:tdis-operations
1. Tính $x^2 \delta''$ trên $\mathbb{R}$.
2. Với $t > 0$, chứng tỏ rằng hợp thành $\delta(t \, \cdot)$ trên $\mathbb{R}^n$ là $t^{-n} \delta$.
3. $T * \varphi$ là gì khi $T = 1$, và khi $T = x$ trên $\mathbb{R}$?
:::
