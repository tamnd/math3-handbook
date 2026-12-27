---
title: Lời giải
source: content/P6-stochastic-calculus/07-girsanov/solutions.md
source_hash: "6fa1dfde"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:girs-opening
1. Đưa về bình phương đủ: $e^{\theta x - \theta^2 t/2} (2 \pi t)^{-1/2} e^{-x^2/(2t)} = (2 \pi t)^{-1/2} e^{-(x - \theta t)^2/(2t)}$, là mật độ của $N(\theta t, t)$, có tích phân bằng $1$.
2. Trọng số chỉ phụ thuộc vào quỹ đạo qua thời điểm chạm mức $T_1$ của $B$, mà phân phối của nó được biết chính xác: $T_1$ có phân phối của $1/Z^2$. Một biến chuẩn cho một lần rút mẫu. Ước lượng trực tiếp phải quyết định quỹ đạo có độ trôi có đạt tới $1$ hay không, và điều đó phụ thuộc vào toàn bộ quỹ đạo.
:::

::: answer chk:girs-density
1. Với $t < 1$, $Z_t = 2 \, \mathbb{P}(B_1 > 0 \mid \mathcal{F}_t) = 2 \Phi(B_t/\sqrt{1 - t})$, và $Z_1 = D$. Ở đây $\mathbb{Q} \ll \mathbb{P}$, nhưng $\mathbb{Q}(B_1 \le 0) = 0 < \frac12 = \mathbb{P}(B_1 \le 0)$, nên $\mathbb{P} \not\ll \mathbb{Q}$, và $Z$ đạt tới $0$ tại $t = 1$ trên một nửa số quỹ đạo.
2. Vì $\mathbb{Q} \sim \mathbb{P}$ nên $Z_t > 0$ hầu chắc chắn. Với $s \le t \le T$, công thức Bayes cho $\mathbb{E}_{\mathbb{Q}}[1/Z_t \mid \mathcal{F}_s] = \mathbb{E}[Z_t/Z_t \mid \mathcal{F}_s]/Z_s = 1/Z_s$. Với $A \in \mathcal{F}_t$, $\mathbb{E}_{\mathbb{Q}}[\mathbf{1}_A/Z_t] = \mathbb{E}[\mathbf{1}_A] = \mathbb{P}(A)$, nên $1/Z$ là quá trình mật độ của $\mathbb{P}$ đối với $\mathbb{Q}$.
:::

::: answer chk:girs-girsanov
1. Dưới $\mathbb{P}$, $B^2_t = 2 \int_0^t B \, dB + t$. Với $L = \theta B$, phần 2 của @thm:girs-girsanov làm cho $2 \int B \, dB - \langle 2 \int B \, dB, \theta B \rangle = 2 \int B \, dB - 2 \theta \int B \, ds$ là một $\mathbb{Q}$-martingale địa phương trên $[0, T]$. Nó bằng $2 \int B \, dW$ với $W_t = B_t - \theta t$, và $B^2_t = 2 \int_0^t B \, dW + 2 \theta \int_0^t B_s \, ds + t$.
2. Quá trình $\langle M, L \rangle^T = \int_0^{\cdot \wedge T} H_s \, d\langle B, L \rangle_s$, tức là $\int_0^{\cdot \wedge T} H_s \theta_s \, ds$ khi $L = \int \theta \, dB$.
:::

::: answer chk:girs-novikov
1. $\langle L \rangle_T = \int_0^T \cos^2(B_s) \, ds \le T$, nên $\mathbb{E} \exp(\frac12 \langle L \rangle_T) \le e^{T/2} < \infty$.
2. Nhỏ hơn: trung bình tại $t = 4$ là $2 \Phi(1/2) - 1 = 0.3829$, so với $0.6827$ tại $t = 1$. Một martingale địa phương dương là một martingale trên, nên trung bình của nó không thể tăng, và ở đây trung bình giảm vì martingale địa phương này là ngặt.
:::

