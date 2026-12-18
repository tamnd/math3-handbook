---
title: Tính khả tích đều
source: content/N6-measure/06-convergence-theorems/06-mct-uniform-integrability.md
source_hash: "7279a041"
translator: agent
reviewed_by: ""
---

Hội tụ bị chặn đòi hỏi một hàm khả tích nằm trên toàn bộ dãy. Điều này thường đòi hỏi quá nhiều. Trên $(0, 1]$, cho
$$ u_n = (n + 1) \, \mathbf{1}_{(1/(n + 1), 1/n]} \qquad (n \ge 1). $$
Khi đó $u_n \to 0$ tại mọi điểm và $\int u_n = (n + 1) \big(\frac1n - \frac{1}{n + 1}\big) = \frac1n \to 0$. Vậy các tích phân đúng là hội tụ tới tích phân của giới hạn. Nhưng hàm bao nhỏ nhất bằng $k + 1$ trên $(\frac{1}{k + 1}, \frac1k]$, không nhỏ hơn $\frac1x$, với tích phân $\sum_k \frac1k = \infty$. Hội tụ bị chặn không thấy được điều này. Điều kiện của mục này thấy được.

## Định nghĩa

Khối lượng của $|f|$ phía trên một mức $M$ là $\int_{\{|f| > M\}} |f| \, d\mu$. Với một hàm khả tích $f$, nó dần tới $0$ khi $M \to \infty$, theo @thm:mct-dominated với hàm bao $|f|$. Tính khả tích đều đòi hỏi điều này với cùng một tốc độ cho mọi phần tử của một họ.

::: definition def:mct-uniformly-integrable
Một họ $\mathcal{F}$ các hàm khả tích trên $X$ là **khả tích đều** nếu
$$ \tau(M) = \sup_{f \in \mathcal{F}} \int_{\{|f| > M\}} |f| \, d\mu \to 0 \quad \text{khi } M \to \infty. $$ {#eq:mct-tail}
Ta gọi $\tau$ là hàm đuôi của $\mathcal{F}$.
:::

@fig:mct-tails vẽ các hàm đuôi của dãy $(u_n)$ ở trên và của các gai $t_n = n \mathbf{1}_{(0, 1/n)}$ của @sec:mct-escape.

::: figure fig:mct-tails {fig=n6-mct-tails width=0.9}
Hàm đuôi $\tau(M)$ của @eq:mct-tail với hai dãy trên $(0, 1]$. Với các gai $t_n$, khối lượng phía trên $M$ của mỗi $t_n$ với $n > M$ là toàn bộ khối lượng $1$ của nó, nên $\tau(M) = 1$. Với dãy $u_n$, chỉ các $u_n$ với $n + 1 > M$ có khối lượng phía trên $M$, và các khối lượng $\frac1n$ của chúng nhỏ, nên $\tau(M) = \frac{1}{\lfloor M \rfloor}$ với $M \ge 1$.
:::

Vậy $(u_n)$ khả tích đều còn các gai thì không. Ba sự kiện sau cho thêm ví dụ.

- Một họ có một hàm bao khả tích $g$ thì khả tích đều, vì $\int_{\{|f| > M\}} |f| \le \int_{\{g > M\}} g \to 0$.
- Nếu $\mu(X) < \infty$ và $\sup_f \int |f|^2 = C < \infty$, thì họ khả tích đều. Trên $\{|f| > M\}$ ta có $|f| \le \frac{|f|^2}{M}$, nên $\tau(M) \le \frac{C}{M}$.
- Nếu $\mu(X) < \infty$, một họ khả tích đều thì bị chặn theo tích phân. Chọn $M$ với $\tau(M) \le 1$. Khi đó $\int |f| \le M \mu(X) + 1$ với mọi $f$ trong họ.

Các gai cho thấy một chặn trên của $\int |f|$ không cho tính khả tích đều.

## Định lý Vitali

::: theorem thm:mct-vitali (Định lý hội tụ Vitali)
Cho $\mu(X) < \infty$, cho $(f_n)$ là một dãy khả tích đều các hàm đo được, và cho $f$ đo được với $f_n \to f$ hầu khắp nơi. Khi đó $f$ khả tích, và
$$ \int |f_n - f| \, d\mu \to 0, \qquad \text{nên} \qquad \int f_n \, d\mu \to \int f \, d\mu . $$
:::

::: proof
Theo sự kiện thứ ba ở trên, $\int |f_n| \le C$ với mọi $n$. Bổ đề Fatou (@thm:mct-fatou) áp dụng cho $|f_n|$ cho $\int |f| \le \liminf_n \int |f_n| \le C$. Vậy $f$ khả tích.

Với $M > 0$, cho $\varphi_M(y) = \max(-M, \min(y, M))$ cắt một số ở các mức $\pm M$. Khi đó $|y - \varphi_M(y)| \le |y| \mathbf{1}_{\{|y| > M\}}$, và bất đẳng thức tam giác cho
$$ |f_n - f| \le |f_n| \mathbf{1}_{\{|f_n| > M\}} + |\varphi_M(f_n) - \varphi_M(f)| + |f| \mathbf{1}_{\{|f| > M\}} . $$
Cho $\varepsilon > 0$. Chọn $M$ đủ lớn để $\tau(M) < \varepsilon$ và $\int_{\{|f| > M\}} |f| < \varepsilon$. Cách chọn thứ hai làm được vì $f$ khả tích. Số hạng giữa dần tới $0$ hầu khắp nơi, vì $\varphi_M$ liên tục, và nó không vượt quá $2M$. Vì $\mu(X) < \infty$, @cor:mct-bounded cho $\int |\varphi_M(f_n) - \varphi_M(f)| \to 0$. Vậy
$$ \limsup_n \int |f_n - f| \le \varepsilon + 0 + \varepsilon . $$
Vì $\varepsilon$ tùy ý, $\int |f_n - f| \to 0$. Cuối cùng, $|\int f_n - \int f| \le \int |f_n - f|$.
:::

Định lý cần $\mu(X) < \infty$. Trên $[0, \infty)$ các bệ $w_n = \frac1n \mathbf{1}_{[0, n]}$ có $\tau(M) = 0$ với $M \ge 1$, nhưng $\int w_n = 1$ và $w_n \to 0$. Chiều ngược lại cũng đúng: nếu $\mu(X) < \infty$, $f_n \to f$ hầu khắp nơi và mọi hàm đều khả tích, thì $\int |f_n - f| \to 0$ kéo theo $(f_n)$ khả tích đều (@exr:mct-vitali-converse). Vậy trên một không gian độ đo hữu hạn, tính khả tích đều chính là điều kiện đúng.

::: check chk:mct-uniform-integrability
1. Tìm hàm đuôi của họ $\{\mathbf{1}_A : A \in \mathcal{A}\}$ trên một không gian độ đo hữu hạn.
2. Họ $\{n \mathbf{1}_{(0, 1/n^2)} : n \ge 1\}$ trên $(0, 1]$ có khả tích đều không? Dùng sự kiện thứ hai ở trên.
3. Vì sao chứng minh của @thm:mct-vitali không dùng được cho các bệ $w_n$?
:::
