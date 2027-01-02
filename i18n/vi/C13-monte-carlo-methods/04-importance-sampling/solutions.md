---
title: "Lời giải"
source: content/C13-monte-carlo-methods/04-importance-sampling/solutions.md
source_hash: "821117e1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:imps-opening

1. Phương sai tương đối của một số hạng là $5.6773$, nên sai số chuẩn tương đối là $\sqrt{5.6773/n}$. Nó bằng $0.01$ khi $n = 56\,773$.
2. $w(x) > 1$ khi $-5x + 12.5 > 0$, tức là $x < 2.5$. Những điểm như vậy nằm dưới 5, nên hàm chỉ thị bằng 0 và chúng không đóng góp gì.
3. Dưới $\mathcal{N}(10, 1)$, phần lớn các lần rút rơi gần 10, nơi trọng số $e^{-10x + 50}$ rất nhỏ. Phần lớn của $p$ đến từ các điểm cao hơn 5 một chút, những điểm mà phân phối đề xuất này hiếm khi đến, và ở đó trọng số gần $w(5) = 1$, lớn hơn $p$ rất nhiều. Theo @exr:imps-shift-variance, phương sai tương đối là $e^{100}\bar{\Phi}(15)/p^2 - 1 = 1.2 \cdot 10^6$, so với $5.68$ cho phép dịch 5.
:::

::: answer chk:imps-estimator

1. $q > 0$ trên $(0, 1]$, nên @prop:imps-unbiased áp dụng được cho mọi $f \in L^1(\pi)$. Với $f = 1$, $\mathbb{E}_q w^2 = \int_0^1 (2x)^{-2} \, 2x \, dx = \int_0^1 \frac{dx}{2x} = \infty$, nên $\sigma_q^2 = \infty$.
2. $q^*(x) = \lvert x \rvert \varphi(x)/\mathbb{E}\lvert Z \rvert$. Vì $f$ đổi dấu, phương sai là $\pi(\lvert f \rvert)^2 - \pi(f)^2 = (\mathbb{E} \lvert Z \rvert)^2 = 0.6366$, chứ không phải 0.
3. Mọi lần rút của phân phối đề xuất mũ đều rơi vào $(5, \infty)$, nơi hàm dưới dấu tích phân khác 0, và hình dạng của nó bám sát đuôi $\varphi$. Phân phối đề xuất chuẩn đặt một nửa số lần rút của nó dưới 5, nơi chúng đóng góp 0.
:::

::: answer chk:imps-self-normalized

1. Với $f = c_0$, $\tilde{\theta}_n = c_0 \sum_i w_u(X_i)/\sum_i w_u(X_i) = c_0 = \pi(f)$.
2. Khi đó $w = 1$, $c = 1$, và $\tau^2 = \mathbb{E}_\pi (f - \theta)^2 = \operatorname{Var}_\pi f$, phương sai của Monte Carlo thô.
3. $w_u(t)^2 (1 + t^2) = 1/(1 + t^2) \le 1$, nên $\mathbb{E}_q[w_u^2(1 + f^2)] \le 1$, và $w = w_u/c$.
:::

::: answer chk:imps-sample-size

1. $L = \lvert a \rvert^2/2 = 5$, nên cần khoảng $e^5 = 148$ mẫu.
2. Theo bất đẳng thức Cauchy-Schwarz, $\mathbb{E}\lvert Y \rvert \le (\mathbb{E} Y^2)^{1/2}$ với $Y = I_n(h) - \pi(h)$, và $\mathbb{E} Y = 0$, nên $\mathbb{E} Y^2$ là phương sai.
3. Theo bất đẳng thức Jensen cho hàm lồi $-\log$, $-L = \mathbb{E} \log(1/w(Y)) \le \log \mathbb{E}[1/w(Y)] = \log \int_{\{\pi > 0\}} q \, d\lambda \le 0$. Dấu bằng trong bất đẳng thức Jensen cần $1/w(Y)$ là hằng số hầu chắc chắn, và hằng số đó bằng 1, nên $\pi = q$ hầu khắp nơi.
:::