::: answer chk:girs-cameron-martin
1. Với $h(t) = \sqrt t$, $h'(t)^2 = 1/(4t)$ không khả tích tại $0$, nên $h \notin H$. Với $h(t) = t^{3/4}$, $h'(t)^2 = \frac{9}{16} t^{-1/2}$ khả tích, nên $h \in H$ với $\lVert h \rVert_H^2 = \frac98$.
2. Tính trực tiếp, $x(1) = B_1 + 1 > 1$ khi và chỉ khi $B_1 > 0$, với xác suất $\frac12$. Theo @eq:girs-cameron-martin, $I_h(x) = x(1)$ và $\mathbb{W}_h(x(1) > 1) = \int_1^\infty \varphi(y) e^{y - 1/2} \, dy = \int_1^\infty \varphi(y - 1) \, dy = \frac12$, trong đó $\varphi$ là mật độ chuẩn tắc.
:::

::: answer chk:girs-weak-solutions
1. Cận $\lvert b \rvert \le K$ cho $\langle L \rangle_n \le K^2 n$, nên điều kiện Novikov đúng và mỗi $\mathbb{Q}_n$ là một xác suất. Chỉ biết tích phân của $\lvert b(X) \rvert^2$ hữu hạn thì không đủ để có $\mathbb{E} \, \mathcal{E}(L)_n = 1$; @ex:girs-strict cho thấy trung bình có thể giảm. Cận này được dùng một lần nữa cho $N$ trong chứng minh tính duy nhất.
2. Với $b = \mu$, công thức nói rằng $\mathbb{P}(X_1 \le c) = \mathbb{E}[\mathbf{1}\{W_1 \le c\} e^{\mu W_1 - \mu^2/2}] = \Phi(c - \mu)$, tức phân phối $N(\mu, 1)$ của $\mu + W_1$: đây là định lý của Cameron và Martin với $h(t) = \mu t$.
:::

::: answer chk:girs-first-passage
1. Theo @prop:girs-negative-drift, giá trị đó là $e^{-2 \cdot \frac12 \cdot 1} = e^{-1} = 0.3679$, chính là xác suất của @eq:girs-opening.
2. Các giá trị được chấp nhận có mật độ tỉ lệ với $e^{\mu a - \mu^2 t/2}$ nhân với mật độ của $S_a$, tức là hàm dưới dấu tích phân của @eq:girs-inverse-gaussian. Với $\mu < 0$ ta có $(a - \mu t)^2 = (a - \lvert \mu \rvert t)^2 + 4 \lvert \mu \rvert a t$, nên hàm này bằng $e^{-2 \lvert \mu \rvert a}$ nhân với hàm dưới dấu tích phân ứng với độ trôi $\lvert \mu \rvert$. Sau khi chuẩn hóa, các giá trị có phân phối Gauss nghịch đảo với độ trôi $\lvert \mu \rvert$, và đó là phân phối của $T_a$ khi biết $T_a < \infty$.
:::

## Bài tập

::: solution exr:girs-drift-density
Đặt $t_0 = 0$, $x_0 = 0$, $\Delta_k = t_k - t_{k-1}$ và $y_k = x_k - x_{k-1}$. Các số gia độc lập, nên hai mật độ đồng thời là $\prod_k (2 \pi \Delta_k)^{-1/2} e^{-(y_k - \theta \Delta_k)^2/(2 \Delta_k)}$ và $\prod_k (2 \pi \Delta_k)^{-1/2} e^{-y_k^2/(2 \Delta_k)}$. Mỗi thừa số của tỉ số là $e^{\theta y_k - \theta^2 \Delta_k/2}$, và tích của chúng là $e^{\theta x_n - \theta^2 t/2}$. Vậy với mọi tập $A = \{x : (x(t_1), \ldots, x(t_n)) \in E\}$ có $t_n = t$,
$$ \mathbb{P}\big( (B_s + \theta s)_{s \le t} \in A \big) = \mathbb{E}\big[ \mathbf{1}_A(B) \, e^{\theta B_t - \theta^2 t/2} \big] . $$
Một tập chỉ liên quan đến các thời điểm không vượt quá một $t_n < t$ cũng có dạng này, khi thêm $t$ và mở rộng $E$. Hai vế đều là xác suất theo $A$, vế phải là xác suất vì trọng số có trung bình $1$. Chúng bằng nhau trên các tập này, một π-hệ sinh ra σ-đại số của $C[0, t]$, nên theo @thm:salg-pi-lambda chúng bằng nhau trên mọi tập Borel.
:::

