---
title: "Dừng tùy chọn"
source: content/P4-stochastic-processes/12-continuous-martingales/04-ctm-optional.md
source_hash: "e8500ee6"
translator: agent
reviewed_by: ""
---

Trong thời gian rời rạc, một martingale xét tại hai thời điểm dừng bị chặn vẫn là một martingale (@thm:mart-optional-stopping). Phép xấp xỉ của @lem:ctm-dyadic chuyển kết quả này sang thời gian liên tục.

::: theorem thm:ctm-optional-stopping (Dừng tùy chọn) {lean="none: chứng minh cần giới hạn của các thời điểm dừng nhị phân và tính khả tích đều, một lập luận dài mà Lean chưa có"}
Cho $M$ là một martingale, cho mọi quỹ đạo của nó liên tục phải, và cho $\sigma \le \tau \le N$ là các thời điểm dừng đối với $(\mathcal{F}_{t+})$, với một hằng số $N$. Khi đó $M_\sigma$ và $M_\tau$ khả tích, và $\mathbb{E}[M_\tau \mid \mathcal{F}_{\sigma+}] = M_\sigma$ hầu chắc chắn. Nếu $\sigma$ là một thời điểm dừng đối với $(\mathcal{F}_t)$, thì ta còn có $\mathbb{E}[M_\tau \mid \mathcal{F}_\sigma] = M_\sigma$ hầu chắc chắn.
:::