::: answer chk:imps-ess

1. $16/4 = 4$, và $9/9 = 1$.
2. Một vài trọng số chiếm gần hết tổng, nên lần chạy chỉ có giá trị bằng khoảng 12 lần rút độc lập từ $\pi$. Phân phối đề xuất khớp với $\pi$ rất kém, hoặc đuôi của nó quá nhẹ.
3. Giới hạn $1.5 \cdot 10^{-43}$ chỉ đạt được khi các lần rút lấp đầy mốt bên trái, và điều đó cần cỡ $e^{50}$ lần rút. Trong mọi lần chạy mà ta có thể chi trả, tỉ số gần bằng 1.
:::

::: answer chk:imps-tilting

1. Không. $\mathbb{E} R_n^2 = p_n$, nên tỉ số là $\log p_n/(2 \log p_n) = \frac{1}{2}$.
2. $\Lambda(\theta) = \theta^2/2$ và $\Lambda'(\lambda) = \lambda = a$. Phân phối nghiêng là $\mathcal{N}(a, 1)$, một phép dịch.
3. $4.5930 \cdot 10^{34}/1.7923 \cdot 10^{9} = 2.56 \cdot 10^{25}$, và $e^{300 I(0.8)} = e^{57.82} = 1.28 \cdot 10^{25}$. Thừa số 2 còn lại là $\sqrt{400/100}$, đến từ thừa số đa thức trong $p_n$.
:::

::: answer chk:imps-siegmund

1. $\frac{1}{3}e^{\gamma} + \frac{2}{3}e^{-\gamma} = 1$ cho $e^{\gamma} = 2$, nên $\gamma = \log 2$. Bước ngẫu nhiên chỉ vượt qua $u$ bằng bước đi tới $u + 1$, nên $S_\tau = u + 1$, và $R = 2^{-(u + 1)}$ là hằng số. Vậy $\psi(u) = 2^{-(u + 1)}$, và ước lượng có phương sai 0.
2. Dưới phân phối nghiêng, $\tau < \infty$ hầu chắc chắn, nên vòng lặp kết thúc. Dưới phân phối ban đầu, với xác suất $1 - \psi(u) > 0$ bước ngẫu nhiên không bao giờ vượt qua $u$, nên một lần chạy thô phải bị cắt.
3. $e^{2\gamma b} - 1$ vào khoảng $2\gamma b$, nên phương sai nhỏ: phần vượt quá không quá $b$, và $R$ gần như là hằng số.
:::

::: answer chk:imps-mixtures

1. Việc rút từ $q_a$ cần các lần rút từ $\pi$, và trọng số $\pi/q_a$ cần $\pi$ đã chuẩn hóa. Với $\pi = \pi_u/c$ và $c$ chưa biết, ta không tính được giá trị của $q_a$.
2. Giả sử tại mỗi điểm mà $f\pi \ne 0$, có một $q_l$ dương. Tại một điểm như vậy, $\sum_j \beta_j = \sum_j n_j q_j/\sum_l n_l q_l = 1$. Ở những nơi $q_j = 0$, ta có $\beta_j = 0$; ở những nơi mọi $q_l = 0$, đặt mọi $\beta_j = 0$.
3. Các điều kiện buộc $\beta_1 = 1$ ở mọi nơi mà $f\pi \ne 0$, nên ước lượng là $\hat{\theta}_n$ thông thường của @def:imps-estimator. Số hạng thêm vào là $1/n - 1/n = 0$, nên định lý không nói gì mới.
:::

## Bài tập

::: solution exr:imps-shift-variance
$w(x) = \varphi(x)/\varphi(x - \mu) = e^{(-x^2 + (x - \mu)^2)/2} = e^{-\mu x + \mu^2/2}$. Khi đó