::: solution exr:girs-drift-two
Ở đây $\mu = -1$ và $a = 2$, nên @prop:girs-negative-drift cho $e^{-2 \cdot 1 \cdot 2} = e^{-4} = 0.0183$. Mức $a$ được đạt tới với xác suất $e^{-2a} \ge \frac12$ khi và chỉ khi $a \le \frac12 \log 2 = 0.3466$.
:::

::: solution exr:girs-bayes-check
Theo @ex:girs-density-drift, $Z_t = e^{\theta B_t - \theta^2 t/2}$. Viết $B_t = B_s + Y$ với $Y = B_t - B_s$, độc lập với $\mathcal{F}_s$ và có phân phối chuẩn với trung bình $0$ và phương sai $t - s$. Khi đó $Z_t/Z_s = e^{\theta Y - \theta^2 (t - s)/2}$, và @eq:girs-bayes cho
$$ \mathbb{E}_{\mathbb{Q}}[B_t \mid \mathcal{F}_s] = B_s \, \mathbb{E}\big[ e^{\theta Y - \theta^2 (t - s)/2} \big] + \mathbb{E}\big[ Y e^{\theta Y - \theta^2 (t - s)/2} \big] = B_s + \theta (t - s) , $$
vì $\mathbb{E}[Y e^{\theta Y}] = \frac{d}{d\theta} e^{\theta^2 (t - s)/2} = \theta (t - s) e^{\theta^2 (t - s)/2}$. Theo @cor:girs-brownian, $B_t = W_t + \theta t$ với $W$ là một chuyển động Brown dưới $\mathbb{Q}$, và $\mathbb{E}_{\mathbb{Q}}[W_t + \theta t \mid \mathcal{F}_s] = W_s + \theta t = B_s + \theta (t - s)$.
:::

::: solution exr:girs-novikov-bounded
$\langle L \rangle_T = \int_0^T \theta_s^2 \, ds \le K^2 T$, nên $\mathbb{E} \exp(\frac12 \langle L \rangle_T) \le e^{K^2 T/2} < \infty$. Theo @thm:girs-novikov, $\mathcal{E}(L)^T$ là một martingale với mỗi $T$, do đó $\mathcal{E}(L)$ là một martingale.
:::

::: solution exr:girs-singular
Trên $\mathcal{C}_t$, mật độ của $\mathbb{P}_\mu$ đối với $\mathbb{P}_0$ là $e^{\mu X_t - \mu^2 t/2}$ theo @exr:girs-drift-density. Mật độ này dương, nên hai phân phối tương đương trên $\mathcal{C}_t$. Đặt $A = \{x : x(t)/t \to \mu\}$, một tập thuộc $\mathcal{C}$. Vì $B_t/t \to 0$ hầu chắc chắn, $\mathbb{P}_\mu(A) = \mathbb{P}(B_t/t + \mu \to \mu) = 1$, trong khi $\mathbb{P}_0(A) = \mathbb{P}(B_t/t \to \mu) = 0$. Vậy hai phân phối kỳ dị lẫn nhau trên $\mathcal{C}$. Dưới $\mathbb{P}_0$, $\mu X_t - \mu^2 t/2 = t (\mu X_t/t - \mu^2/2) \to -\infty$, nên các mật độ dần tới $0$ hầu chắc chắn. Chúng có trung bình $1$, nên không hội tụ trong $L^1$, trong khi một martingale khả tích đều thì hội tụ (@thm:mct-vitali).
:::

