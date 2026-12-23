---
title: "Lời giải"
source: content/N12-spectral-theory/05-stone-theorem/solutions.md
source_hash: "64e45a3a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ston-opening
1. Theo @eq:ston-free-gaussian, $|U(t) u (0)|^2 = (1 + 16\pi^2 t^2)^{-1/2}$, bằng $1$ tại $t = 0$. Nó bằng $\frac12$ khi $1 + 16\pi^2 t^2 = 4$, tức là tại $t = \sqrt3 / 4\pi \approx 0.138$.
2. Biến đổi của $e^{-tH} u$ là $e^{-\pi (1 + 4\pi t) \xi^2}$, nên theo định lý Plancherel $\lVert e^{-tH} u \rVert^2 = \int e^{-2\pi (1 + 4\pi t) \xi^2} \, d\xi = (2 + 8\pi t)^{-1/2}$, trong khi $\lVert u \rVert^2 = 2^{-1/2}$. Vậy $\lVert e^{-tH} u \rVert = (1 + 4\pi t)^{-1/4} \lVert u \rVert < \lVert u \rVert$ với $t > 0$, và $e^{-tH}$ không phải là một phép đẳng cự.
:::

::: answer chk:ston-calculus
1. Cả hai hàm đều liên tục, nên @prop:ston-spectral-mapping cho bao đóng của các ảnh của $[0, \infty)$: $\sigma(e^{-A})$ là bao đóng của $(0, 1]$, tức là $[0, 1]$, và $\sigma(A^{1/2}) = [0, \infty)$.
2. Phổ đóng và nằm trong $[0, \infty)$, nên $a$ tồn tại. Theo phần 1, $\lVert e^{-A} \rVert = \lVert e^{-\lambda} \rVert_{E, \infty}$. Vì $\mathbb{R} \setminus \sigma(A)$ có độ đo $E$ bằng không (@prop:spub-spectrum-support) và $e^{-\lambda} \le e^{-a}$ trên $\sigma(A)$, chuẩn không vượt quá $e^{-a}$. Với $\varepsilon > 0$, $E((a - \varepsilon, a + \varepsilon)) \ne 0$ vì $a$ nằm trong giá $\sigma(A)$ của $E$, và $e^{-\lambda} > e^{-a - \varepsilon}$ ở đó, nên chuẩn ít nhất là $e^{-a - \varepsilon}$.
:::

::: answer chk:ston-groups
1. $\lVert (A - \lambda) x \rVert^2 = \int |s - \lambda|^2 \, d\mu_x(s) = 0$, nên $\mu_x$ tập trung trên $\{ \lambda \}$ và $\lVert x - E(\{ \lambda \}) x \rVert^2 = \mu_x(\mathbb{R} \setminus \{ \lambda \}) = 0$. Vậy $x = E(\{ \lambda \}) x$, và phần 3 của @prop:spub-integral cho $e^{itA} x = (e^{its} \chi_{\{\lambda\}})(A) x = e^{it\lambda} E(\{ \lambda \}) x = e^{it\lambda} x$.
2. $(e^{iat} x - x)/t \to i a x$ với mọi $x$, nên toán tử sinh là $a I$ với miền xác định $\mathcal{H}$.
:::

::: answer chk:ston-stone
1. $(V(t) x - x)/t = c \, (U(ct) x - x)/(ct)$. Vì $c \ne 0$, $ct \to 0$ đúng khi $t \to 0$, nên vế trái có giới hạn đúng khi $x \in D(A)$, và giới hạn đó là $c \, i A x = i (cA) x$.
2. Tích phân bằng $(1 - e^{-(1 - i\lambda) T})/(1 - i\lambda)$. Hiệu của nó với $1/(1 - i\lambda)$ là $e^{-(1 - i\lambda) T}/(1 - i\lambda)$, có môđun $e^{-T}/\sqrt{1 + \lambda^2}$.
:::

