---
title: "Điểm Santaló"
source: content/G26-convex-geometry/10-polar-bodies/03-plbd-santalo-point.md
source_hash: "f002c8c6"
translator: agent
reviewed_by: ""
---

## Thể tích của vật thể cực như một hàm của tâm

Cho $K$ là một vật thể lồi có điểm trong. Với $z \in \operatorname{int} K$, vật thể $K - z$ có $0$ là điểm trong, và theo phần 2 của @prop:cbod-support-rules, $h_{K - z}(u) = h_K(u) - \langle z, u \rangle$. Vậy phần 4 của @prop:plbd-radial cho
$$ \Phi_K(z) = \operatorname{vol}((K - z)^\circ) = \frac1n \int_{S^{n-1}} \big( h_K(u) - \langle z, u \rangle \big)^{-n} \, d\sigma(u) . $$ {#eq:plbd-phi}
Hình vuông trong @eq:plbd-square có $\Phi_Q(a, b) = 2/((1 - a^2)(1 - b^2))$. Hàm này lồi, dần tới vô cực ở biên, và đạt giá trị nhỏ nhất tại tâm. Ta chứng minh rằng mọi vật thể đều như vậy.

Trước hết là một tính chất trên mặt cầu. Gần một điểm $u_0$, hàm $|u - u_0|^{-n}$ quá lớn nên không khả tích, vì số chiều của mặt cầu chỉ là $n - 1$.

::: lemma lem:plbd-divergent (Một tích phân phân kỳ trên mặt cầu) {lean="none: Mathlib không có độ đo mặt trên mặt cầu ở dạng này"}
Cho $u_0 \in S^{n-1}$, và cho $N \subseteq S^{n-1}$ là một tập Borel chứa mọi $u$ có $|u - u_0| < \varepsilon$, với một $\varepsilon > 0$ nào đó. Khi đó $\int_N |u - u_0|^{-n} \, d\sigma(u) = \infty$.
:::

::: proof
Khi $n = 1$, mặt cầu là $\{1, -1\}$, độ đo $\sigma$ đếm số điểm, và hàm dưới dấu tích phân bằng $\infty$ tại $u_0$. Cho $n \ge 2$, và đặt $f(u) = |u - u_0|^{-n}$ với $u \in N$, $f(u) = 0$ trong trường hợp còn lại. Theo @thm:cvar-polar, áp dụng cho $f(x/|x|)$ trên lớp cầu $\frac12 \le |x| \le 1$,
$$ \int_{1/2 \le |x| \le 1} f \Big( \frac{x}{|x|} \Big) \, dx = \frac{1 - 2^{-n}}{n} \int_N |u - u_0|^{-n} \, d\sigma(u) . $$
Với $x$ trong lớp cầu này, $1 - |x| = |u_0| - |x| \le |x - u_0|$, nên $|x/|x| - u_0| \le (1 - |x|) + |x - u_0| \le 2|x - u_0|$. Đặt $r = \min(\frac12, \frac{\varepsilon}{2})$, và gọi $\Gamma$ là tập các $w$ thỏa mãn $0 < |w| < r$ và $\langle w, u_0 \rangle \le -|w|/2$. Với $w \in \Gamma$, điểm $x = u_0 + w$ thỏa mãn $|x|^2 = 1 + 2\langle w, u_0 \rangle + |w|^2 \le 1 - |w| + |w|^2 \le 1$ và $|x| \ge \frac12$. Ngoài ra $|x/|x| - u_0| \le 2|w| < \varepsilon$, nên $f(x/|x|) \ge 2^{-n} |w|^{-n}$. Dùng @thm:cvar-polar một lần nữa,
$$ \int_{1/2 \le |x| \le 1} f \Big( \frac{x}{|x|} \Big) \, dx \ge 2^{-n} \int_\Gamma |w|^{-n} \, dw = 2^{-n} \sigma(A) \int_0^r \frac{dt}{t} = \infty , $$
trong đó $A$ là tập các $v \in S^{n-1}$ thỏa mãn $\langle v, u_0 \rangle \le -\frac12$. Nón trên $A$ chứa một hình cầu, nên $\sigma(A) > 0$ theo @def:cvar-surface-measure.
:::

## Sự tồn tại và tính duy nhất

Định lý chính của mục này có một chứng minh dài. Đây là kế hoạch của chứng minh.

- Với mỗi $u$, hàm dưới dấu tích phân của @eq:plbd-phi là một hàm lồi theo $z$, và nó lồi ngặt trên các đường thẳng không song song với $u^\perp$.
- Gần biên, hàm dưới dấu tích phân lớn trên một lân cận của một pháp tuyến, và @lem:plbd-divergent cùng bổ đề Fatou cho $\Phi_K \to \infty$.
- Một hàm liên tục dần tới vô cực ở biên thì đạt giá trị nhỏ nhất, và tính lồi ngặt làm cho điểm cực tiểu là duy nhất.
- Đạo hàm dưới dấu tích phân là một mômen của vật thể cực.

::: theorem thm:plbd-santalo-point (Điểm Santaló) {lean="none: Mathlib không có điểm Santaló"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi có điểm trong. Khi đó:

1. $\Phi_K$ lồi ngặt và khả vi liên tục trên $\operatorname{int} K$, với
$$ \nabla \Phi_K(z) = \int_{S^{n-1}} u \, \big( h_K(u) - \langle z, u \rangle \big)^{-n-1} \, d\sigma(u) . $$

2. Nếu $z_j \in \operatorname{int} K$ và $z_j \to z_0 \in \partial K$, thì $\Phi_K(z_j) \to \infty$.

3. $\Phi_K$ có đúng một điểm cực tiểu toàn cục trong $\operatorname{int} K$.
4. Với $z \in \operatorname{int} K$, $\int_{(K - z)^\circ} y \, dy = \nabla \Phi_K(z)/(n + 1)$. Vậy điểm cực tiểu là điểm $z \in \operatorname{int} K$ duy nhất mà $(K - z)^\circ$ có trọng tâm tại $0$.
5. Cho $T x = Ax + b$ với $A$ là một ma trận khả nghịch. Khi đó $\Phi_{TK}(Tz) = |\det A|^{-1} \Phi_K(z)$ với $z \in \operatorname{int} K$, và $T$ biến điểm cực tiểu của $\Phi_K$ thành điểm cực tiểu của $\Phi_{TK}$.
:::

::: proof
Viết $g(z, u) = h_K(u) - \langle z, u \rangle$. Nếu $z \in \operatorname{int} K$ và $z + \delta B \subseteq K$, thì $h_K(u) \ge \langle z + \delta u, u \rangle$, nên $g(z, u) \ge \delta$ với mọi $u \in S^{n-1}$. Cho $C \subseteq \operatorname{int} K$ là một tập compact. Hàm $g$ liên tục và dương trên tập compact $C \times S^{n-1}$, nên $g \ge \delta_C > 0$ trên đó.

Phần 1. Cho $z \ne z'$ trong $\operatorname{int} K$, $w = z' - z$ và $0 < t < 1$. Khi cố định $u$, hàm $t \mapsto g(z + tw, u)$ là hàm afin và dương, còn $s \mapsto s^{-n}$ lồi và giảm trên $(0, \infty)$. Vậy $g(z + tw, u)^{-n} \le (1 - t) g(z, u)^{-n} + t g(z', u)^{-n}$, và bất đẳng thức là ngặt nếu $\langle w, u \rangle \ne 0$, vì $s^{-n}$ lồi ngặt. Các $u$ có $\langle w, u \rangle = 0$ lập thành một tập mà nón trên nó nằm trong một siêu phẳng, nên tập này có $\sigma$-độ đo $0$. Lấy tích phân ta được $\Phi_K(z + tw) < (1 - t)\Phi_K(z) + t\Phi_K(z')$. Đạo hàm của $\frac1n g(z, u)^{-n}$ theo $z_i$ là $u_i g(z, u)^{-n-1}$. Trên một hình cầu compact $C \subseteq \operatorname{int} K$, giá trị tuyệt đối của nó không vượt quá $\delta_C^{-n-1}$, và $\sigma$ là hữu hạn. Vậy @thm:mct-parameter-derivative cho công thức của $\nabla \Phi_K$, và @thm:mct-dominated chứng tỏ các đạo hàm riêng liên tục.

Phần 2. Gọi $u_0$ là một pháp tuyến ngoài đơn vị của $K$ tại $z_0$, tức là $h_K(u_0) = \langle z_0, u_0 \rangle$. Nó tồn tại theo phần 2 của @thm:cvxh-separation, áp dụng cho $\{z_0\}$ và $\operatorname{int} K$. Cho $K \subseteq RB$. Vì $h_K$ là hàm dưới tuyến tính và $h_K \le R$ trên $S^{n-1}$,
$$ g(z_0, u) = \big( h_K(u) - h_K(u_0) \big) + \langle z_0, u_0 - u \rangle \le h_K(u - u_0) + R|u - u_0| \le 2R |u - u_0| . $$
Với mỗi $u$, $g(z_j, u)^{-n} \to g(z_0, u)^{-n}$, với giá trị $\infty$ tại các điểm có $g(z_0, u) = 0$. Theo bổ đề Fatou (@thm:mct-fatou) và @lem:plbd-divergent với $N = S^{n-1}$,
$$ \liminf_j \Phi_K(z_j) \ge \frac1n \int_{S^{n-1}} g(z_0, u)^{-n} \, d\sigma(u) \ge \frac{1}{n (2R)^n} \int_{S^{n-1}} |u - u_0|^{-n} \, d\sigma(u) = \infty . $$

Phần 3. Cố định $z_1 \in \operatorname{int} K$, và gọi $L$ là tập các $z \in \operatorname{int} K$ thỏa mãn $\Phi_K(z) \le \Phi_K(z_1)$. Một giới hạn của các điểm của $L$ nằm trong $K$, và theo phần 2 nó không nằm trên $\partial K$. Vậy nó nằm trong $\operatorname{int} K$, và do tính liên tục nó nằm trong $L$. Do đó $L$ đóng và bị chặn, nên compact, và hàm liên tục $\Phi_K$ đạt giá trị nhỏ nhất trên $L$ tại một điểm. Điểm này là điểm cực tiểu trên toàn bộ $\operatorname{int} K$. Nếu $z \ne z'$ là hai điểm cực tiểu, thì phần 1 cho một giá trị nhỏ hơn tại $(z + z')/2$, mâu thuẫn.

Phần 4. Hàm bán kính của $(K - z)^\circ$ là $1/g(z, \cdot)$ theo phần 2 của @prop:plbd-radial. Theo @thm:cvar-polar,
$$ \int_{(K - z)^\circ} y \, dy = \int_{S^{n-1}} \int_0^{1/g(z, u)} r u \, r^{n-1} \, dr \, d\sigma(u) = \frac{1}{n + 1} \int_{S^{n-1}} u \, g(z, u)^{-n-1} \, d\sigma(u) . $$
Một hàm lồi khả vi trên một tập lồi mở đạt giá trị nhỏ nhất tại một điểm khi và chỉ khi gradient của nó bằng $0$ tại điểm đó (@thm:convex-critical-global). Vậy điểm cực tiểu là không điểm duy nhất của $\nabla \Phi_K$.

Phần 5. Ta có $TK - Tz = A(K - z)$, nên @prop:plbd-polar-rules cho $(TK - Tz)^\circ = (A^{\mathsf T})^{-1} (K - z)^\circ$, có thể tích $|\det A|^{-1} \Phi_K(z)$. Vì $T$ biến $\operatorname{int} K$ lên $\operatorname{int} TK$, nó biến điểm cực tiểu thành điểm cực tiểu.
:::

::: definition def:plbd-santalo-point (Điểm Santaló và tích thể tích) {lean="none: Mathlib không có điểm Santaló"}
Cho $K$ là một vật thể lồi có điểm trong. Điểm cực tiểu toàn cục của $\Phi_K$ được gọi là **điểm Santaló** $s(K)$ của $K$. Ta viết $M(K) = \Phi_K(s(K))$ cho thể tích nhỏ nhất của một vật thể cực $(K - z)^\circ$, và
$$ \mathcal{P}(K) = \operatorname{vol}(K) \, M(K) $$
cho **tích thể tích** của $K$.
:::

Theo phần 5 của @thm:plbd-santalo-point, $s(TK) = T s(K)$ và $\mathcal{P}(TK) = \mathcal{P}(K)$ với mỗi ánh xạ afin khả nghịch $T$. Nếu $K = -K$, thì phần 5 với $T = -I$ cho $\Phi_K(-z) = \Phi_K(z)$. Vậy $-s(K)$ cũng là một điểm cực tiểu, và $s(K) = 0$. Do đó $\mathcal{P}(K) = \operatorname{vol}(K) \operatorname{vol}(K^\circ)$ với các vật thể có $K = -K$, như với các đa giác trong @sec:plbd-opening.

## Các ví dụ

Tính đối xứng có thể xác định điểm Santaló. Nếu một ánh xạ afin khả nghịch $A$ thỏa mãn $AK = K$, thì phần 5 của @thm:plbd-santalo-point cho $A s(K) = s(AK) = s(K)$. Cho $S$ là một đơn hình trong $\mathbb{R}^n$. Mỗi hoán vị các đỉnh của nó mở rộng thành một ánh xạ afin khả nghịch $A$ với $AS = S$, và $A$ hoán vị các tọa độ trọng tâm của mỗi điểm. Chỉ có một điểm được mọi ánh xạ này giữ cố định. Các tọa độ trọng tâm của nó bằng nhau, nên nó là trọng tâm. Vậy điểm Santaló của một đơn hình là trọng tâm của đơn hình đó. Với các vật thể khác, hai điểm này có thể khác nhau.

::: example ex:plbd-half-disc (Nửa hình tròn)
Cho $H = \{ x \in B : x_2 \ge 0 \}$ trong mặt phẳng. Phép đối xứng $x_1 \mapsto -x_1$ giữ nguyên $H$, nên như ở trên, $s(H) = (0, t)$ với một $t \in (0, 1)$ nào đó. Với $u = (\cos \theta, \sin \theta)$ ta có $h_H(u) = 1$ khi $0 \le \theta \le \pi$ và $h_H(u) = |\cos \theta|$ khi $\pi < \theta < 2\pi$. Theo phần 1 của @thm:plbd-santalo-point, $t$ là không điểm của
$$ \frac{\partial \Phi_H}{\partial z_2}(0, t) = \int_0^{2\pi} \sin \theta \, \big( h_H(u) - t \sin \theta \big)^{-3} \, d\theta . $$
Hàm này tăng theo $t$, cũng do phần 1. Một chương trình tìm không điểm bằng phương pháp chia đôi: $t = 0.391641$. Trọng tâm của $H$ nằm ở độ cao $4/(3\pi) = 0.424413$, nên hai điểm khác nhau. Vật thể cực $(H - s(H))^\circ$ có diện tích $5.548998$, và $\mathcal{P}(H) = \frac{\pi}{2} \cdot 5.548998 = 8.716346$.
:::

::: check chk:plbd-santalo-point

1. Dùng @eq:plbd-square để tìm $\nabla \Phi_Q$ với $Q = [-1, 1]^2$, và kiểm tra rằng nó chỉ bằng $0$ tại tâm.
2. Cho $K = [-1, 2]$ trong $\mathbb{R}$. Tìm $\Phi_K(z)$ với $-1 < z < 2$, điểm cực tiểu của nó và $\mathcal{P}(K)$.
3. Vì sao phần 4 của @thm:plbd-santalo-point cho một chứng minh thứ hai của $s(K) = 0$ khi $K = -K$?
:::