::: solution exr:girs-ito-proof
Theo @thm:itof-exponential, $Z = 1 + \int Z \theta \, dB$, nên $\langle W, Z \rangle = \langle B, Z \rangle = \int Z \theta \, ds$ trên $[0, T]$. Quy tắc tích (@thm:itof-product) cho
$$ W_t Z_t = \int_0^t W \, dZ + \int_0^t Z \, dB - \int_0^t Z \theta \, ds + \int_0^t Z \theta \, ds = \int_0^t W \, dZ + \int_0^t Z \, dB , $$
là một $\mathbb{P}$-martingale địa phương. Dưới $\mathbb{P}$, $\langle W \rangle_t = t$, nên công thức Itô cho $W_t^2 - t = 2 \int_0^t W \, dW$, và tương tự
$$ (W_t^2 - t) Z_t = \int_0^t (W^2 - s) \, dZ + 2 \int_0^t Z W \, dB - 2 \int_0^t Z W \theta \, ds + 2 \int_0^t W Z \theta \, ds , $$
cũng là một $\mathbb{P}$-martingale địa phương. Cả $W$ và $W^2 - t$ đều bằng không tại $0$, nên theo bổ đề trong chứng minh của @thm:girs-girsanov, chúng là các $\mathbb{Q}$-martingale địa phương. Do đó $\langle W \rangle_t = t$ dưới $\mathbb{Q}$ theo @thm:qvs-bracket, và $W$ là một chuyển động Brown trên $[0, T]$ dưới $\mathbb{Q}$ theo @thm:bdg-levy.
:::

::: solution exr:girs-ig-moments
Dạng thứ nhất của @eq:girs-inverse-gaussian nói rằng $\mathbb{E} \, g(T_a) = \mathbb{E}[g(S_a) e^{\mu a - \mu^2 S_a/2}]$ với $g = \mathbf{1}_{[0, s]}$, và do đó với mọi hàm Borel $g \ge 0$ trên $[0, \infty)$, theo @thm:salg-pi-lambda và định lý hội tụ đơn điệu. Với $g(t) = e^{-\lambda t}$ và @prop:ctm-first-passage,
$$ \mathbb{E} \, e^{-\lambda T_a} = e^{\mu a} \, \mathbb{E} \, e^{-(\lambda + \mu^2/2) S_a} = e^{\mu a - a \sqrt{2 \lambda + \mu^2}} . $$
Vế phải hữu hạn với $\lambda > -\mu^2/2$, nên $T_a$ có mọi mômen, và các cumulant của nó là các đạo hàm tại $0$ của $\psi(\lambda) = a (\mu - \sqrt{\mu^2 + 2 \lambda})$ với dấu luân phiên. Ở đây $\psi'(\lambda) = -a (\mu^2 + 2 \lambda)^{-1/2}$ và $\psi''(\lambda) = a (\mu^2 + 2 \lambda)^{-3/2}$, nên $\mathbb{E} \, T_a = -\psi'(0) = a/\mu$ và $\operatorname{Var} T_a = \psi''(0) = a/\mu^3$.
:::

::: solution exr:girs-quadratic-lambda
Đặt $c = \sqrt{2 \lambda}$ và $L = -c \int B \, dB$ trên $[0, 1]$, với $\langle L \rangle_1 = c^2 \int_0^1 B_s^2 \, ds = 2 \lambda \int_0^1 B_s^2 \, ds$. Với $c \le 1$, tức là $\lambda \le \frac12$, điều kiện Novikov đúng theo ước lượng trong chứng minh của @prop:girs-quadratic-functional: $\mathbb{E} \exp(\frac{c^2}{2} \int_0^1 B_s^2 \, ds) \le \int_0^1 (1 - c^2 s)^{-1/2} \, ds < \infty$. Với $c > 1$, tức là $\lambda > \frac12$, $\mathcal{E}(L)$ là một martingale trên $[0, 1]$ theo tiêu chuẩn Beneš (@exr:girs-benes) với $b(t, x) = -cx$. Dưới $\mathbb{Q} = \mathcal{E}(L)_1 \cdot \mathbb{P}$, theo @cor:girs-brownian, $B$ là một nghiệm của $dB_t = -c B_t \, dt + dW_t$ xuất phát từ $0$, nên theo @prop:ssde-ou biến $B_1$ có phân phối chuẩn với trung bình $0$ và phương sai $v = (1 - e^{-2c})/(2c)$. Vì $\int_0^1 B \, dB = (B_1^2 - 1)/2$,
$$ \exp\Big( -\lambda \int_0^1 B_s^2 \, ds \Big) = \mathcal{E}(L)_1 \, e^{c (B_1^2 - 1)/2} . $$
Ở đây $c v = (1 - e^{-2c})/2 < \frac12$, nên
$$ \mathbb{E} \exp\Big( -\lambda \int_0^1 B_s^2 \, ds \Big) = e^{-c/2} (1 - c v)^{-1/2} = e^{-c/2} \Big( \frac{1 + e^{-2c}}{2} \Big)^{-1/2} = (\cosh c)^{-1/2} . $$
Với $\lambda = 1$, $c = \sqrt 2$ và giá trị là $(\cosh \sqrt 2)^{-1/2} = 0.6776$.
:::