$$ \mathbb{E}_q[w^2 \mathbf{1}\{X > a\}] = \int_a^\infty w \varphi \, dx = e^{\mu^2/2} \int_a^\infty \varphi(x) e^{-\mu x} \, dx = e^{\mu^2} \int_a^\infty \varphi(x + \mu) \, dx = e^{\mu^2} \bar{\Phi}(a + \mu) , $$

vì $\varphi(x) e^{-\mu x} = \varphi(x + \mu) e^{\mu^2/2}$. Với $a = \mu = 5$, giá trị này là $e^{25}\bar{\Phi}(10) = 5.486667 \cdot 10^{-13}$, và $5.486667 \cdot 10^{-13}/p^2 - 1 = 5.6773$ với $p = 2.86651572 \cdot 10^{-7}$.
:::

::: solution exr:imps-optimal-indicator
$q^* = \lvert f \rvert \pi/\pi(\lvert f \rvert) = \mathbf{1}_A \pi/\pi(A)$, mật độ của $\pi$ với điều kiện $A$. Trên $A$, trọng số là $\pi/q^* = \pi(A)$, nên mọi số hạng $w f$ đều bằng $\pi(A)$, và giá trị ước lượng là chính xác. Nhưng trọng số cần $\pi(A)$, chính là số mà ta muốn tìm, và nói chung việc dựng một bộ lấy mẫu của $\pi$ với điều kiện $A$ cũng khó như việc tìm đáp số.
:::

::: solution exr:imps-normal-weights
$q(x) = \varphi(x/s)/s$, nên $w(x) = s e^{-x^2(1 - 1/s^2)/2}$. Khi đó $\mathbb{E}_q w^2 = \int w \varphi \, dx = \frac{s}{\sqrt{2\pi}} \int e^{-x^2 (2 - 1/s^2)/2} \, dx$. Tích phân này hữu hạn khi và chỉ khi $2 - 1/s^2 > 0$, tức là $2s^2 > 1$, và khi đó nó bằng $s/\sqrt{2 - 1/s^2} = s^2/\sqrt{2s^2 - 1}$. Với $s^2 = 2$, nó bằng $2/\sqrt{3} = 1.154701$. Với $f = x^2$, $\mathbb{E}_q (wf)^2 = \int w x^4 \varphi \, dx$, với hàm dưới dấu tích phân tỉ lệ với $x^4 e^{-x^2(2 - 1/s^2)/2}$. Khi $2s^2 \le 1$, số mũ $\ge 0$, và tích phân bằng $\infty$.
:::

::: solution exr:imps-ess-values
$(1 + 2 + 3 + 4)^2/(1 + 4 + 9 + 16) = 100/30 = 10/3$. Với $n - 1$ số 1 và một số $M$, $\mathrm{ESS} = (n - 1 + M)^2/(n - 1 + M^2)$. Với $n = M = 100$, giá trị này là $199^2/10\,099 = 3.92$: một trọng số lớn làm cho 100 lần rút chỉ có giá trị bằng khoảng 4 lần rút.
:::

::: solution exr:imps-best-shift
Đặt $g(\mu) = \mu^2 + \log \bar{\Phi}(a + \mu)$ và $h = \varphi/\bar{\Phi}$. Khi đó $g'(\mu) = 2\mu - h(a + \mu)$, vì $\bar{\Phi}' = -\varphi$. Khi $\mu \to \pm\infty$, $e^{g(\mu)} \to \infty$, nên có một điểm cực tiểu, và tại đó $g' = 0$; đây chính là phương trình. Tại $\mu = a$, $g'(a) = 2a - h(2a) < 0$ vì $h(x) > x$. Tại $\mu = a + 1/(2a)$, với $x = 2a + 1/(2a) > 2a$,

$$ h(x) < x + \frac{1}{x} < 2a + \frac{1}{2a} + \frac{1}{2a} = 2\mu , $$

