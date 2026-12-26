---
title: "Các hàm của nhân tử làm vô hướng"
source: content/N16-ergodic-theory/10-ergodic-decomposition/08-edc-module.md
source_hash: "b6b1d36c"
translator: agent
reviewed_by: ""
---

Chương 11 dùng một đại số tuyến tính trong đó các hàm của nhân tử đóng vai trò của các số. Các không gian là chuẩn, $\pi$ là một ánh xạ nhân tử, $\mathcal{Y} = \pi^{-1}\mathcal{C}$ và $\lambda = \mu \times_{\mathcal{Y}} \mu$. Các hàm là hàm phức.

Với $f, g \in L^2(\mu)$ tích $f \overline{g}$ khả tích. Hàm $\mathbb{E}[f \overline{g} \mid \mathcal{Y}]$ là **tích vô hướng có điều kiện** của $f$ và $g$. Giá trị của nó tại $x$ là tích vô hướng trong $L^2(\mu_x)$, và tích phân của nó là $\langle f, g \rangle$. Với một hàm bị chặn $h$ đo được theo $\mathcal{Y}$ ta có $\mathbb{E}[h f \overline{g} \mid \mathcal{Y}] = h \, \mathbb{E}[f \overline{g} \mid \mathcal{Y}]$, nên $h$ là một vô hướng.