::: solution exr:girs-kazamaki
Vì $x \le 2 e^{x/2}$, điều kiện Novikov cho $\mathbb{E} \langle L \rangle_T < \infty$, nên $L^T$ là một martingale bị chặn trong $L^2$ theo @prop:qvs-h2-bracket. Theo Bước 1 trong chứng minh của @thm:girs-novikov, $\mathbb{E} \, e^{L_t/2} < \infty$ với $t \le T$, và dạng có điều kiện của bất đẳng thức Jensen cho hàm lồi $e^{x/2}$ làm cho $e^{L/2}$ là một martingale dưới trên $[0, T]$. Với $t \le T$ và một biến cố $A$, bất đẳng thức Cauchy-Schwarz như trong Bước 1 cho
$$ \mathbb{E}\big[ e^{L_t/2} \mathbf{1}_A \big] \le \big( \mathbb{E} \, \mathcal{E}(L)_t \big)^{1/2} \big( \mathbb{E}\big[ e^{\langle L \rangle_T/2} \mathbf{1}_A \big] \big)^{1/2} \le \big( \mathbb{E}\big[ e^{\langle L \rangle_T/2} \mathbf{1}_A \big] \big)^{1/2} . $$
Vế phải không phụ thuộc vào $t$, và nó nhỏ khi $\mathbb{P}(A)$ nhỏ, vì $e^{\langle L \rangle_T/2}$ khả tích. Vậy họ $\{e^{L_t/2} : t \le T\}$ khả tích đều, và đó là điều kiện Kazamaki.
:::

::: solution exr:girs-max-drift
Đặt $M_t = \max_{s \le t} B_s$ và gọi $\varphi_t$ là mật độ của $N(0, t)$. Theo @ex:girs-constant-drift với $\theta = \mu$ và $A = \{x : \max_{s \le t} x(s) \ge a\}$, xác suất cần tìm là $\mathbb{E}[\mathbf{1}\{M_t \ge a\} \, e^{\mu B_t - \mu^2 t/2}]$. Với $x > a$, biến cố $M_t \ge a$ xảy ra khi $B_t = x$, còn với $x \le a$, @eq:ctm-bridge cho $\mathbb{P}(M_t \ge a \mid B_t = x) \, \varphi_t(x) = e^{-2a(a - x)/t} \varphi_t(x) = \varphi_t(2a - x)$. Vậy xác suất đó là
$$ \int_a^\infty \varphi_t(x) \, e^{\mu x - \mu^2 t/2} \, dx + \int_{-\infty}^a \varphi_t(2a - x) \, e^{\mu x - \mu^2 t/2} \, dx . $$
Trong tích phân thứ nhất, $\varphi_t(x) e^{\mu x - \mu^2 t/2} = \varphi_t(x - \mu t)$, cho $\bar\Phi((a - \mu t)/\sqrt t)$. Trong tích phân thứ hai, đặt $y = 2a - x \ge a$: hàm dưới dấu tích phân trở thành $e^{2 \mu a} \varphi_t(y) e^{-\mu y - \mu^2 t/2} = e^{2 \mu a} \varphi_t(y + \mu t)$, cho $e^{2 \mu a} \bar\Phi((a + \mu t)/\sqrt t)$. Với $a = 1$, $\mu = -\frac12$ và $t = 1$, giá trị là $\bar\Phi(1.5) + e^{-1} \bar\Phi(0.5) = 0.0668 + 0.3679 \cdot 0.3085 = 0.1803$.
:::