nên $g'(\mu) > 0$. Theo tính liên tục, $g'$ có một nghiệm trong $(a, a + 1/(2a))$. Với $a = 5$, khoảng này là $(5, 5.1)$, và nó chứa $5.097184$.
:::

::: solution exr:imps-bias-two
$\pi \propto w_u q$, nên $\pi(0) = \frac{1}{3}$, $\pi(1) = \frac{2}{3}$ và $\theta = \frac{2}{3}$. Với hai lần rút, $\tilde{\theta}_2$ bằng 0 trên $(0, 0)$, bằng 1 trên $(1, 1)$, và bằng $2/3$ trên $(0, 1)$ và $(1, 0)$. Vậy $\mathbb{E}\tilde{\theta}_2 = \frac{1}{4} \cdot 0 + \frac{1}{4} \cdot 1 + \frac{1}{2} \cdot \frac{2}{3} = \frac{7}{12}$, và độ chệch là $-\frac{1}{12}$.
:::

::: solution exr:imps-entropy-exponential
$w(x) = e^{-x}/(\kappa e^{-\kappa x}) = e^{(\kappa - 1)x}/\kappa$. Khi đó $L = \mathbb{E}_\pi \log w = (\kappa - 1)\mathbb{E}_\pi X - \log \kappa = \kappa - 1 - \log \kappa$. Ngoài ra $\mathbb{E}_q w^2 = \int_0^\infty w \, e^{-x} \, dx = \frac{1}{\kappa} \int_0^\infty e^{(\kappa - 2)x} \, dx = \frac{1}{\kappa(2 - \kappa)}$ với $\kappa < 2$. Với $\kappa = 0.5$: $e^L = 1.2131$ và $\mathbb{E}_q w^2 = 1.3333$. Với $\kappa = 1.9$: $e^L = 1.2945$ và $\mathbb{E}_q w^2 = 5.2632$. Với $\kappa \ge 2$, phương sai vô hạn trong khi $L$ vẫn hữu hạn. Khi đó @prop:imps-unbiased không cho tốc độ nào, nhưng @thm:imps-chatterjee-diaconis vẫn áp dụng được.
:::

::: solution exr:imps-chi-gauss
$w(x) = \varphi_d(x)/\varphi_d(x - \mu) = e^{-\mu \cdot x + \lvert \mu \rvert^2/2}$. Khi đó $\mathbb{E}_q w^2 = \mathbb{E}_\pi w = e^{\lvert \mu \rvert^2/2} \mathbb{E} e^{-\mu \cdot Z} = e^{\lvert \mu \rvert^2}$, nên $\chi^2 = e^{\lvert \mu \rvert^2} - 1$. Và $L = \mathbb{E}_\pi \log w = \lvert \mu \rvert^2/2$, vì $\mathbb{E}_\pi(\mu \cdot X) = 0$. Với $d = 1$, $\mu = 1.5$, giới hạn là $e^{-2.25} = 0.105399$.
:::

::: solution exr:imps-shift-efficiency
Theo @exr:imps-shift-variance, $\mathbb{E}_q R^2 = e^{c^2 a^2} \bar{\Phi}((1 + c)a)$. Vậy

$$ \log \mathbb{E}_q R^2 = c^2 a^2 - \frac{(1 + c)^2 a^2}{2} + O(\log a) = -a^2 \Big( 1 - \frac{(c - 1)^2}{2} \Big) + O(\log a) , $$

và $2 \log p_a = -a^2 + O(\log a)$. Tỉ số dần tới $1 - (c - 1)^2/2$, và giới hạn này chỉ bằng 1 khi $c = 1$.
:::