::: proposition prop:edc-conditional-cs (Bất đẳng thức Cauchy-Schwarz có điều kiện)
Cho $\mathcal{Y}$ là một σ-đại số con của một không gian xác suất bất kỳ, và cho $f, g \in L^2(\mu)$. Khi đó hầu khắp nơi
$$ \big\lvert \mathbb{E}[f \overline{g} \mid \mathcal{Y}] \big\rvert^2 \le \mathbb{E}[\lvert f \rvert^2 \mid \mathcal{Y}] \; \mathbb{E}[\lvert g \rvert^2 \mid \mathcal{Y}] . $$ {#eq:edc-cs}
:::

::: proof
Viết $a = \mathbb{E}[\lvert f \rvert^2 \mid \mathcal{Y}]$, $b = \mathbb{E}[\lvert g \rvert^2 \mid \mathcal{Y}]$ và $c = \mathbb{E}[f \overline{g} \mid \mathcal{Y}]$. Với mỗi số phức $s$, hầu khắp nơi
$$ 0 \le \mathbb{E}[\lvert f - s g \rvert^2 \mid \mathcal{Y}] = a - 2 \operatorname{Re}(\overline{s} c) + \lvert s \rvert^2 b . $$
Ta chỉ cần một tập có độ đo không cho mọi $s$ có phần thực và phần ảo hữu tỉ. Vế phải liên tục theo $s$, nên ở ngoài tập có độ đo không này nó ít nhất là $0$ với mọi $s \in \mathbb{C}$. Lấy một điểm như vậy. Nếu $b > 0$, đặt $s = \frac cb$. Ta được $a - \frac{\lvert c \rvert^2}{b} \ge 0$. Nếu $b = 0$, thì $2 \operatorname{Re}(\overline{s} c) \le a$ với mọi $s$, nên $c = 0$.
:::

Cũng như với các số, từ đó suy ra bất đẳng thức tam giác cho $f \mapsto \mathbb{E}[\lvert f \rvert^2 \mid \mathcal{Y}]^{1/2}$.

Một hàm của hai điểm trên cùng một thớ tác động trên mỗi thớ như một ma trận.

::: definition def:edc-convolution (Tích chập trên một nhân tử)
Cho $H$ là một hàm đo được bị chặn trên $X \times X$, và cho $f \in L^2(\mu)$. Khi đó
$$ (H * f)(x) = \int H(x, x') \, f(x') \, d\mu_x(x') . $$ {#eq:edc-convolution}
:::

Chỉ các giá trị của $H$ trên $X \times_Y X$ là quan trọng. Với $H = 1$ ta được $\mathbb{E}[f \mid \mathcal{Y}]$. Với ánh xạ của @ex:edc-skew trên tọa độ thứ nhất của nó và $H = e^{2\pi i(y - y')}$, hàm $H * f$ là $e^{2\pi i y} \int_0^1 f(x, t) \, e^{-2\pi i t} \, dt$, một số hạng của một chuỗi Fourier trên mỗi đường tròn.

::: proposition prop:edc-convolution (Các quy tắc cho tích chập)
Cho $\lVert H \rVert_\infty$ là chuẩn của $H$ trong $L^\infty(\lambda)$.

1. Hàm $H * f$ xác định hầu khắp nơi và đo được, và $\lvert H * f \rvert^2 \le \lVert H \rVert_\infty^2 \, \mathbb{E}[\lvert f \rvert^2 \mid \mathcal{Y}]$. Khi thay đổi $H$ trên một tập có độ đo không đối với $\lambda$, hàm $H * f$ chỉ thay đổi trên một tập có độ đo không. Điều này cũng đúng khi thay đổi $f$ trên một tập có độ đo không đối với $\mu$.
2. Ta có $H * (hf) = h \, (H * f)$ hầu khắp nơi với mỗi hàm bị chặn $h$ đo được theo $\mathcal{Y}$.
3. Nếu $T$ và $S$ khả nghịch, thì $U(H * f) = \big( H \circ (T \times T) \big) * (Uf)$ hầu khắp nơi.
:::

::: proof
*Phần 1.* Ta có $f \in L^2(\mu_x)$ với hầu mọi $x$. Nếu $H = 0$ hầu khắp nơi đối với $\lambda$, thì $\int \int \lvert H(x, x') \rvert \, d\mu_x(x') \, d\mu(x) = 0$ theo @prop:edc-relative. Vậy với hầu mọi $x$ ta có $H(x, x') = 0$ với $\mu_x$-hầu mọi $x'$, và $H * f = 0$. Với $f$ hãy dùng phần 1 của @lem:edc-constant. Vậy ta có thể giả sử $\lvert H \rvert \le \lVert H \rVert_\infty$ khắp nơi. Bất đẳng thức Cauchy-Schwarz trong $L^2(\mu_x)$ cho cận này. Với $H = 1_{A \times B}$ và $f$ bị chặn, hàm này là $1_A(x) \int_B f \, d\mu_x$, và nó đo được. Định lý π-λ và các giới hạn đều cho mọi hàm bị chặn $H$. Một hàm $f$ tổng quát là giới hạn của các hàm bị chặn $f 1_{\{\lvert f \rvert \le n\}}$, theo định lý hội tụ bị trội trong $L^1(\mu_x)$.

*Phần 2.* Với hầu mọi $x$ ta có $h(x') = h(x)$ với $\mu_x$-hầu mọi $x'$, theo @lem:edc-constant.

*Phần 3.* Theo @thm:edc-disintegration, $\mu_{Tx} = T_*\mu_x$ với hầu mọi $x$. Vậy $(H * f)(Tx) = \int H(Tx, Tx') \, f(Tx') \, d\mu_x(x')$.
:::

Hai kết quả cuối nói về một hạt nhân $H$ bất biến dưới $T \times T$.

::: lemma lem:edc-kernel-detects (Một hạt nhân tìm ra một hàm)
Cho $T$ và $S$ khả nghịch và $T$ ergodic. Cho $H$ bị chặn với $H \circ (T \times T) = H$ hầu khắp nơi đối với $\lambda$, và giả sử $H$ không bằng một hằng số nào hầu khắp nơi. Khi đó có một hàm bị chặn $g$ với $F = H * g - \mathbb{E}[H * g \mid \mathcal{Y}] \ne 0$. Hơn nữa $F = H' * g$ với một hàm bị chặn $H'$ thỏa mãn $H' \circ (T \times T) = H'$ hầu khắp nơi.
:::

::: proof
Đặt $k(x') = \int H(z, x') \, d\mu_{x'}(z)$. Với hầu mọi $x$ ta có $\mu_z = \mu_x$ với $\mu_x$-hầu mọi $z$ (@lem:edc-constant). Vậy theo định lý Fubini
$$ \mathbb{E}[H * g \mid \mathcal{Y}](x) = \int \int H(z, x') \, g(x') \, d\mu_x(x') \, d\mu_x(z) = \int k(x') \, g(x') \, d\mu_x(x') . $$
Vậy $F = H' * g$ với $H'(x, x') = H(x, x') - k(x')$, và $\lvert H' \rvert \le 2 \lVert H \rVert_\infty$ hầu khắp nơi. Với hầu mọi $x'$, phần 4 của @thm:edc-disintegration và tính bất biến của $H$ cho
$$ k(Tx') = \int H(Tz, Tx') \, d\mu_{x'}(z) = \int H(z, x') \, d\mu_{x'}(z) = k(x') . $$
Vậy $H'$ cũng bất biến. Vì $T$ ergodic, $k$ là hằng hầu khắp nơi.

Giả sử $H' * g = 0$ với mọi hàm bị chặn $g$. Cho $g$ chạy trong một tập đếm được các hàm liên tục trù mật trong $C(K)$, trong đó $K$ là một không gian mêtric compact chứa $X$. Khi đó với hầu mọi $x$ ta có $\int H'(x, x') g(x') \, d\mu_x(x') = 0$ với mọi hàm $g$ này, nên $H'(x, x') = 0$ với $\mu_x$-hầu mọi $x'$. Theo @prop:edc-relative $H = k(x')$ hầu khắp nơi đối với $\lambda$. Đây là một hằng số, trái với giả thiết.
:::

Không có tính bất biến thì bổ đề sai. Với $H(x, x') = k(x')$ hàm $H * g = \mathbb{E}[k g \mid \mathcal{Y}]$ thuộc nhân tử với mỗi $g$.

::: lemma lem:edc-kernel-compact (Quỹ đạo gần như hữu hạn trên mỗi thớ)
Cho $T$ và $S$ khả nghịch, cho $H$ bị chặn với $H \circ (T \times T) = H$ hầu khắp nơi đối với $\lambda$, cho $g$ bị chặn, $F = H * g$ và $0 < \varepsilon < 1$.

1. Có một tập $B \in \mathcal{Y}$ với $\mu(B) > 1 - \varepsilon$ và các hàm bị chặn $g_1, \dots, g_r$ sao cho với hầu mọi $x \in B$
$$ \min_{j \le r} \lVert U^n F - g_j \rVert_{L^2(\mu_x)} < \varepsilon \qquad \text{với mọi } n \in \mathbb{Z} . $$ {#eq:edc-net}
2. Nếu $T$ ergodic, thì có các hàm như vậy mà @eq:edc-net đúng với hầu mọi $x \in X$.
:::

::: proof
*Phần 1.* Cho $\lvert g \rvert \le c$ với $c > 0$. Các tổng hữu hạn $K(x, x') = \sum_{i \le s} a_i(x) \, b_i(x')$ với $a_i, b_i$ bị chặn tạo thành một tập trù mật trong $L^2(\lambda)$. Chọn một tổng với $\int \lvert H - K \rvert^2 \, d\lambda < \frac{\varepsilon^3}{4c^2}$. Đặt $q(x) = \int \int \lvert H - K \rvert^2 \, d\mu_x \, d\mu_x$ và $B = \{ q \le \frac{\varepsilon^2}{4c^2} \}$. Hàm $q$ đo được theo $\mathcal{Y}$, và $\int q \, d\mu = \int \lvert H - K \rvert^2 \, d\lambda$. Vậy $\mu(B) > 1 - \varepsilon$ theo bất đẳng thức Markov.

Theo phần 3 của @prop:edc-convolution, $U^n F = H * (U^n g)$. Với $x \in B$ và $\lvert f \rvert \le c$, bất đẳng thức Cauchy-Schwarz cho $\lVert (H - K) * f \rVert_{L^2(\mu_x)}^2 \le c^2 q(x) \le \frac{\varepsilon^2}4$. Vậy với hầu mọi $x \in B$ và mọi $n$, hàm $U^n F$ cách $K * (U^n g) = \sum_i a_i \, \mathbb{E}[b_i \, U^n g \mid \mathcal{Y}]$ không quá $\frac\varepsilon2$. Các hệ số là hằng đối với $\mu_x$, và chúng có một cận chỉ phụ thuộc vào $c$ và các $b_i$. Vậy vectơ của các hệ số nằm trong một tập bị chặn của $\mathbb{C}^s$. Tập này có một lưới hữu hạn $v^{(1)}, \dots, v^{(r)}$ đủ mịn để $g_j = \sum_i v^{(j)}_i a_i$ có tính chất đã nêu.

*Phần 2.* Với hầu mọi $x$ có một số $m(x) \ge 0$ nhỏ nhất với $T^{m(x)} x \in B$, theo tính ergodic. Sai khác các tập có độ đo không, $m$ đo được theo $\mathcal{Y}$, nên nó là hằng đối với hầu mọi $\mu_x$. Thay $g_j$ bởi $g'_j(x) = g_j(T^{m(x)} x)$. Với $m = m(x)$, @eq:edc-fiber-norm cho $\lVert U^n F - g'_j \rVert_{L^2(\mu_x)} = \lVert U^{n - m} F - g_j \rVert_{L^2(\mu_{T^m x})}$, và với một $j$ nào đó số này nhỏ hơn $\varepsilon$.
:::

::: check chk:edc-module
1. Cho $\mathcal{Y} = \{\emptyset, X\}$. @eq:edc-cs và @eq:edc-convolution nói gì?
2. Cho $\mathcal{Y} = \mathcal{B}$. Hàm $H * f$ là gì?
3. Cho $H = e^{2\pi i (y - y')}$ và lấy ánh xạ $(x, y) \mapsto (x + \alpha, y + x)$ của @ex:edc-skew. Chỉ ra rằng $H$ bất biến, và tìm $g$ với $H * g = e^{2\pi i y}$.
:::