::: solution exr:girs-mle
Dưới $\mathbb{P}_\theta$, $\hat\theta = \theta + B_T/T$, có trung bình $\theta$ và phương sai $T/T^2 = 1/T$. Vì $B_T/T \to 0$ hầu chắc chắn, $\hat\theta \to \theta$ hầu chắc chắn. Các số gia trên lưới $\Delta_k = X_{kT/n} - X_{(k-1)T/n}$ độc lập và có phân phối chuẩn với trung bình $\theta T/n$ và phương sai $T/n$, nên hàm log hợp lý của các giá trị trên lưới, sai khác một số hạng không chứa $\theta$, là
$$ \sum_{k=1}^n \Big( \theta \Delta_k - \frac{\theta^2 T}{2n} \Big) = \theta X_T - \frac{\theta^2 T}{2} , $$
tức log của @eq:girs-likelihood. Nó đạt giá trị lớn nhất tại $X_T/T$ với mọi $n$.
:::

::: solution exr:girs-sgn-stationary
$\int p = 2 \int_0^\infty e^{-2y} \, dy = 1$. Trên $(0, \infty)$, $p' = -2p$ và $-\operatorname{sgn} = -1$, và tích phân từng phần cho
$$ \int_0^\infty \Big( -f' + \frac12 f'' \Big) p \, dy = -\int_0^\infty f' p \, dy - \frac12 f'(0) - \frac12 \int_0^\infty f' p' \, dy = -\frac12 f'(0) . $$
Trên $(-\infty, 0)$, $p' = 2p$ và $-\operatorname{sgn} = 1$, và cùng phép tính đó cho $+\frac12 f'(0)$. Tổng bằng $0$. Với độ trôi $-c \operatorname{sgn}$, cùng phép tính đó áp dụng được cho $p(y) = c \, e^{-2c \lvert y \rvert}$, có phương sai $2c \int_0^\infty y^2 e^{-2cy} \, dy = 2c \cdot 2/(2c)^3 = 1/(2c^2)$.
:::

::: solution exr:girs-bridge
Cho $0 < t_1 < \cdots < t_n = t$, $Y = (B_{t_1}, \ldots, B_{t_n})$, và gọi $p_s(x, y)$ là mật độ của $N(x, s)$ tại $y$. Cặp $(Y, B_1)$ là một vectơ Gauss, và vectơ Gauss với mật độ $g(x) = p_{t_1}(0, x_1) \cdots p_{t_n - t_{n-1}}(x_{n-1}, x_n) \, p_{1 - t}(x_n, 0)/p_1(0, 0)$ có phân phối là phân phối có điều kiện của $Y$ khi biết $B_1 = 0$, với trung bình $0$ và hiệp phương sai $\min(t_i, t_j) - t_i t_j$. Đây là hiệp phương sai của cầu Brown, nên $g$ là mật độ của $(X_{t_1}, \ldots, X_{t_n})$. Chia cho mật độ của $Y$, ta được
$$ \frac{p_{1 - t}(x_n, 0)}{p_1(0, 0)} = (1 - t)^{-1/2} \exp\Big( -\frac{x_n^2}{2 (1 - t)} \Big) , $$
và @thm:salg-pi-lambda cho mật độ trên $\mathcal{F}_t$ như trong @exr:girs-drift-density. Các mật độ $D_t$ này lập thành quá trình mật độ trên $[0, t_0]$ với mỗi $t_0 < 1$. Áp dụng công thức Itô cho $\log D_t = -\frac12 \log(1 - t) - B_t^2/(2(1 - t))$, ta được
$$ d \log D_t = -\frac{B_t}{1 - t} \, dB_t - \frac12 \frac{B_t^2}{(1 - t)^2} \, dt , $$
nên $D = \mathcal{E}(L)$ với $L = -\int B_s/(1 - s) \, dB_s$. Theo @cor:girs-brownian, $W_t = B_t + \int_0^t B_s/(1 - s) \, ds$ là một chuyển động Brown dưới độ đo mới, và đó là phương trình đã nêu. Khi $t \to 1$, $D_t \to 0$ hầu chắc chắn dưới $\mathbb{P}$, vì $B_1 \ne 0$ hầu chắc chắn. Vì trung bình bằng $1$, điều này loại trừ sự hội tụ trong $L^1$. Phân phối của cầu Brown trên $[0, 1]$ kỳ dị đối với phân phối của $B$: nó đặt khối lượng $1$ lên $\{x(1) = 0\}$.
:::

::: solution exr:girs-uniqueness-time
Đặt $L = \int b(s, X_s) \cdot dX_s$, ta có $\langle L \rangle_n \le K^2 n$, và định nghĩa $\mathbb{Q}_n$, $\mathbb{Q}$ và $W_t = X_t - x - \int_0^t b(s, X_s) \, ds$ như trong chứng minh; bước dán lại không thay đổi. Theo @cor:girs-brownian, $W$ là một chuyển động Brown trên $[0, n]$ dưới $\mathbb{Q}_n$. Với $s \le t \le n$, $A \in \mathcal{C}_s$ và một tập Borel $E$, biến cố $A \cap \{W_t - W_s \in E\}$ thuộc $\mathcal{C}_n$, nên $\mathbb{Q}(A \cap \{W_t - W_s \in E\}) = \mathbb{Q}_n(A \cap \{W_t - W_s \in E\}) = \mathbb{Q}_n(A) \, \mathbb{P}(N \in E) = \mathbb{Q}(A) \, \mathbb{P}(N \in E)$ với $N \sim N(0, (t - s) I)$. Vậy $W$ là một chuyển động Brown đối với $(\mathcal{C}_t)$ dưới $\mathbb{Q}$, và cũng là chuyển động Brown đối với bộ lọc được đầy đủ hóa và làm cho liên tục phải, và $(X, W)$ là một nghiệm yếu. Điều này thay cho bước đi qua @thm:wsol-equivalence, vốn được phát biểu cho các hệ số không phụ thuộc vào thời gian. Trong chứng minh tính duy nhất, hàm dưới dấu tích phân là $b(s, X'_s) = \bar b(\bar X_s)$ với quá trình thích nghi liên tục $\bar X_s = (s, X'_s)$ trong $\mathbb{R}^{1 + d}$ và ánh xạ Borel $\bar b(u, y) = b(u, y)$. Phân phối dưới $\mathbb{R}$ của cặp $(\bar X, W)$ một lần nữa đã được xác định, nên áp dụng phần 1 của @lem:wsol-law cho cặp này, ta được phần còn lại.
:::

::: solution exr:girs-entropy
Dưới $\mathbb{W}_h$, quỹ đạo là $B + h$. Dọc theo các hàm bậc thang $g_k$ dùng để định nghĩa $I_h$, ta có $\int g_k \, d(B + h) = \int g_k \, dB + \int_0^1 g_k h' \, ds$. Số hạng thứ nhất hội tụ hầu chắc chắn dọc theo dãy con, và số hạng thứ hai dần tới $\lVert h \rVert_H^2$. Vậy $I_h(B + h) = I_h(B) + \lVert h \rVert_H^2$ hầu chắc chắn, và $I_h$ có phân phối $N(\lVert h \rVert_H^2, \lVert h \rVert_H^2)$ dưới $\mathbb{W}_h$. Theo @eq:girs-cameron-martin,
$$ \int \log \frac{d\mathbb{W}_h}{d\mathbb{W}} \, d\mathbb{W}_h = \int \Big( I_h - \frac12 \lVert h \rVert_H^2 \Big) \, d\mathbb{W}_h = \lVert h \rVert_H^2 - \frac12 \lVert h \rVert_H^2 = \frac12 \int_0^1 h'(s)^2 \, ds . $$
Với $h(t) = (\theta - \theta') t$ trên $[0, 1]$, giá trị này là $(\theta - \theta')^2/2$. Một phép tịnh tiến chung theo $\theta' t$ không làm thay đổi độ phân kỳ, nên điều này phù hợp với độ phân kỳ $(\theta - \theta')^2 T/2$ giữa các phân phối của $\theta t + B$ và $\theta' t + B$ trên $[0, T]$ khi $T = 1$.
:::

