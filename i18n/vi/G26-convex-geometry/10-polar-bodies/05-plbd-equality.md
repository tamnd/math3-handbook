---
title: "Trường hợp dấu bằng xảy ra"
source: content/G26-convex-geometry/10-polar-bodies/05-plbd-equality.md
source_hash: "429c1f48"
translator: agent
reviewed_by: ""
---

Hình cầu đạt đến cận của @thm:plbd-blaschke-santalo, và theo phần 5 của @thm:plbd-santalo-point, mỗi ellipsoid cũng đạt đến cận này. Trong mục này ta chứng minh rằng không có vật thể nào khác đạt đến nó.

Chứng minh của trường hợp dấu bằng xảy ra có bốn phần.

- Nếu $\mathcal{P}(K) = \kappa_n^2$, thì mỗi bước của @prop:plbd-steiner-step giữ nguyên $M$. Các trường hợp dấu bằng xảy ra trong @lem:plbd-one-dimensional và trong bất đẳng thức Brunn-Minkowski làm cho $K$ đối xứng, và làm cho các thiết diện của $K^\circ$ đối xứng tâm.
- Trong mặt phẳng điều này không cho thông tin nào, vì mỗi thiết diện là một đoạn thẳng. Thay vào đó, một biến phân của $K$ cho một phương trình vi phân cho $h_K$, và các nghiệm của nó là các hình elip.
- Với $n \ge 3$, một vật thể đối xứng có các thiết diện đối xứng tâm thì có một phép đối xứng tuyến tính cho mỗi hướng.
- Các phép đối xứng này giữ nguyên ellipsoid John của vật thể, và điều đó buộc vật thể là một ellipsoid.

## Tính đối xứng

::: proposition prop:plbd-equality-symmetric (Dấu bằng kéo theo tính đối xứng) {lean="none: Mathlib không có tích thể tích"}
Cho $n \ge 2$, và cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi có điểm trong, với $s(K) = 0$ và $\mathcal{P}(K) = \kappa_n^2$. Đặt $L = K^\circ$. Khi đó $K = -K$, $L = -L$, và mỗi thiết diện của $L$ cắt bởi một siêu phẳng gặp $\operatorname{int} L$ đều đối xứng tâm.
:::