::: solution exr:imps-crude-growth
$\frac{1}{n}\log(1 - p_n) \to 0$, và $-\frac{1}{n} \log p_n \to I(a)$ theo phần 2 của @thm:ldev-cramer, như trong chứng minh của @thm:imps-log-efficiency. Vậy $\frac{1}{n} \log((1 - p_n)/p_n) \to I(a) > 0$, và phương sai tương đối tăng theo hàm mũ. Vì $\mathbb{E} R_n^2 = p_n$, tỉ số của @def:imps-logarithmic-efficiency bằng $\frac{1}{2}$, nên giá trị ghi lại thô không có hiệu quả lôgarit.
:::

::: solution exr:imps-cramer-root
$\mathbb{E} e^{\gamma X} = e^{-\gamma m + \gamma^2 s^2/2} = 1$ cho $\gamma = 2m/s^2$. Mật độ nghiêng là $e^{\gamma x}$ nhân với mật độ của $\mathcal{N}(-m, s^2)$, và đó là mật độ của $\mathcal{N}(-m + \gamma s^2, s^2) = \mathcal{N}(m, s^2)$. Cận $X \le b$ không thỏa. Với phần 1 của @thm:imps-siegmund, @sec:imps-siegmund chỉ dùng cận này để làm cho $\Lambda$ hữu hạn trên $[0, \infty)$, và với phân phối chuẩn, $\Lambda$ hữu hạn trên $\mathbb{R}$. Vậy ước lượng vẫn không chệch, và $\tilde{\mathbb{E}} R^2 \le e^{-2\gamma u}$ vẫn đúng, nhưng cận dưới của phần 2 và cận của phần 3 cần một cận cho phần vượt quá.
:::

::: solution exr:imps-joint-limit
Theo định lý giới hạn trung tâm trong $\mathbb{R}^2$, cặp này hội tụ theo phân phối tới một vectơ chuẩn có ma trận hiệp phương sai của $(A_1, B_1)$. Cầu phương cho $\operatorname{Var} A_1 = 5.212831 \cdot 10^{-2}$, $\operatorname{Var} B_1 = 1.422341 \cdot 10^{-2}$ và $\operatorname{Cov}(A_1, B_1) = -2.623748 \cdot 10^{-2}$, với hệ số tương quan $-0.9636$. Chương trình, với $4000$ lần chạy với $n = 1000$ và hạt giống $(2026, 12)$, tìm được $5.254008 \cdot 10^{-2}$, $1.450829 \cdot 10^{-2}$, $-2.660225 \cdot 10^{-2}$ và $-0.9635$. Chứng minh viết $\tilde{\theta}_n - \theta = \bar{A}_n/(\bar{B}_n + c)$, trong đó $\bar{B}_n + c \to c$ hầu chắc chắn. Khi đó bổ đề Slutsky chỉ cần giới hạn của $\sqrt{n}\bar{A}_n$; dao động của $\bar{B}_n$ có cấp $n^{-1/2}$ và được nhân với $\bar{A}_n$, đại lượng có cùng cấp đó.
:::

::: solution exr:imps-lundberg
$\mathbb{E}[M_{n+1} \mid X_1, \ldots, X_n] = M_n \mathbb{E} e^{\gamma X} = M_n$, và $M_n$ khả tích, nên $M_n$ là một martingale. Thời điểm $\tau \wedge n$ là một thời điểm dừng với $0 \le \tau \wedge n \le n$, nên phần 1 của @thm:mart-optional-stopping cho $\mathbb{E} M_{\tau \wedge n} = M_0 = 1$. Trên $\{\tau \le n\}$, $M_{\tau \wedge n} = e^{\gamma S_\tau} > e^{\gamma u}$, và $M_{\tau \wedge n} > 0$ ở những nơi khác. Vậy $1 \ge e^{\gamma u} \mathbb{P}(\tau \le n)$. Cho $n \to \infty$: $\psi(u) = \mathbb{P}(\tau < \infty) \le e^{-\gamma u}$.
:::