::: solution exr:girs-benes
Đặt $L = \int b(s, B_s) \, dB_s$, $Z = \mathcal{E}(L)$ và $B^*_T = \sup_{s \le T} \lvert B_s \rvert$. Áp dụng @cor:ctm-maximum cho $B$ và $-B$, ta có $\mathbb{P}(B^*_T > r) \le 4 \, \mathbb{P}(B_T > r) \le 4 e^{-r^2/(2T)}$, nên $\mathbb{E} \, e^{c (B^*_T)^2} < \infty$ với $c < 1/(2T)$. Chọn $\delta$ sao cho $K^2 \delta < 1/(2T)$ và $T/\delta$ là số nguyên, rồi cắt $[0, T]$ tại $t_k = k \delta$. Với một khoảng $[u, v]$ của phép cắt, quá trình $L^{(u)}_t = L_{t \wedge v} - L_{t \wedge u}$ là một martingale địa phương liên tục với
$$ \frac12 \langle L^{(u)} \rangle_T = \frac12 \int_u^v b(s, B_s)^2 \, ds \le K^2 \delta \big( 1 + (B^*_T)^2 \big) , $$
nên điều kiện Novikov đúng, và $\mathcal{E}(L^{(u)})$ là một martingale. Vì $\mathcal{E}(L^{(u)})_T = Z_v/Z_u$, ta được $\mathbb{E}[Z_v/Z_u \mid \mathcal{F}_u] = 1$. Theo quy tắc tháp, $\mathbb{E} \, Z_{t_k} = \mathbb{E}[Z_{t_{k-1}} \, \mathbb{E}[Z_{t_k}/Z_{t_{k-1}} \mid \mathcal{F}_{t_{k-1}}]] = \mathbb{E} \, Z_{t_{k-1}}$, nên $\mathbb{E} \, Z_T = 1$ bằng quy nạp. Một martingale trên có trung bình không đổi là một martingale, như ở đầu @sec:girs-girsanov.
:::