::: answer chk:ston-cores
1. $\langle f, D f \rangle = -i \int f (x f' + \frac12 f) \, dx$. Tích phân từng phần cho $\int x f f' \, dx = \frac12 \int x (f^2)' \, dx = -\frac12 \int f^2 \, dx$, nên tích phân triệt tiêu.
2. Nếu $f$ có giá trong $[a, b]$ với $a > 0$, thì $U(\theta) f$ trơn với giá trong $[e^{-\theta} a, e^{-\theta} b] \subset (0, \infty)$. Hàm tịnh tiến $f(x + s)$ có giá trong $[a - s, b - s]$, tập này gặp $(-\infty, 0)$ khi $s > a$, nên nó không nằm trong không gian con khi $f \ne 0$.
:::

::: answer chk:ston-rage
1. $\mu_x = \frac13 (\delta_{2\pi} + \delta_{6\pi} + \delta_{10\pi})$, nên giới hạn là $3 \cdot \frac19 = \frac13$.
2. Với $K = I$, trung bình theo thời gian là $\lVert x \rVert^2$ với mọi $T$. Trong số chiều vô hạn $I$ không compact, và trong số chiều hữu hạn mọi độ đo phổ là một tổng hữu hạn các nguyên tử, nên $\mathcal{H}_c = \{ 0 \}$. Trong cả hai trường hợp, định lý không áp dụng cho $K = I$ và $x \ne 0$.
:::

::: answer chk:ston-trotter
1. Các ma trận đường chéo giao hoán với nhau, và $e^{itA/n}$, $e^{itB/n}$ là các ma trận đường chéo với các phần tử $e^{ita_j/n}$, $e^{itb_j/n}$. Tích của chúng có các phần tử $e^{it(a_j + b_j)/n}$, và lũy thừa bậc $n$ của tích có các phần tử $e^{it(a_j + b_j)}$, chính là các phần tử của $e^{it(A + B)}$.
2. Sai khác các số hạng bậc $\tau^3$, $e^{i\tau A} e^{i\tau B} = (1 + i\tau A - \frac{\tau^2}{2} A^2)(1 + i\tau B - \frac{\tau^2}{2} B^2) = 1 + i\tau (A + B) - \frac{\tau^2}{2} (A^2 + 2AB + B^2)$, và $e^{i\tau(A + B)} = 1 + i\tau (A + B) - \frac{\tau^2}{2} (A^2 + AB + BA + B^2)$. Hiệu là $-\frac{\tau^2}{2} (AB - BA)$. Với $M = \lVert A \rVert + \lVert B \rVert$, các số hạng bị bỏ qua của mỗi vế có chuẩn không quá $\sum_{k \ge 3} (|\tau| M)^k / k! \le (|\tau| M)^3 e^{|\tau| M}$.
:::

::: answer chk:ston-computing
1. Ma trận $F_{jk} = e^{-2\pi i jk/N}/\sqrt N$ có các cột trực chuẩn, vì $\frac1N \sum_j e^{2\pi i j (k - l)/N} = \delta_{kl}$, nên nó là unita. Phép biến đổi là $\sqrt N F$ và phép biến đổi ngược chia cho $N$ là $F^* / \sqrt N$, nên một bước tách là một tích của $F$, $F^*$ và các ma trận đường chéo với các phần tử có môđun $1$. Vậy nó là unita, và nó giữ nguyên $h \sum_j |u_j|^2$.
2. Trung bình là $\frac14 + \frac14 + 2 \cdot \frac14 \operatorname{sinc}(T\delta) = \frac12 + \frac{\sin(T\delta)}{2T\delta}$. Giới hạn của nó là $\frac12$, và hiệu không vượt quá $1/(2T\delta) \le \frac{1}{100}$ với $T \ge 50/\delta$.
:::

::: solution exr:ston-multiplication-generator
Vì $|e^{itg}| = 1$, $U(t)$ là một phép đẳng cự với nghịch đảo $U(-t)$, nên nó là unita, và $U(s) U(t) = U(s + t)$ theo từng điểm. $\lVert U(t) u - u \rVert^2 = \int |e^{itg} - 1|^2 |u|^2 \, d\mu$, trong đó hàm dưới dấu tích phân dần tới $0$ và không vượt quá $4 |u|^2$, nên định lý hội tụ bị trội cho tính liên tục tại $0$, và điều đó là đủ.

Cho $A$ là toán tử sinh. Nếu $g u \in L^2$, thì $(e^{itg} - 1)/t \to i g$ theo từng điểm, và $|(e^{itg} - 1)/t| \le |g|$ vì $|e^{iy} - 1| \le |y|$. Vậy $|(e^{itg} - 1) u / t - i g u|^2 \le 4 |g u|^2$, và định lý hội tụ bị trội cho $(U(t) u - u)/t \to i g u$. Vậy $M_g \subset A$. Đảo lại, cho $u \in D(A)$, nên $(U(t) u - u)/t \to w$ trong $L^2$. Với một dãy $t_k \to 0$, một dãy con hội tụ tới $w$ hầu khắp nơi. Theo từng điểm, các thương dần tới $i g u$, nên $w = i g u$ hầu khắp nơi. Khi đó $g u = -i w \in L^2$, và $A u = g u$. Vậy $A = M_g$.
:::

::: solution exr:ston-weyl-relations
Theo @ex:spub-multiplication-pvm, $e^{itQ}$ là phép nhân với $e^{itx}$. Theo @ex:ston-translations, $(e^{isP} u)(x) = u(x + s)$. Khi đó
$$ (e^{isP} e^{itQ} u)(x) = e^{it(x + s)} u(x + s) = e^{ist} (e^{itQ} e^{isP} u)(x) . $$
Cho $u \in \mathcal{S}(\mathbb{R})$. Với mỗi $t$, $e^{itQ} u \in \mathcal{S} \subset D(P)$, và lấy đạo hàm hệ thức theo $s$ tại $s = 0$ với phần 2 của @prop:ston-exp cho $i P e^{itQ} u = it e^{itQ} u + e^{itQ} i P u$, tức là
$$ P \, \frac{e^{itQ} u - u}{t} = e^{itQ} u + \frac{e^{itQ} P u - P u}{t} . $$
Khi $t \to 0$, thương ở vế trái dần tới $i Q u$ theo @exr:ston-multiplication-generator, và vế phải dần tới $u + i Q P u$, vì $P u \in \mathcal{S} \subset D(Q)$. Vì $P$ đóng, $i Q u \in D(P)$ và $i P Q u = u + i Q P u$. Nhân với $-i$ cho $(P Q - Q P) u = -i u$.
:::

::: solution exr:ston-oscillator-period
Theo @prop:plch-hermite-transform và đoạn văn trước nó, $e_n$ là một bội của $H_n(\sqrt{2\pi} x) e^{-\pi x^2}$ với $H_n(-y) = (-1)^n H_n(y)$, nên $\Pi e_n = (-1)^n e_n$. Theo @prop:spub-oscillator, $e^{-it\bar H} e_n = e^{-2\pi i t (2n + 1)} e_n$. Tại $t = \frac14$ thừa số là $e^{-i\pi/2} e^{-i\pi n} = -i (-1)^n$, nên $e^{-i\bar H/4}$ và $-i\Pi$ trùng nhau trên cơ sở $e_n$. Cả hai bị chặn, nên chúng bằng nhau. Tại $t = \frac12$ thừa số là $e^{-i\pi(2n + 1)} = -1$, nên $e^{-i\bar H/2} = -I$, và bình phương lên cho $e^{-i\bar H} = I$. Vậy nhóm có chu kỳ $1$, và $e^{-i(t + 1/2)\bar H} = -e^{-it\bar H}$. Cuối cùng $e^{-i\bar H/4} u = -i \Pi u = -i e^{-\pi(x + a)^2}$: sau một phần tư chu kỳ, hàm Gauss nằm tại điểm đối xứng gương.
:::

::: solution exr:ston-dilation-unitary
Với $y = e^\theta x$, $dy = e^{n\theta} dx$, nên $\int |e^{n\theta/2} f(e^\theta x)|^2 \, dx = \int |f(y)|^2 \, dy$, và $U(\theta)$ là một phép đẳng cự. Tiếp theo $(U(\theta) U(\varphi) f)(x) = e^{n\theta/2} e^{n\varphi/2} f(e^\varphi e^\theta x) = (U(\theta + \varphi) f)(x)$. Vì $U(0) = I$, $U(-\theta)$ là một nghịch đảo hai phía của $U(\theta)$, nên $U(\theta)$ là toàn ánh và là unita. Với hàm Gauss,
$$ \langle g, U(\theta) g \rangle = e^{n\theta/2} \int e^{-\pi (1 + e^{2\theta}) |x|^2} \, dx = e^{n\theta/2} (1 + e^{2\theta})^{-n/2} , $$
và $\lVert g \rVert^2 = 2^{-n/2}$, nên tỉ số là $(2 e^\theta / (1 + e^{2\theta}))^{n/2} = (\cosh \theta)^{-n/2}$.
:::

::: solution exr:ston-exp-multiplication
Cho $W$, $(X, \mu)$ và $g$ như trong @thm:spub-multiplication-form. Khi đó $W^{-1} e^{itA} W = M_{e^{itg}}$, và $W^{-1} D(A) = D(M_g)$. Một toán tử unita $W$ chuyển tính liên tục mạnh, luật nhóm, tính unita và giới hạn của các thương từ không gian này sang không gian kia: $(e^{itA} x - x)/t = W (M_{e^{itg}} W^{-1} x - W^{-1} x)/t$, hội tụ đúng khi thương ở bên trong hội tụ. Vậy phần 1 và phần 2 cho $A$ là phần 1 và phần 2 cho $M_g$, chính là @exr:ston-multiplication-generator. Với phần 3, $|e^{itg} g u| = |g u|$, nên $M_{e^{itg}}$ biến $D(M_g)$ lên chính nó và ở đó giao hoán với $M_g$, theo từng điểm. Liên hợp ngược lại cho $U(t) D(A) = D(A)$ và $A U(t) x = U(t) A x$. Khi đó $(U(t + h) x - U(t) x)/h = U(t) (U(h) x - x)/h \to U(t) i A x = i A U(t) x$.
:::

::: solution exr:ston-spectral-mapping
Cho $\Omega_\varepsilon = \{ \lambda : |f(\lambda) - z| < \varepsilon \}$. Nếu $z$ không nằm trong miền giá trị cốt yếu theo $E$, thì $E(\Omega_\varepsilon) = 0$ với một $\varepsilon > 0$ nào đó. Cho $h = (f - z)^{-1}$ ngoài $\Omega_\varepsilon$ và $h = 0$ trên tập đó. Khi đó $|h| \le 1/\varepsilon$, nên $h(A)$ bị chặn, và $(f - z) h = 1$ ngoài tập $\Omega_\varepsilon$ có độ đo $E$ bằng không. Theo phần 3 của @prop:spub-integral, $(f(A) - z) h(A) = ((f - z) h)(A) = I$ và $h(A) (f(A) - z) \subset I$, dùng $f(A) - z = (f - z)(A)$. Vậy $f(A) - z$ có nghịch đảo bị chặn $h(A)$, và $z \notin \sigma(f(A))$.

Nếu $z$ nằm trong miền giá trị cốt yếu theo $E$, cho $\varepsilon > 0$ và lấy một vectơ đơn vị $x$ trong ảnh của $E(\Omega_\varepsilon)$. Khi đó $\mu_x$ tập trung trên $\Omega_\varepsilon$, ở đó $|f| < |z| + \varepsilon$, nên $x \in D(f(A))$ và $\lVert (f(A) - z) x \rVert^2 = \int_{\Omega_\varepsilon} |f - z|^2 \, d\mu_x \le \varepsilon^2$. Một nghịch đảo bị chặn $R$ sẽ cho $1 = \lVert R (f(A) - z) x \rVert \le \lVert R \rVert \varepsilon$ với mọi $\varepsilon$, điều này không thể xảy ra. Vậy $z \in \sigma(f(A))$.

Cho $f$ liên tục. Nếu $z = f(\lambda_0)$ với $\lambda_0 \in \sigma(A) = \operatorname{supp} E$ (@prop:spub-spectrum-support), thì $\Omega_\varepsilon$ là một tập mở chứa $\lambda_0$, nên $E(\Omega_\varepsilon) \ne 0$. Vậy $f(\sigma(A))$ nằm trong miền giá trị cốt yếu, và miền này đóng, vì phần bù của nó mở theo định nghĩa. Đảo lại, nếu $z$ không nằm trong bao đóng của $f(\sigma(A))$, thì $|f - z| \ge \varepsilon$ trên $\sigma(A)$ với một $\varepsilon > 0$ nào đó, nên $\Omega_\varepsilon \subset \mathbb{R} \setminus \sigma(A)$ có độ đo $E$ bằng không.

Với $A = M_x$ trên $L^2(\mathbb{R})$, $E(\mathbb{Q})$ là phép nhân với $\chi_{\mathbb{Q}}$, bằng $0$ vì $\mathbb{Q}$ là một tập có độ đo không. Vậy $\chi_{\mathbb{Q}} = 0$ ngoài một tập có độ đo $E$ bằng không, $\chi_{\mathbb{Q}}(A) = 0$, và $\sigma(\chi_{\mathbb{Q}}(A)) = \{ 0 \}$, mặc dù $\chi_{\mathbb{Q}}$ nhận các giá trị $0$ và $1$ trên $\sigma(A) = \mathbb{R}$.
:::

::: solution exr:ston-fractional
Với $\lambda > 0$, phép thế $u = t\lambda$ cho $\int_0^\infty (1 - e^{-t\lambda}) t^{-1-s} \, dt = \lambda^s \int_0^\infty (1 - e^{-u}) u^{-1-s} \, du$. Tích phân từng phần, với các số hạng biên $(1 - e^{-u}) u^{-s}/s$ dần tới $0$ tại $0$ và tại $\infty$, biến tích phân cuối thành $\frac1s \int_0^\infty e^{-u} u^{-s} \, du = \Gamma(1 - s)/s$. Với $\lambda = 0$ cả hai vế của @eq:ston-subordination triệt tiêu.

Vì $0 \le 1 - e^{-t\lambda} \le \min(1, t\lambda)$ với $\lambda \ge 0$, @eq:spub-unbounded-norm cho $\lVert x - e^{-tA} x \rVert \le \min(\lVert x \rVert, t \lVert A x \rVert)$. Ánh xạ $t \mapsto e^{-tA} x$ liên tục theo phần 3 của @prop:ston-calculus-rules, và chuẩn của hàm dưới dấu tích phân không vượt quá $\lVert A x \rVert t^{-s}$ gần $0$ và $\lVert x \rVert t^{-1-s}$ gần $\infty$, nên tích phân hội tụ theo chuẩn.

Cho $0 < a < b$ và $h_{a, b}(\lambda) = \int_a^b (1 - e^{-t\lambda}) t^{-1-s} \, dt$, một hàm bị chặn trên $[0, \infty)$. Một tổng Riemann $\sum_k (x - e^{-t_k A} x) t_k^{-1-s} \Delta t_k$ là $r(A) x$ với hàm $r(\lambda) = \sum_k (1 - e^{-t_k \lambda}) t_k^{-1-s} \Delta t_k$. Các hàm này bị chặn bởi $\sum_k t_k^{-1-s} \Delta t_k$, đều với các phân hoạch đủ mịn, và dần theo từng điểm tới $h_{a, b}$, nên theo phần 3 của @prop:ston-calculus-rules các tổng Riemann dần tới $h_{a, b}(A) x$. Vậy tích phân trên $[a, b]$ là $h_{a, b}(A) x$. Khi $a \to 0$ và $b \to \infty$, $h_{a, b}(\lambda)$ tăng tới $\Gamma(1 - s) \lambda^s / s$ theo @eq:ston-subordination, và $\lambda^s \le 1 + \lambda$, hàm này thuộc $L^2(\mu_x)$ với $x \in D(A)$. Phần 3 của @prop:ston-calculus-rules, với $F = \Gamma(1 - s)(1 + \lambda)/s$, cho $h_{a, b}(A) x \to \frac{\Gamma(1 - s)}{s} A^s x$, chính là @eq:ston-fractional.

Với $A = -\Delta$, @prop:ston-multiplier với $m(\lambda) = \lambda^s$ cho nhân tử $(4\pi^2 |\xi|^2)^s = (2\pi |\xi|)^{2s}$ trên miền xác định gồm các $u$ với $|\xi|^{2s} \hat u \in L^2$. Vì $(1 + r)^p \ge \max(1, r^p) \ge \frac12 (1 + r^p)$ với $r \ge 0$ và $p > 0$, $(1 + |\xi|^2)^{2s}$ nằm giữa $\frac12 (1 + |\xi|^{4s})$ và $2^{2s} (1 + |\xi|^{4s})$, nên miền xác định này là $H^{2s}(\mathbb{R}^n)$.
:::

::: solution exr:ston-weak-continuity
Vì $U(t)$ là một phép đẳng cự, $\lVert U(t) x - x \rVert^2 = \lVert U(t) x \rVert^2 + \lVert x \rVert^2 - 2 \operatorname{Re} \langle x, U(t) x \rangle = 2 \lVert x \rVert^2 - 2 \operatorname{Re} \langle x, U(t) x \rangle$. Khi $t \to 0$, $\langle x, U(t) x \rangle \to \langle x, x \rangle$, nên vế phải dần tới $0$, và tính liên tục tại $0$ cho tính liên tục khắp nơi.

Với các phép co, đẳng thức trở thành một bất đẳng thức, $\lVert T x - x \rVert^2 \le 2 \lVert x \rVert^2 - 2 \operatorname{Re} \langle x, T x \rangle$, nên tính liên tục yếu tại $0$ vẫn cho $T(t) x \to x$. Với một nửa nhóm $T(t)$, $t \ge 0$, gồm các phép co, điều này cho tính liên tục trên $[0, \infty)$, vì $\lVert T(t + h) x - T(t) x \rVert \le \lVert T(h) x - x \rVert$ và $\lVert T(t - h) x - T(t) x \rVert \le \lVert x - T(h) x \rVert$ với $0 < h \le t$. Một nhóm các phép co đã là unita: $T(t)$ và nghịch đảo $T(-t)$ của nó đều có chuẩn không quá $1$, nên $T(t)$ là một phép đẳng cự khả nghịch.
:::

::: solution exr:ston-ac-decay
Cho $y = x \in \mathcal{H}_{ac}$. Khi đó $\mu_x \ll \lambda$, và @thm:radn-radon-nikodym cho $\mu_x = \rho \, d\lambda$ với $0 \le \rho \in L^1(\mathbb{R})$. Theo @eq:ston-return, $\langle x, e^{-itA} x \rangle = \int e^{-it\lambda} \rho(\lambda) \, d\lambda = \hat \rho(t/2\pi)$, dần tới $0$ khi $|t| \to \infty$ theo @thm:ftr-riemann-lebesgue. Với $y \in \mathcal{H}_{ac}$, đẳng thức phân cực trong chứng minh của @thm:ston-rage viết $\langle y, e^{-itA} x \rangle$ dưới dạng $\frac14 \sum_k i^k \langle v_k, e^{-itA} v_k \rangle$ với $v_k = x + i^k y \in \mathcal{H}_{ac}$, và mỗi số hạng dần tới $0$. Với $y$ tổng quát, $e^{-itA} x \in \mathcal{H}_{ac}$, nên $\langle y, e^{-itA} x \rangle = \langle P_{ac} y, e^{-itA} x \rangle \to 0$, trong đó $P_{ac}$ là phép chiếu lên $\mathcal{H}_{ac}$.

Với $u = 2^{1/4} e^{-\pi x^2}$, $|\hat u|^2 = \sqrt2 e^{-2\pi \xi^2}$ và nhân tử của $e^{-itH}$ là $e^{-4\pi^2 i t \xi^2}$, nên $\langle u, e^{-itH} u \rangle = \sqrt2 \int e^{-\pi (2 + 4\pi i t) \xi^2} \, d\xi = (1 + 2\pi i t)^{-1/2}$. Môđun của nó là $(1 + 4\pi^2 t^2)^{-1/4} \sim |2\pi t|^{-1/2}$.
:::

::: solution exr:ston-half-line
$\int_t^\infty |u(x - t)|^2 \, dx = \lVert u \rVert^2$, nên $S(t)$ là một phép đẳng cự, và ảnh của nó nằm trong tập các hàm triệt tiêu trên $(0, t)$, nên nó không là toàn ánh với $t > 0$. Luật nửa nhóm đúng theo từng điểm. Với $u \in C_c(0, \infty)$, $S(t) u \to u$ đều với giá trong một tập bị chặn cố định, nên cũng trong $L^2$; vì các $S(t)$ là các phép đẳng cự, điều này mở rộng cho mọi $u$, và tính liên tục tại $t > 0$ suy ra như trong @exr:ston-weak-continuity. Từ $\langle v, S(t) u \rangle = \int_t^\infty \overline{v(x)} u(x - t) \, dx = \int_0^\infty \overline{v(y + t)} u(y) \, dy$, $(S(t)^* v)(x) = v(x + t)$.

Với $u \in D(B)$, mở rộng $\tilde u$ của $u$ bởi $0$ nằm trong $H^1(\mathbb{R})$, vì $u(0) = 0$, và $S(t) u$ là thu hẹp của $\tilde u(\cdot - t)$. Theo @ex:ston-translations, $(\tilde u(\cdot - t) - \tilde u)/t \to -\tilde u'$ trong $L^2(\mathbb{R})$, và thu hẹp lại cho $(S(t) u - u)/t \to -u'$. Chuẩn đồ thị của $B$ là chuẩn $H^1$, và $|u(0)|^2 \le 2 \lVert u \rVert \lVert u' \rVert$, từ $|u(0)|^2 = -\int_0^\infty (|u|^2)' \, dx$, nên $D(B)$ đóng trong $H^1(0, \infty)$ và $B$ đóng. Tích phân từng phần với $u(0) = v(0) = 0$ chứng tỏ rằng $B$ đối xứng. Thử $\langle v, B u \rangle = \langle w, u \rangle$ với $u \in C_c^\infty(0, \infty)$ chứng tỏ rằng $v \in D(B^*)$ có đạo hàm yếu $i w$, nên $B^* = -i \frac{d}{dx}$ trên toàn bộ $H^1(0, \infty)$, không có điều kiện biên. Khi đó $\ker(B^* - i)$ được sinh bởi $e^{-x}$, và $\ker(B^* + i)$ sẽ được sinh bởi $e^x \notin L^2$, nên $(n_+, n_-) = (1, 0)$. Nếu một nhóm unita có $U(t) = S(t)$ với $t \ge 0$, thì $S(t)$ sẽ là unita, nhưng nó không phải như vậy.

Cho $T$ tự liên hợp với $B \subset T$. Vì $n_- = 0$, $\operatorname{ran}(B - i)$ trù mật, và nó đóng vì $B$ đóng và $\lVert (B - i) u \rVert \ge \lVert u \rVert$. Vậy $\operatorname{ran}(B - i) = L^2(0, \infty)$. Với $x \in D(T)$, chọn $y \in D(B)$ với $(B - i) y = (T - i) x$. Khi đó $(T - i)(x - y) = 0$, và $T - i$ là đơn ánh, nên $x = y$. Do đó $T = B$. Nhưng $\operatorname{ran}(B + i) = K_+^\perp \ne L^2(0, \infty)$, nên $B$ không tự liên hợp, mâu thuẫn.
:::

::: solution exr:ston-rage-pp
Nếu $A x = \lambda x$, thì $\mu_x = \lVert x \rVert^2 \delta_\lambda$ theo @chk:ston-groups, nên các vectơ riêng nằm trong không gian con đóng $\mathcal{H}_{pp}$, và bao đóng của không gian sinh bởi chúng cũng vậy. Đảo lại, cho $x \in \mathcal{H}_{pp}$, nên $\mu_x$ tập trung trên một tập đếm được $\{ \lambda_k \}$. Khi đó $\lVert x - \sum_{k \le m} E(\{ \lambda_k \}) x \rVert^2 = \mu_x(\mathbb{R} \setminus \{ \lambda_1, \dots, \lambda_m \}) \to 0$, và mỗi $E(\{ \lambda_k \}) x$ là một vectơ riêng với trị riêng $\lambda_k$, theo phần 3 của @prop:spub-integral. Chúng trực giao với nhau, nên $x = \sum_k c_k \varphi_k$ với các vectơ riêng trực chuẩn.

Khi đó $e^{-itA} x = \sum_k c_k e^{-it\lambda_k} \varphi_k$ nằm trong $K = \{ \sum_k a_k \varphi_k : |a_k| = |c_k| \}$. $K$ đóng: nếu $\sum_k a_k^{(j)} \varphi_k \to v$, thì các hệ số hội tụ và $v \in K$. $K$ hoàn toàn bị chặn: với $\varepsilon > 0$ cho trước, chọn $m$ với $\sum_{k > m} |c_k|^2 \le \varepsilon^2$; các vectơ $\sum_{k \le m} a_k \varphi_k$ lập thành một tập compact trong một không gian có số chiều $m$, được phủ bởi hữu hạn hình cầu bán kính $\varepsilon$, và mọi điểm của $K$ cách một trong các tâm của chúng không quá $2\varepsilon$. Vậy $K$ compact, và quỹ đạo có bao đóng compact.

Cho $A = H$, $f_R(v) = \lVert \chi_{\{|x| > R\}} v \rVert$, và $K'$ là bao đóng của quỹ đạo. Mỗi $f_R$ liên tục, $f_R$ giảm khi $R$ tăng, và $f_R(v) \to 0$ với mỗi $v$ theo định lý hội tụ bị trội. Theo định lý Dini trên tập compact $K'$, $\sup_{K'} f_R \to 0$, và đó là điều cần chứng minh.
:::

::: solution exr:ston-oscillator-core
Các $\Phi_k$ nằm trong $\mathcal{S}(\mathbb{R}^n)$, và $H_n \Phi_k = \sum_j (-\partial_j^2 + 4\pi^2 x_j^2) \Phi_k = 2\pi (2|k| + n) \Phi_k$ theo các phương trình một chiều $H e_m = 2\pi(2m + 1) e_m$. Cho $\lambda_k = 2\pi(2|k| + n)$. Với $u \in \mathcal{S}(\mathbb{R}^n)$, tích phân từng phần cho $\langle \Phi_k, H_n u \rangle = \lambda_k \langle \Phi_k, u \rangle$, nên $\sum_k \lambda_k^2 |\langle \Phi_k, u \rangle|^2 = \lVert H_n u \rVert^2 < \infty$. Vậy $u \in D(\bar H_n)$ và $\bar H_n u = H_n u$, và $\bar H_n$ mở rộng $H_n$.

Không gian $D_0$ sinh bởi các $\Phi_k$ trù mật, nằm trong $D(\bar H_n)$, và $e^{-it\bar H_n}$ nhân mỗi $\Phi_k$ với $e^{-it\lambda_k}$, nên $D_0$ bất biến. Theo @thm:ston-core, với $t$ thay bằng $-t$, $D_0$ là một lõi của $\bar H_n$. Vì $D_0 \subset \mathcal{S} \subset D(\bar H_n)$, bao đóng của $H_n$ chứa bao đóng của thu hẹp của $\bar H_n$ lên $D_0$, chính là $\bar H_n$, và nó nằm trong toán tử đóng $\bar H_n$. Vậy $\mathcal{S}$ là một lõi, và $\bar H_n$ là bao đóng của $H_n$.

Các phép co giãn biến $\mathcal{S}$ lên chính nó, và theo @prop:ston-dilation, với $V = |x|^2$ và $\beta = -2$, $U(\theta) H_n U(\theta)^{-1} = e^{-2\theta} (-\Delta) + 4\pi^2 e^{2\theta} |x|^2$ trên $\mathcal{S}$. Với $e^{2\theta} = 1/2\pi$, đây là $2\pi (-\Delta + |x|^2)$. Vậy $-\Delta + |x|^2$ trên $\mathcal{S}$ là $\frac{1}{2\pi} U(\theta) H_n U(\theta)^{-1}$, bao đóng của nó là $\frac{1}{2\pi} U(\theta) \bar H_n U(\theta)^{-1}$, tự liên hợp với $\mathcal{S}$ là một lõi, và các vectơ riêng $U(\theta) \Phi_k$ của nó có các trị riêng $\lambda_k / 2\pi = 2|k| + n$.
:::

::: solution exr:ston-euler-rate
Cho $a = n \log(1 + \frac sn)$ và $b = s$, nên $0 \le b - a \le \frac{s^2}{2n}$ và hiệu trong $\delta_n$ là $e^{-a} - e^{-b} \in [0, e^{-a} (b - a)]$. Với $s \le \sqrt n$, $a \ge s - \frac{s^2}{2n} \ge s - \frac12$, nên hiệu không vượt quá $e^{1/2} \frac{s^2 e^{-s}}{2n} \le \frac{2 e^{-3/2}}{n} < \frac1n$, vì $s^2 e^{-s} \le 4 e^{-2}$. Với $s \ge \sqrt n$, hiệu không vượt quá $(1 + \frac sn)^{-n} \le (1 + \frac{1}{\sqrt n})^{-n}$, và $n \log(1 + \frac{1}{\sqrt n}) \ge \sqrt n - \frac12$. Cuối cùng $e^{1/2 - \sqrt n} \le \frac1n$ có nghĩa là $r - \frac12 \ge 2 \log r$ với $r = \sqrt n \ge 1$; hàm $r - \frac12 - 2 \log r$ đạt giá trị nhỏ nhất $\frac32 - 2 \log 2 > 0$ tại $r = 2$. Vậy $\delta_n \le \frac1n$, và @prop:ston-euler cho cận của toán tử.

Với $s$ cố định, $a = s - \frac{s^2}{2n} + O(n^{-2})$, nên $n (e^{-a} - e^{-s}) \to \frac{s^2}{2} e^{-s}$, có giá trị lớn nhất là $2 e^{-2}$ tại $s = 2$. Vậy $\liminf n \delta_n \ge 2 e^{-2}$. Với $s \le n^{1/3}$, $n (e^{-a} - e^{-b}) \le e^{s^2/2n} \frac{s^2}{2} e^{-s} \le e^{n^{-1/3}/2} \, 2 e^{-2}$, và với $s \ge n^{1/3}$ nó không vượt quá $n (1 + n^{-2/3})^{-n} \le n e^{-n^{1/3} + n^{-1/3}/2} \to 0$. Vậy $\limsup n \delta_n \le 2 e^{-2}$.
:::

::: solution exr:ston-strang-order
Sai khác các số hạng bậc $\tau^3$, tích $S(\tau)$ của ba chuỗi là $1 + i\tau (A + B) + (i\tau)^2 c_2$ với
$$ c_2 = \frac{A^2}{8} + \frac{B^2}{2} + \frac{A^2}{8} + \frac{A B}{2} + \frac{A^2}{4} + \frac{B A}{2} = \frac{(A + B)^2}{2} , $$
chính là hệ số của $(i\tau)^2$ trong $V(\tau)$. Với $M = \lVert A \rVert + \lVert B \rVert$, các số hạng có bậc ít nhất $3$ trong mỗi biểu thức $S(\tau)$ và $V(\tau)$ có chuẩn không quá $\sum_{k \ge 3} (|\tau| M)^k / k! \le (|\tau| M)^3 e^{|\tau| M}$, nên $\lVert S(\tau) - V(\tau) \rVert \le 2 (|\tau| M)^3 e^{|\tau| M}$. Tổng thu gọn ở bước 2 trong chứng minh của @thm:ston-trotter, với các thừa số unita, cho $\lVert S(t/n)^n - V(t) \rVert \le n \lVert S(t/n) - V(t/n) \rVert \le 2 M^3 e^M |t|^3 / n^2$ với $|t| \le 1$.

$S(-\tau) = e^{-i\tau A/2} e^{-i\tau B} e^{-i\tau A/2}$ là nghịch đảo của $S(\tau)$, vì các thừa số triệt tiêu lẫn nhau từ giữa ra. Với $|\tau|$ nhỏ, $\lVert S(\tau) - I \rVert < 1$, và $L(\tau) = \log S(\tau)$, định nghĩa bằng chuỗi lũy thừa của lôgarit, là một hàm giải tích của $\tau$ với $e^{L(\tau)} = S(\tau)$. Lôgarit của nghịch đảo của một toán tử gần $I$ là số đối của lôgarit của nó, nên $L(-\tau) = -L(\tau)$, và chuỗi lũy thừa của $L$ chỉ có các số hạng bậc lẻ: $L(\tau) = i\tau (A + B) + \tau^3 L_3 + \tau^5 L_5 + \dots$. Vậy $S(\tau) = e^{i\tau (A + B) + \tau^3 L_3 + O(\tau^5)}$, không có số hạng bậc $\tau^2$ hay $\tau^4$ trong số mũ.
:::

::: solution exr:ston-stone-announcement
1. $\varphi_x$ liên tục, và vì $U(t_k - t_j) = U(t_j)^* U(t_k)$, $\sum_{j, k} \overline{c_j} c_k \varphi_x(t_k - t_j) = \lVert \sum_k c_k U(t_k) x \rVert^2 \ge 0$. Định lý Bochner cho $\mu_x$, và $\mu_x(\mathbb{R}) = \varphi_x(0) = \lVert x \rVert^2$.
2. Cho $\mu_{y, x} = \frac14 \sum_k i^k \mu_{x + i^k y}$. Theo đẳng thức phân cực trong chứng minh của @thm:ston-rage, $\langle y, U(t) x \rangle = \int e^{it\lambda} \, d\mu_{y, x}$. Một độ đo phức hữu hạn được xác định bởi biến đổi của nó: biến đổi của $\overline \nu$ là $\overline{\hat\nu(-t)}$, nên phần thực và phần ảo của $\nu$ có biến đổi bằng không khi $\nu$ có biến đổi bằng không, và một độ đo thực $\nu^+ - \nu^-$ với biến đổi bằng không có $\nu^+ = \nu^-$ theo tính duy nhất trong định lý Bochner. Vậy $\mu_{y, x}$ là nửa song tuyến tính theo $(y, x)$, và $|\mu_{y, x}(\Omega)| \le \frac14 \sum_k \lVert x + i^k y \rVert^2 = \lVert x \rVert^2 + \lVert y \rVert^2$. Thay $x$, $y$ bằng $s x$, $y/s$ cho $|\mu_{y, x}(\Omega)| \le 2 \lVert x \rVert \lVert y \rVert$, nên $E(\Omega)$ bị chặn. Từ $\langle x, U(t) y \rangle = \overline{\langle y, U(-t) x \rangle}$ và tính duy nhất, $\mu_{x, y} = \overline{\mu_{y, x}}$, nên $E(\Omega)$ tự liên hợp.
3. $\langle y, U(t) U(s) x \rangle = \langle y, U(t + s) x \rangle = \int e^{it\lambda} e^{is\lambda} \, d\mu_{y, x}$, nên $\mu_{y, U(s) x} = e^{is\lambda} \mu_{y, x}$. Tương tự, $\mu_{U(-s) y, x} = \overline{\mu_{x, U(-s) y}} = e^{is\lambda} \mu_{y, x}$, nên $\langle y, E(\Omega) U(s) x \rangle = \langle y, U(s) E(\Omega) x \rangle$. Khi đó $\langle y, U(t) E(\Omega') x \rangle = \langle y, E(\Omega') U(t) x \rangle = \int_{\Omega'} e^{it\lambda} \, d\mu_{y, x}$, nên $\mu_{y, E(\Omega') x} = \chi_{\Omega'} \mu_{y, x}$, và lấy giá trị tại $\Omega$ cho $E(\Omega) E(\Omega') = E(\Omega \cap \Omega')$. Vậy mỗi $E(\Omega)$ là một phép chiếu trực giao, $E(\mathbb{R}) = U(0) = I$, và tính cộng tính đếm được đúng theo nghĩa yếu, do đó đúng theo nghĩa mạnh cho các phép chiếu trực giao $E(\Omega_k)$ của các tập rời nhau.
4. $A$ tự liên hợp theo @prop:spub-integral, và $\langle y, e^{itA} x \rangle = \int e^{it\lambda} \, d\mu_{y, x} = \langle y, U(t) x \rangle$, nên $U(t) = e^{itA}$.

Con đường này chỉ dùng tính liên tục của $t \mapsto \langle x, U(t) x \rangle$, trong định lý Bochner, và tìm $E$ trước $A$. Chứng minh của @thm:ston-stone dùng tính liên tục mạnh để lập các tích phân vectơ $x_\varphi$ làm cho $D(A)$ trù mật và cho ra giải thức trong @eq:ston-resolvent-laplace, và nó tìm $A$ trước. Phần giải tích mà chứng minh thứ hai làm trực tiếp được giấu trong định lý Bochner.
:::

::: solution exr:ston-ruelle
Viết $M_R(v)$ cho giới hạn của trung bình theo thời gian của $\lVert \chi_R e^{-itH} v \rVert^2$ khi nó tồn tại, và $N_R(v) = \sup_t \lVert (1 - \chi_R) e^{-itH} v \rVert$.

Cho $x \in \mathcal{H}_c \cap D(H)$. Vì $P_c$ giao hoán với $H$, $(H + i) x \in \mathcal{H}_c$, và $\chi_R e^{-itH} x = \chi_R (H + i)^{-1} e^{-itH} (H + i) x$, nên @thm:ston-rage với toán tử compact $K = \chi_R (H + i)^{-1}$ cho $M_R(x) = 0$. Tập $P_c D(H) = \mathcal{H}_c \cap D(H)$ trù mật trong $\mathcal{H}_c$. Với $x \in \mathcal{H}_c$ và $x'$ trong tập đó với $\lVert x - x' \rVert \le \varepsilon$, $\lVert \chi_R e^{-itH} x \rVert^2 \le 2 \lVert \chi_R e^{-itH} x' \rVert^2 + 2\varepsilon^2$, nên giới hạn trên của trung bình không vượt quá $2\varepsilon^2$, và $M_R(x) = 0$. Với $x \in \mathcal{H}_{pp}$, @exr:ston-rage-pp cho $N_R(x) \to 0$; chứng minh của nó không dùng tính compact của $\chi_R (H + i)^{-1}$.

Bây giờ cho $x = x_{pp} + x_c$ với $M_R(x) = 0$ với mọi $R$. Khi đó $x_{pp} = x - x_c$ có các trung bình theo thời gian dần tới $0$, theo $\lVert a + b \rVert^2 \le 2 \lVert a \rVert^2 + 2 \lVert b \rVert^2$. Chọn $R$ với $N_R(x_{pp}) \le \frac12 \lVert x_{pp} \rVert$. Khi đó $\lVert \chi_R e^{-itH} x_{pp} \rVert \ge \lVert x_{pp} \rVert - \lVert (1 - \chi_R) e^{-itH} x_{pp} \rVert \ge \frac12 \lVert x_{pp} \rVert$ với mọi $t$, nên trung bình theo thời gian ít nhất là $\frac14 \lVert x_{pp} \rVert^2$. Do đó $x_{pp} = 0$ và $x \in \mathcal{H}_c$.

Cuối cùng cho $N_R(x) \to 0$. Vì $N_R(x_{pp}) \to 0$, ta cũng có $N_R(x_c) \le N_R(x) + N_R(x_{pp}) \to 0$. Chọn $R$ với $N_R(x_c) \le \frac12 \lVert x_c \rVert$. Như trên, $\lVert \chi_R e^{-itH} x_c \rVert \ge \frac12 \lVert x_c \rVert$ với mọi $t$, trong khi $M_R(x_c) = 0$. Vậy $x_c = P_c x = 0$ và $x \in \mathcal{H}_{pp}$.
:::

::: solution exr:ston-harmonic-split
Phép thử `TestHarmonic` trong `examples/N12/stone` thực hiện tính toán này. Tại $t = \frac14$ các sai số tương đối theo chuẩn rời rạc, với bước Lie và bước Strang, là

| $n$ | Lie | Strang |
|---|---|---|
| $50$ | $2.095 \cdot 10^{-3}$ | $2.093 \cdot 10^{-3}$ |
| $100$ | $5.234 \cdot 10^{-4}$ | $5.232 \cdot 10^{-4}$ |
| $200$ | $1.308 \cdot 10^{-4}$ | $1.308 \cdot 10^{-4}$ |
| $400$ | $3.270 \cdot 10^{-5}$ | $3.270 \cdot 10^{-5}$ |
| $800$ | $8.176 \cdot 10^{-6}$ | $8.176 \cdot 10^{-6}$ |

Cả hai sai số giảm theo hệ số $4.00$ mỗi lần tăng gấp đôi số bước, nên cả hai bước có bậc $2$. Tại $t = \frac18$, so với nghiệm tham chiếu, các sai số Lie là $5.798 \cdot 10^{-2}$, $2.893 \cdot 10^{-2}$, $1.445 \cdot 10^{-2}$, $7.221 \cdot 10^{-3}$ và các sai số Strang là $3.520 \cdot 10^{-4}$, $8.799 \cdot 10^{-5}$, $2.200 \cdot 10^{-5}$, $5.498 \cdot 10^{-6}$ với $n = 50, 100, 200, 400$: các tỉ số là $2.00$ và $4.00$, nên ở đó bước Lie có bậc $1$ và bước Strang có bậc $2$. Vì bước Strang có bậc $2$, nghiệm tham chiếu với $25600$ bước cách nghiệm đúng không quá khoảng $10^{-9}$.

Theo @eq:ston-lie-strang, tích Lie là $P^{-1} S^n P$ với $P = e^{-i\tau V/2}$, và sai số bậc $1$ của nó là $\frac{i\tau}{2} [V, e^{-itH}]$. Tại $t = \frac14$, $e^{-itH} = -i\Pi$ theo @exr:ston-oscillator-period, và $V = 4\pi^2 x^2$ chẵn, nên $V$ giao hoán với $\Pi$ và số hạng này triệt tiêu. Tại $t = \frac18$ các trị riêng cho $e^{-i\bar H/8} e_n = e^{-i\pi/4} (-i)^n e_n$, nên theo @prop:plch-hermite-transform $e^{-i\bar H/8} = e^{-i\pi/4} \mathcal{F}$, không giao hoán với $V$. Nghiệm đúng ở đó là $e^{-i\pi/4} e^{-\pi x^2 - 2\pi i x}$, biến đổi của $u(0)$, và số hạng hoán tử có độ lớn cỡ $\tau$.
:::

::: solution exr:ston-exp-unitary
`selfAdjoint.expUnitary` gửi một phần tử $a$ của phần tự liên hợp của một C*-đại số tới $\exp(i a)$, xem như một phần tử của nhóm unita, và `Commute.expUnitary_add` là luật $e^{i(a + b)} = e^{ia} e^{ib}$ với $a$ và $b$ giao hoán. Các toán tử bị chặn trên một không gian Hilbert lập thành một C*-đại số trong Mathlib. Với luật nhóm, $s a$ và $t a$ giao hoán vì cả hai là bội của $a$.

```lean
import Mathlib

open Complex NormedSpace

/-- For a bounded self-adjoint operator `a` on a complex Hilbert space, `exp (i a)` is unitary. -/
example {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a : H →L[ℂ] H) (ha : IsSelfAdjoint a) :
    exp (I • a) ∈ unitary (H →L[ℂ] H) :=
  (selfAdjoint.expUnitary ⟨a, ha⟩).prop

/-- The group law `U(s + t) = U(s) U(t)` for `U(t) = exp (i t a)`, with `t a` self-adjoint. -/
example {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (a : H →L[ℂ] H) (ha : IsSelfAdjoint a) (s t : ℝ) :
    selfAdjoint.expUnitary ((s + t) • (⟨a, ha⟩ : selfAdjoint (H →L[ℂ] H))) =
      selfAdjoint.expUnitary (s • (⟨a, ha⟩ : selfAdjoint (H →L[ℂ] H))) *
        selfAdjoint.expUnitary (t • (⟨a, ha⟩ : selfAdjoint (H →L[ℂ] H))) := by
  rw [add_smul]
  exact Commute.expUnitary_add (((Commute.refl a).smul_left s).smul_right t)
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