::: proof
Cố định một vectơ đơn vị $u$, và dùng các ký hiệu trong chứng minh của @prop:plbd-steiner-step. Chứng minh đó cho $M(\operatorname{St}_u K) \ge \Phi_K(z) \ge M(K)$. Theo @thm:plbd-blaschke-santalo cho $\operatorname{St}_u K$ và phần 2 của @prop:isym-steiner,
$$ M(\operatorname{St}_u K) \le \frac{\kappa_n^2}{\operatorname{vol}(\operatorname{St}_u K)} = \frac{\kappa_n^2}{\operatorname{vol}(K)} = M(K) . $$
Vậy $\Phi_K(z) = M(K)$, và $z = s(K) = 0$ theo phần 3 của @thm:plbd-santalo-point. Do đó $L = K^\circ$ là vật thể trong bước 3 của chứng minh đó, và $\int_0^\infty F = \frac12 \operatorname{vol}(L') = \frac12 \operatorname{vol}(L) = A$. Phần 2 của @lem:plbd-one-dimensional cho $a_0 = b_0$ và $f = g$.

Với $0 < t < a_0$, bước 3 với $t_1 = t_2 = t$ cho $D(t) \subseteq L'(t)$, trong đó $D(t) = \frac12 L(t) + \frac12 L(-t)$. Gọi $d(t)$ là thể tích $(n - 1)$ chiều của $D(t)$. Theo phần 2 của @cor:brmk-measurable và $f = g$, ta có $F(t) \ge d(t) \ge f(t)$. Vì $\int_0^\infty F = \int_0^\infty f$ hữu hạn, $F = f$ hầu khắp nơi, nên $d = f$ hầu khắp nơi trên $(0, a_0)$. Vì $L$ lồi, $D((1 - \lambda) t + \lambda t') \supseteq (1 - \lambda) D(t) + \lambda D(t')$. Vậy $d^{1/(n-1)}$ lõm theo bất đẳng thức Brunn-Minkowski, và $f^{1/(n-1)}$ lõm theo @thm:brmk-sections. Cả hai liên tục trên $(0, a_0)$ theo @thm:cbod-lipschitz, nên $d = f$ trên toàn bộ $(0, a_0)$. Đây là trường hợp dấu bằng xảy ra của bất đẳng thức Brunn-Minkowski. Theo @thm:brmk-equality khi $n \ge 3$, và vì hai đoạn thẳng có cùng độ dài là ảnh tịnh tiến của nhau khi $n = 2$, ta có $L(-t) = L(t) + w(t)$ với một vectơ $w(t) \in u^\perp$.

Tiếp theo ta chứng minh $L = -L$. Cho $k$ là một số lẻ. Theo @thm:fub-tonelli và $f = g$,
$$ \int_L \langle x, u \rangle^k \, dx = \int_0^{a_0} t^k \big( f(t) - g(t) \big) \, dt = 0 . $$
Điều này đúng với mỗi vectơ đơn vị $u$, và do tính thuần nhất, với mỗi $u \in \mathbb{R}^n$. Đặt $u = s_1 e_1 + \dots + s_n e_n$. Khi đó, với các đa chỉ số $\alpha$,
$$ 0 = \int_L \langle x, u \rangle^k \, dx = \sum_{|\alpha| = k} \frac{k!}{\alpha!} \, s^\alpha \int_L x^\alpha \, dx \qquad \text{với mọi } s \in \mathbb{R}^n . $$
Đạo hàm $\partial^\alpha$ tại $s = 0$ làm mất mọi số hạng trừ một số hạng, và cho $k! \int_L x^\alpha \, dx = 0$. Vậy mỗi đơn thức bậc lẻ có tích phân trên $L$ bằng $0$. Mỗi đa thức $q$ là một tổng các đơn thức bậc chẵn và bậc lẻ, và các đơn thức bậc lẻ đổi dấu qua $x \mapsto -x$. Vậy $\int_L q(x) \, dx = \int_L q(-x) \, dx = \int_{-L} q(x) \, dx$.

Cho $L \subseteq RB$. Các đa thức lập thành một đại số con của $C(RB)$ tách điểm và chứa các hằng số. Theo @thm:sw-stone-weierstrass chúng trù mật, nên $\int_L \psi = \int_{-L} \psi$ với mỗi hàm liên tục $\psi$ trên $RB$. Giả sử có một điểm $x \in L$ không nằm trong $-L$. Theo phần 4 của @prop:cvxh-closure, có những điểm của $\operatorname{int} L$ gần $x$ tùy ý, nên có một hình cầu mở $U \subseteq \operatorname{int} L$ không cắt tập đóng $-L$. Một hàm liên tục $\psi \ge 0$ dương tại tâm của $U$ và bằng $0$ ngoài $U$ cho $\int_L \psi > 0 = \int_{-L} \psi$. Điều này sai, nên $L = -L$.

Cuối cùng, $K = L^\circ = (-L)^\circ = -K$ theo @thm:plbd-bipolar và @prop:plbd-polar-rules. Một siêu phẳng $\{ \langle x, u \rangle = t \}$ với $t \ge 0$ gặp $\operatorname{int} L$ thì có $t < h_L(u) = a_0$. Khi $t = 0$, $L(0) = -L(0)$ đối xứng qua $0$. Khi $0 < t < a_0$, đẳng thức $L(-t) = -L(t)$ cho $-L(t) = L(t) + w(t)$, nên $L(t)$ đối xứng qua điểm $-w(t)/2$.
:::

## Mặt phẳng

Trong phần này $n = 2$, $u_\theta = (\cos\theta, \sin\theta)$, $h(\theta) = h_K(u_\theta)$, và $J$ là phép quay góc $\pi/2$. Ta coi các độ đo trên $S^1$ là các độ đo theo góc $\gamma$. Một độ đo $\nu$ là chẵn nếu $\nu(E + \pi) = \nu(E)$ với mọi tập Borel $E$.

::: lemma lem:plbd-plane-segments (Hai tính chất trên đường tròn) {lean="none: Mathlib không có độ đo diện tích của vật thể lồi"}

1. Cho $K = -K$ là một vật thể lồi trong $\mathbb{R}^2$. Khi đó $h_K(x) = \frac14 \int_{S^1} |\langle x, Jv \rangle| \, dS_K(v)$ với mọi $x \in \mathbb{R}^2$.

2. Cho $\nu = \nu_1 - \nu_2$, trong đó $\nu_1$, $\nu_2$ là các độ đo Borel hữu hạn trên $S^1$, và đặt $g(\theta) = \int |\cos(\theta - \gamma)| \, d\nu(\gamma)$. Cho $I$ là một cung mở, hoặc toàn bộ $S^1$, sao cho trên các cung $I + \frac\pi2$ và $I - \frac\pi2$ ta có $\nu = q \, d\gamma$ với một hàm liên tục $q$. Khi đó $g$ khả vi liên tục hai lần trên $I$, và
$$ g''(\theta) + g(\theta) = 2 \big( q(\theta + \tfrac\pi2) + q(\theta - \tfrac\pi2) \big) \qquad (\theta \in I) . $$ {#eq:plbd-g}
:::

Với $\nu = d\gamma$, hàm $g$ là hằng số $\int_0^{2\pi} |\cos t| \, dt = 4$, và @eq:plbd-g trở thành $4 = 2(1 + 1)$.

::: proof
Phần 1. Cho $w$ là một vectơ đơn vị và $u = J^{-1} w$. Hình chiếu $K | u^\perp$ là một đoạn thẳng trên đường thẳng $\mathbb{R} w$, có độ dài $h_K(w) + h_K(-w) = 2 h_K(w)$, vì $K = -K$. Theo phần 1 của @thm:mixv-cauchy, $2 h_K(w) = \frac12 \int |\langle u, v \rangle| \, dS_K(v)$, và $\langle u, v \rangle = \langle Ju, Jv \rangle = \langle w, Jv \rangle$. Cả hai vế của khẳng định đều thuần nhất dương, nên nó đúng với mọi $x$.

Phần 2. Cố định $\theta \in I$. Trên cung $A_\theta = (\theta - \frac\pi2, \theta + \frac\pi2)$ ta có $\cos(\theta - \gamma) > 0$, và ngoài cung này $\cos(\theta - \gamma) \le 0$. Vậy $g(\theta) = G(\theta) - \int \cos(\theta - \gamma) \, d\nu(\gamma)$ với
$$ G(\theta) = 2 \cos\theta \, C(\theta) + 2 \sin\theta \, S(\theta) , \qquad C(\theta) = \int_{A_\theta} \cos\gamma \, d\nu(\gamma) , \quad S(\theta) = \int_{A_\theta} \sin\gamma \, d\nu(\gamma) . $$
Tích phân cuối là $a_1 \cos\theta + b_1 \sin\theta$ với các hằng số $a_1$ và $b_1$, và hàm này thỏa mãn $y'' + y = 0$. Với $\theta < \theta'$ trong $I$, các cung $A_{\theta'}$ và $A_\theta$ sai khác nhau ở các cung giữa $\theta \pm \frac\pi2$ và $\theta' \pm \frac\pi2$, nơi $\nu = q \, d\gamma$ không có nguyên tử. Vậy
$$ C(\theta') - C(\theta) = \int_{\theta + \pi/2}^{\theta' + \pi/2} q(\gamma) \cos\gamma \, d\gamma - \int_{\theta - \pi/2}^{\theta' - \pi/2} q(\gamma) \cos\gamma \, d\gamma , $$
và theo định lý cơ bản của giải tích, $C' = -\sin\theta \, Q$, trong đó $Q(\theta) = q(\theta + \frac\pi2) + q(\theta - \frac\pi2)$. Tương tự, $S' = \cos\theta \, Q$. Các số hạng chứa $Q$ triệt tiêu nhau trong $G'$, nên $G' = -2 \sin\theta \, C + 2 \cos\theta \, S$, và khi đó $G'' = -G + 2 (\sin^2\theta + \cos^2\theta) Q = -G + 2Q$. Điều này cho @eq:plbd-g, và $g'' = 2Q - g$ liên tục.
:::

::: proposition prop:plbd-equality-plane (Dấu bằng trong mặt phẳng) {lean="none: Mathlib không có tích thể tích"}
Cho $K = -K$ là một vật thể lồi trong $\mathbb{R}^2$ có điểm trong, với $\operatorname{vol}(K) \operatorname{vol}(K^\circ) = \pi^2$. Khi đó $K$ là một hình elip có tâm $0$.
:::

Đây là kế hoạch của chứng minh.

- Một biến phân $K + \varepsilon N$ cho một độ đo có dấu $\nu$ với $\int h_N \, d\nu \ge 0$ cho mỗi vật thể đối xứng $N$.
- Lấy $N$ là các đoạn thẳng và dùng phần 1 của @lem:plbd-plane-segments, ta được $\int |\cos(\theta - \gamma)| \, d\nu(\gamma) = 0$ với mọi $\theta$.
- Khi đó các hệ số Fourier cho $\nu = 0$, tức là $S_K = c \, h^{-3} \, d\gamma$.
- Phần 2 của @lem:plbd-plane-segments chuyển điều này thành $h'' + h = c \, h^{-3}$, và ta giải phương trình này.

::: proof
Bước 1. Cho $N = -N$ là một vật thể lồi và $\varepsilon > 0$. Vật thể $K + \varepsilon N$ đối xứng, nên điểm Santaló của nó là $0$, và @thm:plbd-blaschke-santalo cho
$$ E(\varepsilon) = \operatorname{vol}(K + \varepsilon N) \operatorname{vol}((K + \varepsilon N)^\circ) \le \pi^2 = E(0) . $$
Theo @thm:mixv-polynomial và phần 1 của @thm:mixv-area-measure, $\operatorname{vol}(K + \varepsilon N) = \operatorname{vol}(K) + \varepsilon \int h_N \, dS_K + \varepsilon^2 \operatorname{vol}(N)$. Theo phần 4 của @prop:plbd-radial, $\operatorname{vol}((K + \varepsilon N)^\circ) = \frac12 \int_0^{2\pi} (h + \varepsilon h_N)^{-2} \, d\gamma$, và @thm:mct-parameter-derivative cho đạo hàm $-\int h_N h^{-3} \, d\gamma$ tại $\varepsilon = 0$, vì $h$ có một cận dưới dương. Vậy $E'(0) \le 0$ cho
$$ \int h_N \, d\nu \ge 0 , \qquad \nu = c \, h^{-3} \, d\gamma - S_K , \quad c = \frac{\operatorname{vol}(K)}{\operatorname{vol}(K^\circ)} . $$
Với $N = K$, tích phân này bằng $c \int h^{-2} \, d\gamma - \int h \, dS_K = 2c \operatorname{vol}(K^\circ) - 2 \operatorname{vol}(K) = 0$. Với đoạn thẳng $N = [-v, v]$ ta có $h_N(x) = |\langle x, v \rangle|$. Vậy $g(v) = \int |\langle x, v \rangle| \, d\nu(x) \ge 0$ với mọi $v$, và $g$ liên tục theo @thm:mct-dominated. Theo phần 1 của @lem:plbd-plane-segments và @thm:fub-tonelli cho hai phần của $\nu$,
$$ 0 = \int h_K \, d\nu = \frac14 \int g(Jv) \, dS_K(v) . $$
Vậy $g = 0$ trên $\Sigma = J(\operatorname{supp} S_K)$, trong đó $\operatorname{supp} S_K$ là tập đóng gồm các $v$ sao cho mọi lân cận của $v$ đều có độ đo dương.

Bước 2. Quy tắc 4 của @thm:mixv-rules với $-I$ và tính duy nhất trong @thm:mixv-area-measure chứng tỏ $S_{-K}$ là ảnh của $S_K$ qua $v \mapsto -v$. Vì $K = -K$, các độ đo $S_K$ và $\nu$ là chẵn, và $\Sigma$ cũng đối xứng như vậy. Khối lượng của $S_K$ dương theo phần 3 của @thm:mixv-area-measure và quy tắc 6 của @thm:mixv-rules, vì $K$ chứa một hình tròn, nên $\Sigma \ne \varnothing$. Giả sử $\Sigma \ne S^1$, và gọi $I = (\alpha, \beta)$ là một cung của phần bù với $\alpha, \beta \in \Sigma$. Nếu $\beta - \alpha > \pi$, thì $\alpha + \pi \in I \cap \Sigma$, điều này không thể xảy ra, nên $\beta - \alpha \le \pi$. Trên các cung $I \pm \frac\pi2$, độ đo $S_K$ bằng $0$, nên ở đó $\nu = q \, d\gamma$ với $q = c \, h^{-3} > 0$. Theo phần 2 của @lem:plbd-plane-segments, $g'' + g = 2Q > 0$ trên $I$, và $g''$ bị chặn trên đó. Vậy $g'$ có giới hạn tại $\alpha$ và tại $\beta$, và lấy tích phân từng phần hai lần với $g(\alpha) = g(\beta) = 0$ ta được
$$ 0 < \int_\alpha^\beta (g'' + g)(\theta) \sin(\theta - \alpha) \, d\theta = g'(\beta^-) \sin(\beta - \alpha) . $$
Khi $\beta - \alpha = \pi$, vế phải bằng $0$. Khi $\beta - \alpha < \pi$, bất đẳng thức cho $g'(\beta^-) > 0$, nhưng $g \ge 0$ trên $I$ và $g(\beta) = 0$ cho $g'(\beta^-) \le 0$ theo định lý giá trị trung bình. Cả hai trường hợp đều sai, nên $\Sigma = S^1$ và $g = 0$.

Bước 3. Cho $k \ge 0$ là một số nguyên. Theo @thm:fub-tonelli và phép thế $\theta = \gamma + t$,
$$ 0 = \int_0^{2\pi} g(\theta) \cos(k\theta) \, d\theta = c_k \int \cos(k\gamma) \, d\nu(\gamma) , \qquad c_k = \int_0^{2\pi} |\cos t| \cos(kt) \, dt , $$
vì $\int_0^{2\pi} |\cos t| \sin(kt) \, dt = 0$. Điều tương tự đúng với $\sin(k\theta)$ và $\sin(k\gamma)$. Với $k = 2m$,
$$ c_{2m} = 4 \int_0^{\pi/2} \cos t \cos(2mt) \, dt = 2 \Big( \frac{(-1)^m}{2m + 1} - \frac{(-1)^m}{2m - 1} \Big) = \frac{4 (-1)^{m+1}}{4m^2 - 1} \ne 0 , $$
và chương trình của chúng tôi cho $c_2 = 1.333333 = 4/3$. Với $k$ lẻ, các tích phân bằng $0$ vì $\nu$ chẵn và $\cos(k(\gamma + \pi)) = -\cos(k\gamma)$. Vậy $\int p \, d\nu = 0$ với mỗi đa thức lượng giác $p$. Các đa thức này lập thành một đại số con trù mật của $C(S^1)$ theo @thm:sw-stone-weierstrass, nên $\int \psi \, d\nu_1 = \int \psi \, d\nu_2$ với $\nu_1 = c \, h^{-3} \, d\gamma$, $\nu_2 = S_K$ và mỗi hàm liên tục $\psi$. Với một tập đóng $C$, các hàm $\max(0, 1 - j \operatorname{dist}(\cdot, C))$ giảm dần tới hàm chỉ thị của $C$, nên $\nu_1(C) = \nu_2(C)$ theo @thm:mct-dominated. Các tập đóng lập thành một $\pi$-hệ sinh ra các tập Borel, và @thm:salg-uniqueness cho $S_K = c \, h^{-3} \, d\gamma$.

Bước 4. Theo phần 1 của @lem:plbd-plane-segments, $h(\theta) = \frac14 \int |\cos(\theta - \frac\pi2 - \gamma)| \, dS_K(\gamma)$. Phần 2 với $\nu = S_K = q \, d\gamma$ trên toàn bộ $S^1$ chứng tỏ $h$ khả vi liên tục hai lần, với
$$ h'' + h = \tfrac14 \cdot 2 \big( q(\theta) + q(\theta - \pi) \big) = c \, h^{-3} , $$
vì $q$ chẵn. Khi đó $(h'^2 + h^2 + c h^{-2})' = 2h' (h'' + h - c h^{-3}) = 0$, nên $h'^2 + h^2 + c h^{-2} = e$ với một hằng số $e$. Hàm $y = h^2$ thỏa mãn $y'' = 2h'^2 + 2h h'' = 2h'^2 + 2c h^{-2} - 2h^2 = 2e - 4y$. Theo @thm:sin-cos-ode, áp dụng cho $x \mapsto y(x/2) - e/2$,
$$ h(\theta)^2 = a + b \cos 2(\theta - \theta_0) = (a + b) \cos^2(\theta - \theta_0) + (a - b) \sin^2(\theta - \theta_0) $$
với các hằng số $a$, $b \ge 0$ và $\theta_0$, và $a - b = h(\theta_0 + \frac\pi2)^2 > 0$. Gọi $T$ là ánh xạ đối xứng có các vectơ riêng $u_{\theta_0}$, $u_{\theta_0 + \pi/2}$ và các trị riêng $\sqrt{a + b}$, $\sqrt{a - b}$. Theo phần 3 của @prop:cbod-support-rules, $h_{TB}(x) = |Tx|$, và $|T u_\theta|^2 = h(\theta)^2$. Vậy $K = TB$ theo phần 4 của @prop:cbod-support-rules.
:::

## Số chiều cao hơn

Với $n \ge 3$, các thiết diện của $K^\circ$ cho thông tin. Hình lập phương cho thấy chúng loại trừ điều gì: mặt phẳng $x_1 + x_2 + x_3 = 1$ cắt $[-1, 1]^3$ theo tam giác có các đỉnh $(1, 1, -1)$, $(1, -1, 1)$ và $(-1, 1, 1)$, và một tam giác không có tâm đối xứng.

::: theorem thm:plbd-symmetric-sections (Các vật thể có thiết diện đối xứng) {lean="none: Mathlib không có ellipsoid"}
Cho $n \ge 3$, và cho $L = -L$ là một vật thể lồi trong $\mathbb{R}^n$ có điểm trong. Giả sử mỗi thiết diện của $L$ cắt bởi một siêu phẳng gặp $\operatorname{int} L$ đều đối xứng tâm. Khi đó $L$ là một ellipsoid có tâm $0$.
:::

Đây là kế hoạch của chứng minh.

- Bước 1: các thiết diện của $L$ cắt bởi các không gian con afin có số chiều $j \ge 2$ bất kỳ đều đối xứng tâm.
- Bước 2: với $n = 3$ và mỗi hướng $v$, trung điểm của các dây cung của $L$ song song với $v$ nằm trong một mặt phẳng qua $0$. @fig:plbd-contact cho thấy phần cuối của bước này.
- Bước 3: điều này cũng đúng với $n \ge 4$, nhờ các thiết diện có số chiều $3$.
- Bước 4: khi đó $L$ có một phép đối xứng tuyến tính cho mỗi hướng, và ellipsoid John của nó làm cho mọi phép đối xứng này trở thành trực giao.

::: figure fig:plbd-contact {fig=g26-plbd-contact width=0.6}
Phần cuối của bước 2 trong mặt phẳng $v^\perp$. Tam giác $T$ có các đỉnh thuộc tập tiếp xúc, trên biên của $P$. Điểm $y$ nằm trên biên của $T$ và trên biên của tam giác nét đứt $-T$.
:::

::: proof
Một vật thể đối xứng qua một điểm $c$ có trọng tâm tại $c$, do phép thế $x \mapsto 2c - x$. Vậy tâm đối xứng của một vật thể đối xứng tâm là trọng tâm của nó, và tâm này là duy nhất.

Bước 1. Với $2 \le j \le n - 1$, gọi $(S_j)$ là khẳng định rằng mỗi thiết diện của $L$ cắt bởi một không gian con afin $j$ chiều gặp $\operatorname{int} L$ đều đối xứng tâm. $(S_{n-1})$ là giả thiết. Cho $3 \le j \le n - 1$, giả sử $(S_j)$ đúng, và cho $G$ là một không gian con afin $(j - 1)$ chiều có một điểm $p \in G \cap \operatorname{int} L$. Chọn một không gian con afin $(j + 1)$ chiều $F \supseteq G$, và các vectơ trực chuẩn $e$, $e'$ song song với $F$ và trực giao với $G$. Đặt $w_\theta = \cos\theta \, e + \sin\theta \, e'$ và $H_\theta = G + \mathbb{R} w_\theta$. Theo $(S_j)$, $L \cap H_\theta$ đối xứng qua trọng tâm $c(\theta)$ của nó. Tọa độ cực quanh $p$ trong $H_\theta$ (@thm:cvar-polar) cho thể tích của $L \cap H_\theta$ và tích phân của $x$ trên thiết diện này theo hàm bán kính của $L - p$. Hàm này liên tục theo @prop:plbd-radial, và các hướng trong $H_\theta$ là ảnh của các hướng trong $H_0$ qua phép quay góc $\theta$ trong mặt phẳng của $e$ và $e'$. Vậy $c$ liên tục theo @thm:mct-dominated. Hàm $\delta(\theta) = \langle c(\theta) - p, w_\theta \rangle$ thỏa mãn $\delta(\theta + \pi) = -\delta(\theta)$, vì $H_{\theta + \pi} = H_\theta$. Theo @thm:intermediate-value nó có một không điểm $\theta$, và khi đó $c(\theta) \in G$. Phép đối xứng qua điểm $c(\theta)$ giữ nguyên $L \cap H_\theta$ và $G$, nên nó giữ nguyên $L \cap G$. Điều này chứng minh $(S_{j-1})$, và do đó $(S_2)$ đúng.

Bước 2. Cho $n = 3$, cố định một vectơ đơn vị $v$, và đặt $P = L | v^\perp$. Với $p \in P$, đường thẳng $p + \mathbb{R} v$ cắt $L$ tại các điểm $p + tv$ với $f(p) \le t \le g(p)$. Vì $L$ lồi và đóng, $f$ lồi và nửa liên tục dưới, còn $g$ lõm và nửa liên tục trên. Đặt $\varphi = (f + g)/2$ và $\ell = g - f$. Vì $L = -L$, ta có $\varphi(-p) = -\varphi(p)$ và $\ell(-p) = \ell(p)$. Trong bước này, "phần trong" là phần trong của $P$ trong $v^\perp$, và "điểm trong" là một điểm của phần trong này.

(a) Tính chất dây cung. Cho $p, q \in \partial P$ sao cho có một điểm trong nằm trên $(p, q)$, và đặt $m = (p + q)/2$. Hàm $\ell$ lõm và khác $0$, nên $\ell > 0$ trên phần trong của $P$, và như trong đoạn văn trước @prop:plbd-steiner-step, các dây cung mở phía trên các điểm trong đều nằm trong $\operatorname{int} L$. Vậy mặt phẳng $H$ đi qua $p$ và $q$ và song song với $v$ gặp $\operatorname{int} L$, và $L \cap H$ có tâm đối xứng. Theo @lem:cvxh-segment, đường thẳng qua $p$ và $q$ chỉ cắt $P$ theo $[p, q]$, nên hình chiếu của $L \cap H$ dọc theo $v$ là $[p, q]$. Do đó tâm này nằm phía trên $m$, và phép đối xứng qua nó biến dây cung phía trên $m + s$ thành dây cung phía trên $m - s$. Vậy
$$ \varphi(m + s) + \varphi(m - s) = 2 \varphi(m) , \qquad \ell(m + s) = \ell(m - s) \qquad \text{với } m \pm s \in [p, q] . $$ {#eq:plbd-chord}

(b) $\ell$ là hằng số trên $\partial P$. Cho $p, q \in \partial P$. Nếu $(p, q)$ hoặc $(q, -p)$ chứa một điểm trong, thì @eq:plbd-chord cho $\ell(q) = \ell(p)$ hoặc $\ell(q) = \ell(-p) = \ell(p)$. Nếu không, hai đoạn thẳng này và ảnh của chúng qua $-I$ nằm trong $\partial P$. Khi đó $P$ là hình bình hành có các đỉnh $\pm p$, $\pm q$, vì một điểm của $P$ nằm ngoài hình bình hành này sẽ đưa một điểm biên của hình bình hành vào phần trong của $P$ (@lem:cvxh-segment). Gọi $r$ là trung điểm của $[p, q]$. Các đoạn thẳng $(r, -p)$ và $(r, -q)$ chứa điểm trong, nên $\ell(p) = \ell(-p) = \ell(r) = \ell(-q) = \ell(q)$. Vậy $\ell = \ell_0$ trên $\partial P$ với một hằng số $\ell_0$.

(c) Tính liên tục. Hàm $\ell$ lõm, nên $\ell \ge \ell_0$ trên $P$. Cho $p_j \to p \in \partial P$. Khi đó
$$ \limsup f(p_j) \le \limsup g(p_j) - \ell_0 \le g(p) - \ell_0 = f(p) \le \liminf f(p_j) , $$
nên $f(p_j) \to f(p)$, và tương tự $g(p_j) \to g(p)$. Trong phần trong, $f$ và $g$ liên tục theo @thm:cbod-lipschitz. Vậy $\varphi$ liên tục trên $P$. Trên một đoạn thẳng nằm trong $\partial P$ ta có $g = f + \ell_0$, nên $f$ vừa lồi vừa lõm trên đó, và $\varphi$ là hàm afin trên đó.

(d) Nguyên lý cực đại. Cho $A$ là một hàm afin và $\psi = \varphi - A$. Khi đó $\psi$ cũng thỏa mãn @eq:plbd-chord. Mỗi điểm trong $x$ là trung điểm của một dây cung: nếu $x + a(d) d \in \partial P$ với các vectơ đơn vị $d \in v^\perp$, thì $a(d) - a(-d)$ liên tục và lẻ, nên nó có một không điểm theo @thm:intermediate-value. Nếu $\psi$ đạt giá trị lớn nhất tại $x$, thì @eq:plbd-chord trên dây cung này cho cùng giá trị đó tại hai đầu mút của nó. Vậy $\max_P \psi = \max_{\partial P} \psi$, và tương tự $\min_P \psi = \min_{\partial P} \psi$.

(e) Cận afin nhỏ nhất. Với $w \in v^\perp$, đặt $\mu(w) = \max_{p \in \partial P} (\varphi(p) - \langle w, p \rangle)$. Nếu $P$ chứa hình tròn bán kính $r$ quanh $0$, thì $\mu(w) \ge r|w| - \max |\varphi|$, nên hàm liên tục $\mu$ đạt giá trị nhỏ nhất tại một điểm $w$. Đặt $A(x) = \mu(w) + \langle w, x \rangle$, $\delta = A(0)$ và $\psi = \varphi - A$. Khi đó $\psi \le 0$ trên $\partial P$, nên $\psi \le 0$ trên $P$ theo (d), và tập tiếp xúc $C = \{ p \in \partial P : \psi(p) = 0 \}$ là tập compact khác rỗng. Giả sử $0 \notin \operatorname{conv} C$. Theo phần 1 của @thm:cvxh-separation, tồn tại $e$ và $\eta > 0$ sao cho $\langle e, p \rangle > \eta$ trên $C$. Trên tập compact gồm các $p \in \partial P$ có $\langle e, p \rangle \le \eta$, hàm $A - \varphi$ có giá trị nhỏ nhất dương. Vậy với $\varepsilon > 0$ đủ nhỏ, hàm $A + \varepsilon (\langle e, \cdot \rangle - \eta)$ vẫn không nhỏ hơn $\varphi$ trên $\partial P$, và khi đó $\mu(w + \varepsilon e) \le \mu(w) - \varepsilon \eta < \mu(w)$. Điều này sai, nên $0 \in \operatorname{conv} C$. Theo @thm:cvxh-caratheodory, và vì $0 \in \operatorname{int} P$ không phải là một điểm của $C$, điểm $0$ nằm trong một đoạn thẳng hoặc một tam giác $T$ có các đỉnh thuộc $C$.

(f) Lập luận đối xứng. Trên mỗi cạnh $[c, c']$ của $T$ ta có $\psi = 0$. Nếu cạnh này chứa điểm trong, thì @eq:plbd-chord với $\psi(c) = \psi(c') = 0$ cho $\psi = 0$ tại trung điểm của nó, rồi trên cả cạnh, vì $\psi \le 0$. Nếu cạnh này nằm trong $\partial P$, thì $\psi$ là hàm afin trên nó theo (c). Vì $A(-x) = 2\delta - A(x)$ và $\varphi$ lẻ,
$$ \psi(-x) = -\psi(x) - 2\delta \qquad (x \in P) . $$ {#eq:plbd-reflect}
Nếu $0$ nằm trên một cạnh của $T$, thì $\delta = -\psi(0) = 0$. Nếu không, $0$ là một điểm trong của tam giác $T$, và hàm liên tục lẻ $\|x\|_T - \|-x\|_T$ trên đường tròn đơn vị của $v^\perp$ có một không điểm $x$. Điểm $y = x/\|x\|_T$ nằm trên biên của $T$ và trên biên của $-T$, nên $\psi(y) = \psi(-y) = 0$, và @eq:plbd-reflect cho $\delta = 0$. Vậy $A$ tuyến tính và $\psi$ lẻ. Khi đó $\psi \le 0$ trên $\partial P$ cho $\psi = 0$ trên $\partial P$, và theo (d), $\varphi = A$ trên $P$.

Bước 3. Cho $n \ge 4$, cố định $v$, và cho $P$ và $\varphi$ như trong bước 2. Cho $W \subseteq v^\perp$ là một mặt phẳng qua $0$, và đặt $E = W + \mathbb{R} v$. Vật thể $L \cap E$ đối xứng. Theo @lem:cvxh-segment, phần trong tương đối của nó là $E \cap \operatorname{int} L$, nên theo $(S_2)$, các thiết diện của nó cắt bởi các mặt phẳng đi qua các điểm trong tương đối đều đối xứng tâm. Các dây cung của nó song song với $v$ là các dây cung của $L$ phía trên $P \cap W$. Vậy bước 2 trong không gian $E$ cho một hàm tuyến tính $\varphi_W$ trên $W$ với $\varphi = \varphi_W$ trên $P \cap W$. Với $x \ne 0$, hai mặt phẳng khác nhau cùng chứa $x$ cắt nhau theo $\mathbb{R} x$, và hai hàm tuyến tính của chúng trùng với $\varphi$ trên một đoạn thẳng của $\mathbb{R} x$ quanh $0$, nên chúng bằng nhau tại $x$. Vậy $\Phi(x) = \varphi_W(x)$, với $W \ni x$ là một mặt phẳng bất kỳ, được xác định đúng đắn. Hàm này thuần nhất, và nó cộng tính, vì $x$ và $y$ cùng nằm trong một mặt phẳng. Vậy $\varphi$ là hạn chế trên $P$ của hàm tuyến tính $\Phi$ trên $v^\perp$.

Bước 4. Với mỗi vectơ đơn vị $v$, các bước 2 và 3 cho một hàm tuyến tính $\varphi_v$ trên $v^\perp$ trùng với hàm trung điểm trên $P$. Ánh xạ tuyến tính $R_v(p + tv) = p + (2\varphi_v(p) - t) v$, với $p \in v^\perp$, lấy đối xứng mỗi dây cung song song với $v$ qua trung điểm của nó, nên $R_v L = L$. Nó giữ cố định siêu phẳng gồm các điểm $p + \varphi_v(p) v$, biến $v$ thành $-v$, và có $|\det R_v| = 1$. Theo @thm:jhne-ellipsoid, $L$ chứa đúng một ellipsoid $\mathcal{E}$ có thể tích lớn nhất. Các ánh xạ $R_v$ và $-I$ giữ nguyên $L$ và giữ nguyên thể tích, nên chúng giữ nguyên $\mathcal{E}$. Vậy $\mathcal{E}$ có tâm $0$, và $\mathcal{E} = TB$ với một ánh xạ tuyến tính khả nghịch $T$. Đặt $L_1 = T^{-1} L$ và $S_v = T^{-1} R_v T$. Khi đó $S_v$ giữ nguyên $L_1$ và $B$. Một ánh xạ tuyến tính $S$ với $SB = B$ thỏa mãn $|Sx| \le |x|$, và $S^{-1}$ cũng vậy, nên $S_v$ là ánh xạ trực giao. Nó giữ cố định một siêu phẳng và biến $T^{-1} v$ thành $-T^{-1} v$, nên $T^{-1} v$ trực giao với siêu phẳng đó, và $S_v$ là phép đối xứng qua $(T^{-1} v)^\perp$. Mỗi vectơ đơn vị là một bội của một $T^{-1} v$ nào đó. Nếu $|x| = |y|$ và $x \ne y$, thì phép đối xứng qua $(x - y)^\perp$ đổi chỗ $x$ và $y$. Vậy cùng với mỗi điểm $x$, $L_1$ chứa mặt cầu bán kính $|x|$, và chứa cả bao lồi của nó, là hình cầu bán kính $|x|$. Do đó $L_1 = rB$ với $r = \max_{L_1} |x|$, và $L = rTB$.
:::

## Định lý

::: theorem thm:plbd-equality (Trường hợp dấu bằng xảy ra) {lean="none: Mathlib không có tích thể tích"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi có điểm trong. Khi đó $\mathcal{P}(K) = \kappa_n^2$ khi và chỉ khi $K$ là một ellipsoid.
:::

::: proof
Một ellipsoid là $TB$ với một ánh xạ afin khả nghịch $T$. Theo phần 5 của @thm:plbd-santalo-point và phần 5 của @prop:plbd-polar-rules, $\mathcal{P}(TB) = \mathcal{P}(B) = \kappa_n \operatorname{vol}(B^\circ) = \kappa_n^2$. Ngược lại, cho $\mathcal{P}(K) = \kappa_n^2$. Khi $n = 1$, mỗi $K$ là một đoạn thẳng, tức là một ellipsoid. Cho $n \ge 2$. Vì $\mathcal{P}(K - s(K)) = \mathcal{P}(K)$, ta có thể giả sử $s(K) = 0$. Theo @prop:plbd-equality-symmetric, $K = -K$, nên $\operatorname{vol}(K) \operatorname{vol}(K^\circ) = \kappa_n^2$. Với $n = 2$, @prop:plbd-equality-plane chứng tỏ $K$ là một hình elip. Với $n \ge 3$, @prop:plbd-equality-symmetric và @thm:plbd-symmetric-sections chứng tỏ $K^\circ = rTB$ là một ellipsoid, và $K = K^{\circ\circ} = r^{-1} (T^{\mathsf T})^{-1} B$ theo @thm:plbd-bipolar và @prop:plbd-polar-rules.
:::

::: check chk:plbd-equality

1. Viết $h_E(u_\theta)^2$ dưới dạng $a + b \cos 2(\theta - \theta_0)$ cho hình elip $E$ có các bán trục $2$ dọc theo $e_1$ và $1$ dọc theo $e_2$.
2. Vì sao @thm:plbd-symmetric-sections cần $n \ge 3$? Hãy nêu một vật thể trong mặt phẳng cho thấy điều đó.
3. Trong chứng minh của @prop:plbd-equality-symmetric, vì sao $\int_0^\infty F = \frac12 \operatorname{vol}(L)$?
:::