::: solution exr:girs-compute
`PlainSample` với hạt giống $71$ rút $10000$ quỹ đạo của $B_t - t/2$ trên $2000$ bước của $[0, 20]$ với phép thử cầu Brown, và `WeightSample` với hạt giống $72$ rút $10000$ thời điểm chạm mức. `MeanSE` cho $0.3692$ với sai số chuẩn $0.0048$ đối với phương pháp trực tiếp, và $0.3674$ với sai số chuẩn $0.0022$ đối với phương pháp trọng số. @exr:girs-max-drift với $a = 1$, $\mu = -\frac12$ và $t = 20$ cho $\bar\Phi(2.4597) + e^{-1} \bar\Phi(-2.0125) = 0.0070 + 0.3598 = 0.3667$, và cả hai ước lượng đều cách giá trị này không quá một sai số chuẩn. Sai số chuẩn giảm như $n^{-1/2}$, nên phương pháp trực tiếp cần khoảng $10000 \cdot (0.0048/0.0022)^2 \approx 48000$ quỹ đạo, mỗi quỹ đạo $2000$ bước, để ngang với $10000$ lần rút một biến chuẩn duy nhất.
:::

::: solution exr:girs-lean
Đưa về bình phương đủ để hàm dưới dấu tích phân là $(2 \pi)^{-1/2} e^{-(x - \theta)^2/2}$, tịnh tiến biến, và dùng `integral_gaussian` với $b = \frac12$.

```lean
import Mathlib

open Real MeasureTheory

example (θ : ℝ) :
    ∫ x : ℝ, Real.exp (θ * x - θ ^ 2 / 2) * ((Real.sqrt (2 * π))⁻¹ * Real.exp (-x ^ 2 / 2)) = 1 := by
  have h : ∀ x : ℝ, Real.exp (θ * x - θ ^ 2 / 2) * ((Real.sqrt (2 * π))⁻¹ * Real.exp (-x ^ 2 / 2))
      = (Real.sqrt (2 * π))⁻¹ * Real.exp (-(1 / 2) * (x - θ) ^ 2) := by
    intro x
    rw [mul_left_comm, ← Real.exp_add]
    congr 2
    ring
  simp_rw [h]
  rw [integral_const_mul, integral_sub_right_eq_self (fun x => Real.exp (-(1 / 2) * x ^ 2)) θ,
    integral_gaussian]
  have h2 : π / (1 / 2 : ℝ) = 2 * π := by ring
  rw [h2]
  have hpos : 0 < Real.sqrt (2 * π) := Real.sqrt_pos.mpr (by positivity)
  field_simp
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
