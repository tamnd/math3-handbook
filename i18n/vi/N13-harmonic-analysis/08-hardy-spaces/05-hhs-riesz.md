---
title: "Các phép biến đổi Riesz quyết định"
source: content/N13-harmonic-analysis/08-hardy-spaces/05-hhs-riesz.md
source_hash: "500ad881"
translator: agent
reviewed_by: ""
---

Các phép biến đổi Riesz $R_j$ của @def:hcz-riesz-transform cũng cho ta biết $f$ có thuộc $H^1$ hay không.

::: theorem thm:hhs-riesz (Các phép biến đổi Riesz và $H^1$) {lean="none: new; Mathlib has no singular integrals and no Hardy spaces"}
Cho $f \in L^1(\mathbb{R}^n)$. Khi đó $f \in H^1(\mathbb{R}^n)$ khi và chỉ khi $R_1 f, \dots, R_n f$ đều thuộc $L^1(\mathbb{R}^n)$. Có $C$ chỉ phụ thuộc vào $n$ sao cho
$$ \frac1C \lVert f \rVert_{H^1} \le \lVert f \rVert_1 + \sum_{j=1}^n \lVert R_j f \rVert_1 \le C \lVert f \rVert_{H^1} . $$ {#eq:hhs-riesz}
Với $n = 1$, điều kiện là $Hf \in L^1(\mathbb{R})$.
:::

Bất đẳng thức thứ hai là @thm:hhs-singular. Với bất đẳng thức thứ nhất ta đưa ra chứng minh cho $n = 1$. Với $n \ge 2$, định lý là của Fefferman và Stein [@feffermanstein1972], và [@stein1993, Chapter III] có một chứng minh.

Ý tưởng cho $n = 1$: với $f$ thực, hàm $f + i Hf$ là giá trị biên của một hàm giải tích $G$ trên nửa mặt phẳng trên. Tại mỗi điểm, $|G|^{1/2}$ không quá trung bình của nó trên các đường tròn nhỏ. Vậy ta có thể dùng định lý cực đại cho $|f + i Hf|^{1/2} \in L^2$ thay cho $|f + i Hf| \in L^1$.

::: lemma lem:hhs-square-root (Căn bậc hai của một hàm giải tích) {lean="none: new; Mathlib has subharmonic functions, but no statement on powers of analytic functions"}
Cho $G$ chỉnh hình trên một tập mở $U \subseteq \mathbb{C}$. Với mỗi $z_0 \in U$ và mọi $r > 0$ đủ nhỏ ta có
$$ |G(z_0)|^{1/2} \le \frac{1}{2\pi} \int_0^{2\pi} |G(z_0 + r e^{is})|^{1/2} \, ds . $$ {#eq:hhs-square-root}
:::

::: proof
Nếu $G(z_0) = 0$, vế trái bằng $0$. Nếu $G(z_0) \ne 0$, thì $G$ không có không điểm trong một hình tròn $D$ nào đó quanh $z_0$. Theo @cor:cint-log-simply-connected, có một hàm chỉnh hình $g$ trên $D$ với $g^2 = G$. Vậy $|G|^{1/2} = |g|$ trên $D$. Theo @prop:cif-mean-value, $g(z_0)$ là trung bình của $g$ trên mỗi đường tròn quanh $z_0$ trong $D$, và $|g(z_0)|$ không quá trung bình của $|g|$.
:::

@fig:hhs-subharmonic cho thấy một đường tròn quanh một không điểm của $G$ và một đường tròn ở gần đó.

::: figure fig:hhs-subharmonic {fig=n13-hhs-subharmonic width=0.95}
Hàm $G(z) = z (z + 2)$ trên đường tròn $|z - z_0| = r$ với $r = 0.4$ và hai tâm: không điểm $z_0 = 0$ (trái) và $z_0 = 0.3$ (phải). Các đường cong là $|G|$ và $|G|^{1/2}$ theo góc, các đường nét đứt là trung bình của chúng, và các chấm là giá trị của chúng tại $z_0$.
:::

::: proof (Chứng minh của @thm:hhs-riesz)
*Bất đẳng thức thứ nhất với $n = 1$.* Toán tử $H$ ánh xạ các hàm thực vào các hàm thực. Vậy $\operatorname{Re} f$ và $\operatorname{Im} f$ cũng có biến đổi khả tích, và chỉ cần xét $f$ thực. Cho $f, Hf \in L^1(\mathbb{R})$ và $h = f + i Hf$. Với $x \in \mathbb{R}$ và $t > 0$ cho
$$ G(x + it) = \frac i\pi \int_{\mathbb{R}} \frac{f(y)}{x + it - y} \, dy = (P_t * f)(x) + i \, (Q_t * f)(x) , \qquad Q_t(x) = \frac{x}{\pi (x^2 + t^2)} . $$
Vậy $G$ chỉnh hình với $t > 0$. Với mỗi $\varepsilon > 0$ và $t \ge \varepsilon$ ta có $|G(x + it)| \le \frac{1}{\pi \varepsilon} \lVert f \rVert_1$. Theo định lý hội tụ bị trội, $G(x + it) \to 0$ khi $|x| + t \to \infty$ trong $t \ge \varepsilon$.

*Các giá trị biên.* Ta có $P_\varepsilon * f \to f$ hầu khắp nơi theo @thm:hmx-fatou. Cho $q = Q_1 - \frac{1}{\pi x} 1_{\{|x| > 1\}}$. Hàm này lẻ, và $|q| \le P_1$, vì $q(x) = - \frac{1}{\pi x (x^2 + 1)}$ với $|x| > 1$. Vậy $Q_\varepsilon * f = H_\varepsilon f + f * q_\varepsilon$, trong đó $H_\varepsilon f$ là tích phân trong @eq:hht-pointwise. Vì $\int q = 0$,
$$ |f * q_\varepsilon(x)| = \Big| \int \big( f(x - y) - f(x) \big) \, q_\varepsilon(y) \, dy \Big| \le \int P_\varepsilon(y) \, |f(x - y) - f(x)| \, dy . $$
Chứng minh của @thm:hmx-fatou cho thấy vế phải dần tới $0$ tại mỗi điểm Lebesgue $x$ của $f$. Theo @eq:hht-pointwise, $H_\varepsilon f \to Hf$ hầu khắp nơi. Do đó $G(x + i\varepsilon) \to h(x)$ với hầu hết mọi $x$. Hơn nữa $|G(x + i\varepsilon)| \le W(x)$ với $W = H^* f + 2 Mf$, và $|\{W > \alpha\}| \le \frac C\alpha \lVert f \rVert_1$ theo @cor:hht-pointwise và @thm:ldiff-maximal-inequality.

*Một hàm trội điều hòa.* Cố định $\varepsilon > 0$. Hàm $x \mapsto |G(x + i\varepsilon)|^{1/2}$ liên tục và dần tới $0$ ở vô cực. Cho $u$ là mở rộng Poisson của nó. Mở rộng này điều hòa với $t > 0$ và liên tục với $t \ge 0$ theo @thm:fpde-half-plane. Nó cũng dần tới $0$ ở vô cực. Với các giá trị biên có giá compact, điều này suy ra từ $P_t(x) \le \frac{1}{\pi \sqrt{x^2 + t^2}}$, và phần còn lại của các giá trị biên có thể nhỏ đều tùy ý.

Cho $V(x, t) = |G(x + i(t + \varepsilon))|^{1/2} - u(x, t)$ với $t \ge 0$. Hàm $V$ liên tục, bằng $0$ với $t = 0$, và dần tới $0$ ở vô cực. Nếu $V$ dương ở đâu đó, nó có một giá trị lớn nhất $m > 0$. Tập các điểm có $V = m$ là đóng trong nửa mặt phẳng $t > 0$. Theo @lem:hhs-square-root và tính chất giá trị trung bình của $u$ (@thm:harm-mean-value), $V$ không quá trung bình của nó trên các đường tròn nhỏ, nên tập này cũng mở. Khi đó $V = m$ với mọi $t > 0$, và điều này mâu thuẫn với $V = 0$ khi $t = 0$. Vậy $V \le 0$, tức là
$$ |G(x + i(t + \varepsilon))|^{1/2} \le \int P_t(x - y) \, |G(y + i\varepsilon)|^{1/2} \, dy . $$ {#eq:hhs-majorant}

*Giới hạn $\varepsilon \to 0$.* Hàm dưới dấu tích phân không quá $P_t(x - y) W(y)^{1/2}$. Hàm này khả tích: ở nơi $W \le 1$ nó không quá $P_t(x - y)$, và tập $\{W > 1\}$ có độ đo hữu hạn, nên $W^{1/2}$ khả tích trên tập này theo @prop:hmx-kolmogorov. Theo định lý hội tụ bị trội
$$ |(P_t * f)(x)| \le |G(x + it)| \le \Big( \int P_t(x - y) \, |h(y)|^{1/2} \, dy \Big)^2 \le \big( M(|h|^{1/2})(x) \big)^2 . $$
Bước cuối là phần 3 của @prop:hmx-poisson cho $|h|^{1/2} \in L^2$. Vì $M$ bị chặn trên $L^2$,
$$ \Big\lVert \sup_{t > 0} |P_t * f| \Big\rVert_1 \le C \int |h| \, dx \le C \big( \lVert f \rVert_1 + \lVert Hf \rVert_1 \big) . $$ {#eq:hhs-poisson-maximal}

*Từ nhân Poisson tới $M_\Phi$.* Nhân $P_1$ chỉ giảm như $x^{-2}$. Nhưng một tổng của ba bản co giãn giảm nhanh hơn:
$$ \Phi = \frac52 P_1 - 2 P_2 + \frac12 P_3 = \frac{60}{\pi (1 + x^2)(4 + x^2)(9 + x^2)} . $$
Ở đây $L = 5$, nên $\lVert \Phi \rVert_{(L)} < \infty$, và $\int \Phi = 1$. Ta có $\Phi_t = \frac52 P_t - 2 P_{2t} + \frac12 P_{3t}$, nên $M_\Phi f \le 5 \sup_t |P_t * f|$. Theo @thm:hhs-maximal và @eq:hhs-poisson-maximal, $f \in H^1$ và $\lVert f \rVert_{H^1} \le C (\lVert f \rVert_1 + \lVert Hf \rVert_1)$.
:::

Bước chuyển sang $f$ thực là cần thiết. Với $f$ phức, hàm $f + i Hf$ không kiểm soát $f$: nó bằng $0$ nếu $\hat f(\xi) = 0$ với mọi $\xi > 0$.

::: corollary cor:hhs-hilbert (Biến đổi Hilbert trên $H^1$) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
Biến đổi Hilbert ánh xạ $H^1(\mathbb{R})$ lên chính nó, và $H(Hf) = -f$ với mọi $f \in H^1(\mathbb{R})$.
:::

::: proof
Cho $f_m \to f$ trong $H^1$, trong đó các $f_m$ là các tổng hữu hạn của các bội của nguyên tử. Khi đó $Hf_m \to Hf$ trong $L^1$ theo @thm:hhs-singular, nên $H(Hf_m) \to H(Hf)$ theo độ đo. Vì $f_m \in L^2$, ta có $H(Hf_m) = -f_m$. Vậy $H(Hf) = -f$. Bây giờ $Hf$ và $H(Hf)$ thuộc $L^1$, và @thm:hhs-riesz cho $Hf \in H^1$.
:::

Nói riêng $\int f = \int Hf = 0$ nếu $f$ và $Hf$ thuộc $L^1(\mathbb{R})$.

::: check chk:hhs-riesz
1. Chứng minh dùng $|G|^{1/2}$ ở đâu, và vì sao dùng $|G|$ thì không được?
2. Hàm $f(x) = \frac{1}{1 + x^2}$ có thuộc $H^1(\mathbb{R})$ không? Còn $g(x) = \frac{x}{(1 + x^2)^2}$ thì sao?
3. Kiểm tra $\int \Phi = 1$ với $\Phi = \frac52 P_1 - 2P_2 + \frac12 P_3$, và tìm các số hạng $x^{-2}$ và $x^{-4}$ của $\Phi$ ở vô cực.
:::