::: solution exr:imps-two-sided
$p_n = 2\bar{\Phi}(a\sqrt{n})$, nên $\frac{1}{n} \log p_n \to -a^2/2$. Dưới $\mathbb{P}_\theta$, trọng số là $W = e^{-\theta S_n + n\theta^2/2}$, và $\mathbb{E}_\theta R_n^2 = \mathbb{E}[W \mathbf{1}_A]$. Giả sử $\theta \ge 0$. Trên $\{S_n \le -na\}$, $W \ge e^{n(\theta a + \theta^2/2)}$, nên

$$ \frac{1}{n} \log \mathbb{E}_\theta R_n^2 \ge \theta a + \frac{\theta^2}{2} + \frac{1}{n} \log \bar{\Phi}(a\sqrt{n}) \to \theta a + \frac{\theta^2}{2} - \frac{a^2}{2} \ge -\frac{a^2}{2} . $$

Với $\theta < 0$, dùng $\{S_n \ge na\}$ theo cùng cách đó. Vậy không có phép nghiêng đơn lẻ nào đạt tới $-a^2$. Hỗn hợp có mật độ $D = \frac{1}{2}(e^{aS_n} + e^{-aS_n}) e^{-na^2/2} \ge \frac{1}{2} e^{a\lvert S_n \rvert - na^2/2}$ đối với $\mathbb{P}$, và $D > 0$. Vậy $\mathbb{P}(A) = \mathbb{E}_D[\mathbf{1}_A/D]$, và trên $A$ trọng số là $1/D \le 2e^{-na^2/2}$. Khi đó $p_n^2 \le \mathbb{E}_D R_n^2 = \mathbb{E}[\mathbf{1}_A/D] \le 2e^{-na^2/2} p_n$, và cả hai cận đều cho tốc độ $-a^2$.
:::

::: solution exr:imps-cd-sharp
Ở đây $w(y) = \varphi(y - a)/\varphi(y) = e^{ay - a^2/2}$, và $Y = a + Z$, nên $\log w(Y) = L + aZ$ với $a = \sqrt{2L}$. Với khẳng định thứ nhất, $t = \log n - L \ge \varepsilon L$, và phần 1 với $f = 1$ cho

$$ \mathbb{E} \lvert I_n(1) - 1 \rvert \le e^{-\varepsilon L/4} + 2\sqrt{\mathbb{P}(Z > \varepsilon L/(2a))} = e^{-\varepsilon a^2/8} + 2\sqrt{\mathbb{P}(Z > \varepsilon a/4)} \to 0 . $$

Với khẳng định thứ hai, $s = L - \log n \ge \varepsilon L$, và phần 2 với $\delta = \frac{1}{2}$ cho $\mathbb{P}(I_n(1) \ge \frac{1}{2}) \le e^{-\varepsilon L/2} + 2\mathbb{P}(Z \le -\varepsilon a/4) \to 0$. Cả hai cận đều giảm theo $t$ và theo $s$, nên các bất đẳng thức $t \ge \varepsilon L$ và $s \ge \varepsilon L$ là đủ. Điểm mấu chốt là $\log w(Y)$ có độ lệch chuẩn $\sqrt{2L}$, nhỏ so với $L$.
:::

::: solution exr:imps-lean-change
Bổ đề của thư viện phát biểu đẳng thức với hai vế theo thứ tự ngược lại, nên chứng minh chỉ có một dòng:

```lean
open MeasureTheory in
example {α : Type*} [MeasurableSpace α] (μ ν : Measure α) [IsProbabilityMeasure μ]
    [IsProbabilityMeasure ν] (h : μ ≪ ν) (f : α → ℝ) :
    ∫ x, f x ∂μ = ∫ x, (μ.rnDeriv ν x).toReal * f x ∂ν :=
  (integral_toReal_rnDeriv_mul h).symm
```

Bổ đề cần `HaveLebesgueDecomposition μ ν` và `SigmaFinite μ`. Cả hai đều suy ra từ các instance cho độ đo xác suất.
:::