::: proof
Ta có thể lấy $N$ là một số nguyên, và lấy $\sigma_n \le \tau_n \le N + 1$ từ @lem:ctm-dyadic. Chúng là các thời điểm dừng của martingale rời rạc $(M_{k 2^{-n}})_{k \ge 0}$, và không vượt quá $N + 1$. Theo @thm:mart-optional-stopping, hầu chắc chắn
$$ \mathbb{E}[M_{\tau_n} \mid \mathcal{F}_{\sigma_n}] = M_{\sigma_n} , \qquad M_{\tau_n} = \mathbb{E}[M_{N+1} \mid \mathcal{F}_{\tau_n}] , \qquad M_{\sigma_n} = \mathbb{E}[M_{N+1} \mid \mathcal{F}_{\sigma_n}] . $$ {#eq:ctm-dyadic-stopping}
Vậy $(M_{\tau_n})$ và $(M_{\sigma_n})$ khả tích đều theo @prop:mconv-cexp-ui. Chúng hội tụ tới $M_\tau$ và $M_\sigma$ do tính liên tục phải, và do đó cũng hội tụ trong $L^1$ theo @thm:mct-vitali. Cho $A \in \mathcal{F}_{\sigma+}$. Khi đó $A \in \mathcal{F}_{\sigma_n}$ với mọi $n$, nên $\mathbb{E}[M_{\tau_n} ; A] = \mathbb{E}[M_{\sigma_n} ; A]$, và ở giới hạn $\mathbb{E}[M_\tau ; A] = \mathbb{E}[M_\sigma ; A]$. Vì $M_\sigma$ là $\mathcal{F}_{\sigma+}$-đo được, đây là khẳng định thứ nhất. Trong trường hợp thứ hai, $M_\sigma$ là $\mathcal{F}_\sigma$-đo được và $\mathcal{F}_\sigma \subseteq \mathcal{F}_{\sigma+}$, nên quy tắc tháp cho khẳng định.
:::

Không thể bỏ cận $N$. Với $\tau = \inf\{t : B_t = 1\}$ ta có $B_\tau = 1$, nhưng $\mathbb{E}[B_0] = 0$. Hệ quả tiếp theo là dạng mà ta dùng nhiều nhất.

::: corollary cor:ctm-unbounded (Một thời điểm dừng không có cận) {lean="none: chứng minh dựa vào định lý dừng tùy chọn trong thời gian liên tục, mà Lean chưa có"}
Cho $M$ là một martingale, cho mọi quỹ đạo của nó liên tục phải, và cho $\tau$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$. Khi đó $\mathbb{E}[M_{\tau \wedge t}] = \mathbb{E}[M_0]$ với mọi $t \ge 0$. Nếu $\tau < \infty$ hầu chắc chắn và họ $(M_{\tau \wedge t})_{t \ge 0}$ khả tích đều, chẳng hạn bị chặn, thì $\mathbb{E}[M_\tau] = \mathbb{E}[M_0]$.
:::

::: proof
Dùng định lý cho $0 \le \tau \wedge t \le t$. Khi $t \to \infty$, hầu chắc chắn $M_{\tau \wedge t} \to M_\tau$, vì hai biến này bằng nhau với $t \ge \tau$. Theo @thm:mct-vitali, các trung bình hội tụ.
:::

## Thoát khỏi khoảng khi có độ trôi

Với $\mu = 0$, martingale $B_t$ cho xác suất thoát, và $B_t^2 - t$ cho thời gian trung bình (@prop:brown-exit). Khi có độ trôi, martingale mũ đảm nhận việc thứ nhất, và $B_t$ đảm nhận việc thứ hai.

::: proposition prop:ctm-wald (Chuyển động Brown có độ trôi thoát khỏi khoảng) {lean="none: chứng minh dựa vào định lý dừng tùy chọn trong thời gian liên tục, mà Lean chưa có"}
Cho $a, b > 0$ và $\mu \ne 0$, và cho $X$ và $\tau$ như trong @eq:ctm-opening. Khi đó $\mathbb{E}[\tau] < \infty$, và
$$ \mathbb{P}(X_\tau = a) = \frac{e^{2 \mu b} - 1}{e^{2 \mu b} - e^{-2 \mu a}} , \qquad \mathbb{E}[\tau] = \frac{(a + b) \, \mathbb{P}(X_\tau = a) - b}{\mu} . $$ {#eq:ctm-drift-exit}
Khi $\mu \to 0$, hai giá trị này tiến tới $\frac{b}{a+b}$ và $ab$.
:::

::: proof
*Thời gian trung bình hữu hạn.* Nếu $\tau > n$, thì $\lvert X_k - X_{k-1} \rvert < a + b$ với $k = 1, \ldots, n$. Các số gia này độc lập với phân phối $N(\mu, 1)$. Vậy $\mathbb{P}(\tau > n) \le (1 - p)^n$ với một số $p > 0$, và $\mathbb{E}[\tau] \le \sum_{n \ge 0} \mathbb{P}(\tau > n) \le \frac1p$.

*Xác suất.* Quá trình $M_t = e^{-2 \mu X_t} = e^{-2 \mu B_t - 2 \mu^2 t}$ là martingale mũ với $\theta = -2\mu$. Với $t \le \tau$ ta có $-b \le X_t \le a$, nên $M_{\tau \wedge t}$ bị chặn. Theo @cor:ctm-unbounded, $\mathbb{E}[M_\tau] = 1$. Vì $X_\tau \in \{-b, a\}$, số $q = \mathbb{P}(X_\tau = a)$ là nghiệm của phương trình
$$ q \, e^{-2 \mu a} + (1 - q) \, e^{2 \mu b} = 1 . $$

*Giá trị trung bình.* Từ $\mathbb{E}[B_{\tau \wedge t}] = 0$ ta được $\mathbb{E}[X_{\tau \wedge t}] = \mu \, \mathbb{E}[\tau \wedge t]$. Khi $t \to \infty$, vế trái tiến tới $\mathbb{E}[X_\tau] = qa - (1 - q) b$ theo định lý hội tụ bị chặn, và vế phải tiến tới $\mu \, \mathbb{E}[\tau]$ theo định lý hội tụ đơn điệu.

*Độ trôi nhỏ.* Khai triển $e^x = 1 + x + \frac{x^2}{2} + O(x^3)$ cho $q = \frac{b}{a+b} \big(1 + \mu a + O(\mu^2)\big)$, nên $(a + b) q - b = \mu a b + O(\mu^2)$.
:::

Công thức thứ nhất chính là dự đoán @eq:ctm-walk-guess, với tử và mẫu cùng nhân với $e^{2 \mu b}$.

::: example ex:ctm-firm (Câu trả lời cho công ty)
Với $\mu = -\frac12$, $a = 1$ và $b = 2$, ta được $q = \frac{1 - e^{-2}}{e - e^{-2}} = 0.3348$ và $\mathbb{E}[\tau] = 2(2 - 3q) = 1.9914$. Thời gian trung bình gần như bằng thời gian khi không có các khoản lỗ, tức là $ab = 2$ (@fig:ctm-optional). Công ty đi nhanh hơn về đầu dưới của khoảng, nhưng đầu này lại ở xa hơn.

Với $\mu < 0$, cho $b \to \infty$. Các biến cố “đến $a$ trước $-b$” tăng tới biến cố “đến $a$ tại một thời điểm nào đó”. Vậy
$$ \mathbb{P}\Big(\sup_{t \ge 0} (B_t + \mu t) \ge a\Big) = e^{-2 \lvert \mu \rvert a} , \qquad \mu < 0 , $$ {#eq:ctm-sup-drift}
và cận trên đúng này có phân phối mũ với cường độ $2 \lvert \mu \rvert$. Với công ty này, giá trị tại $a = 1$ là $e^{-1} = 0.368$. Với $\mu > 0$, mỗi mức $a > 0$ được đạt tới hầu chắc chắn.
:::

::: figure fig:ctm-optional {fig=p4-ctm-optional width=1.0 panels=2}
Sự thoát khỏi $(-2, 1)$ như một hàm của độ trôi $\mu$. Các công thức của @prop:ctm-wald cho các đường cong. Mỗi chấm tô đặc lấy từ $4000$ lần thoát mô phỏng với bước cầu của @alg:ctm-exit, bước lưới $\frac{1}{50}$ và hạt giống numpy $12$. (a) Xác suất thoát tại $1$. Điểm rỗng là giá trị của công thức cho công ty. (b) Thời gian thoát trung bình. Nó lớn nhất tại $\mu \approx -0.23$, một độ trôi hướng ra xa đầu gần là $1$.
:::

Có thể tìm toàn bộ phân phối của thời điểm thoát theo cùng một cách. Một hàm có cùng giá trị tại hai đầu mút biến vị trí thoát chưa biết thành một hằng số.

::: example ex:ctm-exit-transform (Phân phối của thời điểm thoát)
Cho $\mu = 0$, $\lambda > 0$, $\theta = \sqrt{2 \lambda}$ và $c = \frac{b - a}{2}$. Quá trình
$$ Y_t = e^{-\lambda t} \cosh\big(\theta (B_t + c)\big) = \tfrac12 e^{\theta c} e^{\theta B_t - \theta^2 t/2} + \tfrac12 e^{-\theta c} e^{-\theta B_t - \theta^2 t/2} $$
là một martingale, và nó bị chặn cho đến thời điểm thoát $\tau$ khỏi $(-b, a)$. Tại $B_\tau = a$ và tại $B_\tau = -b$ ta có $\lvert B_\tau + c \rvert = \frac{a+b}{2}$. Vậy @cor:ctm-unbounded cho $\cosh(\theta c) = \mathbb{E}[e^{-\lambda \tau}] \cosh \frac{\theta (a+b)}{2}$, tức là
$$ \mathbb{E}[e^{-\lambda \tau}] = \frac{\cosh\big(\frac{a - b}{2} \sqrt{2 \lambda}\big)}{\cosh\big(\frac{a + b}{2} \sqrt{2 \lambda}\big)} . $$ {#eq:ctm-exit-transform}
Với $\lambda$ nhỏ, vế phải là $1 - \lambda \big(\frac{(a+b)^2}{4} - \frac{(a-b)^2}{4}\big) + O(\lambda^2) = 1 - \lambda ab + O(\lambda^2)$, và điều này lại cho giá trị trung bình $ab$.
:::

::: check chk:ctm-optional
1. Với $\mu = 0$, vì sao chứng minh về xác suất trong @prop:ctm-wald không cho gì cả?
2. Cho $\tau = \inf\{t : B_t = 1\}$. Họ $(B_{\tau \wedge t})_{t \ge 0}$ có khả tích đều không?
3. Hãy tìm $\mathbb{P}(X_\tau = a)$ với $a = b$ dưới dạng $\frac{1}{1 + e^{-2 \mu a}}$.
:::
