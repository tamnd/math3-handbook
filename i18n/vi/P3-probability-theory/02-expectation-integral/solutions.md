---
title: Lời giải
source: content/P3-probability-theory/02-expectation-integral/solutions.md
source_hash: "1c689da1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pexp-two-ways
1. Trên $\Omega$: $\int_0^1 \omega^2 \, d\omega = \frac13$. Theo phân phối của $V$: $\int_0^1 v \cdot \frac{1}{2\sqrt{v}} \, dv = \int_0^1 \frac{\sqrt{v}}{2} \, dv = \frac13$.
2. Bước đi từ hàm đơn giản tới một $g \ge 0$ đo được cần định lý hội tụ đơn điệu, để chuyển qua giới hạn trong $\mathbb{E}[g_k(X)]$ và trong $\int g_k \, d\mu_X$. Các hàm đơn giản được lấy không âm để chúng có thể tăng tới $g$ và định lý áp dụng được; nếu có dấu, một kỳ vọng dạng $\infty - \infty$ có thể xuất hiện.
3. Không. $\mathbb{E}[X^2] = \int \frac{x^2 \, dx}{\pi (1 + x^2)} = \infty$, vì hàm dưới dấu tích phân dần tới $\frac1\pi$.
:::

::: answer chk:pexp-inequalities
1. $\mathbb{P}(X \ge 3) = e^{-3} \approx 0.0498$, còn bất đẳng thức Markov cho $\frac13$. Bất đẳng thức Chebyshev cho $\mathbb{P}(|X - 1| \ge 2) \le \frac{1}{4}$, trong khi giá trị chính xác là $\mathbb{P}(X \ge 3) \approx 0.0498$, vì $X \ge 0$.
2. Lấy $p = 1$ và $q = 2$ trong @prop:pexp-lyapunov.
3. $\mathbb{P}(X > 0) + \mathbb{P}(X > 1) + \mathbb{P}(X > 2) = 1 + \frac23 + \frac13 = 2$, đúng bằng $\mathbb{E}[X]$.
:::

::: answer chk:pexp-limits
1. $X_n \to 0$ hầu chắc chắn, và $\mathbb{E}[X_n] = n \to \infty$. Định lý hội tụ bị trội không áp dụng được, vì không có biến khả tích nào nằm trên mọi $X_n$. Bổ đề Fatou vẫn đúng và cho $0 \le \infty$.
2. $\mathbb{E}[N] \cdot \frac12 = 4 \cdot \frac12 = 2$.
3. Với $n > K$, $X_n \mathbf{1}\{X_n > K\} = X_n$, nên kỳ vọng đuôi bằng $1$. Với $n \le K$, $X_n \le K$, nên kỳ vọng đuôi bằng $0$.
:::

::: answer chk:pexp-ui
1. Có. $\mathbb{E}[X_n^2] = (\log n)^2 / n$ bị chặn (giá trị lớn nhất của nó vào khoảng $0.54$, gần $n = 7$), nên phần 3 của @prop:pexp-bounded-lp-ui áp dụng được với $p = 2$.
2. $\mathbb{E}[X_n^2] = \sigma_n^2 \le 4$, nên phần 3 của @prop:pexp-bounded-lp-ui áp dụng được với $p = 2$.
3. $\mathbb{E}[|X| \mathbf{1}_A] \le 3 \, \mathbb{P}(A)$, nên $\delta = \varepsilon / 3$ thỏa mãn.
:::

::: answer chk:pexp-vitali
1. $\bar X_n \to \frac12$ theo xác suất, nên $\bar X_n^2 \to \frac14$ theo xác suất. Các biến này nằm trong $[0, 1]$, nên chúng khả tích đều và $\mathbb{E}[\bar X_n^2] \to \frac14$. Thật vậy, $\mathbb{E}[\bar X_n^2] = \frac14 + \frac{1}{4n}$.
2. Theo @thm:pexp-vitali, $\mathbb{E}|X_n - 0| \to 0$, và $\mathbb{E}[X_n] = \mathbb{E}|X_n|$.
3. Khoảng cách biến phân toàn phần là $\frac12 \cdot \frac{2}{n + 1} = \frac{1}{n + 1} = \frac{1}{10}$.
:::

::: answer chk:pexp-modes
1. $X_n = 0$ ngay khi $n > 1/U$, nên $X_n \to 0$ hầu chắc chắn, do đó cũng hội tụ theo xác suất và theo phân phối. $\mathbb{E}|X_n| = 1/\sqrt{n} \to 0$, nên dãy hội tụ trong $L^1$. $\mathbb{E}[X_n^2] = 1$, nên dãy không hội tụ trong $L^2$.
2. Tại $\omega = 0$, $X_{2^k}(0) = 1$ với mọi $k$, nên dãy con này không hội tụ tại đó. Dãy con $n_k = 2^{k + 1} - 1$ là hàm chỉ thị của $[1 - 2^{-k}, 1)$, và nó dần tới $0$ tại mọi $\omega \in [0, 1)$.
3. $\min(X_n, 1) = \mathbf{1}\{U < 1/n\}$, nên $d(X_n, 0) = 1/n$.
:::

::: answer chk:pexp-change-measure
1. $\mathbb{Q}(\{6\}) = \frac16 \cdot \frac{6}{3.5} = \frac27$, và $\mathbb{E}_\mathbb{Q}[X] = \sum_k k \cdot \frac{k}{21} = \frac{91}{21} = \frac{13}{3}$.
2. Phân phối theo $\mathbb{Q}$ có hàm mật độ $e^{\theta x - \theta^2/2} \cdot \frac{e^{-x^2/2}}{\sqrt{2\pi}} = \frac{e^{-(x - \theta)^2/2}}{\sqrt{2\pi}}$, tức là phân phối chuẩn với kỳ vọng $\theta$ và phương sai $1$.
3. $\mathbb{Q}(\Omega) = \mathbb{E}[Z]$, và một xác suất phải gán cho $\Omega$ giá trị $1$.
:::

## Bài tập

::: solution exr:pexp-two-ways-exp
Trên $\Omega$: $e^{X/2} = (1 - \omega)^{-1/2}$, và $\int_0^1 (1 - \omega)^{-1/2} \, d\omega = 2$. Theo phân phối: $\int_0^\infty e^{x/2} e^{-x} \, dx = 2$. Tổng quát, $\mathbb{E}[e^{\theta X}] = \int_0^\infty e^{-(1 - \theta) x} \, dx$, bằng $\frac{1}{1 - \theta}$ khi $\theta < 1$ và bằng vô cùng khi $\theta \ge 1$.
:::

::: solution exr:pexp-markov-poisson
Markov: $\mathbb{P}(X \ge 6) \le \frac{2}{6} = \frac13$. Chebyshev: $\mathbb{P}(X \ge 6) \le \mathbb{P}(|X - 2| \ge 4) \le \frac{2}{16} = 0.125$. Chernoff: $\mathbb{E}[e^{\theta X}] = e^{2(e^\theta - 1)}$, và $-6\theta + 2(e^\theta - 1)$ nhỏ nhất tại $e^\theta = 3$, cho $e^{4} / 3^6 \approx 0.0749$. Giá trị chính xác là $1 - e^{-2} \sum_{k=0}^{5} 2^k / k! \approx 0.0166$. Mỗi cận dùng nhiều thông tin hơn cận trước nó, và mỗi cận đều tốt hơn.
:::

::: solution exr:pexp-geometric-tail
Với $q = 1 - p$: $\mathbb{E}[N] = \sum_{k \ge 0} q^k = \frac1p$, và $\mathbb{E}[N^2] = \sum_{k \ge 0} (2k + 1) q^k = \frac{2q}{p^2} + \frac1p = \frac{2 - p}{p^2}$. Vậy $\operatorname{Var}(N) = \frac{2 - p}{p^2} - \frac{1}{p^2} = \frac{1 - p}{p^2}$. Để có công thức, lấy $p = 2$ trong $\mathbb{E}[N^2] = \int_0^\infty 2t \, \mathbb{P}(N > t) \, dt$. Trên $[k, k + 1)$, xác suất $\mathbb{P}(N > t)$ bằng $\mathbb{P}(N > k)$, vì $N$ nhận giá trị nguyên, và $\int_k^{k+1} 2t \, dt = 2k + 1$.
:::

::: solution exr:pexp-l2-l1
1. Theo bất đẳng thức Lyapunov, $\mathbb{E}|X_n - X| \le (\mathbb{E}|X_n - X|^2)^{1/2} \to 0$, và $|\mathbb{E}[X_n] - \mathbb{E}[X]| \le \mathbb{E}|X_n - X|$.
2. Viết $\|Y\|_2 = (\mathbb{E}[Y^2])^{1/2}$. Bất đẳng thức tam giác cho $\big|\|X_n\|_2 - \|X\|_2\big| \le \|X_n - X\|_2 \to 0$, nên $\mathbb{E}[X_n^2] \to \mathbb{E}[X^2]$. Cùng với phần 1, $\operatorname{Var}(X_n) = \mathbb{E}[X_n^2] - \mathbb{E}[X_n]^2 \to \operatorname{Var}(X)$.
3. $X_n = \sqrt{n} \, \mathbf{1}\{U < 1/n\}$ có $\mathbb{E}|X_n| = 1/\sqrt{n} \to 0$ và $\mathbb{E}[X_n^2] = 1$.
:::

::: solution exr:pexp-ui-sums
1. Dùng @prop:pexp-ui-forms. $\mathbb{E}|X_i + Y_i| \le \mathbb{E}|X_i| + \mathbb{E}|Y_i|$ bị chặn. Cho trước $\varepsilon$, lấy $\delta$ thỏa mãn với $\varepsilon/2$ cho cả hai họ; khi đó $\mathbb{E}[|X_i + Y_i| \mathbf{1}_A] < \varepsilon$ khi $\mathbb{P}(A) < \delta$.
2. $\mathbb{E}|\bar X_n| \le \mathbb{E}|X_1|$. Với mọi $K$ và mọi $i$, $\mathbb{E}[|X_i| \mathbf{1}_A] \le K \, \mathbb{P}(A) + \mathbb{E}[|X_i| \mathbf{1}\{|X_i| > K\}]$, và số hạng cuối chỉ phụ thuộc vào phân phối, nên nó bằng $t(K) = \mathbb{E}[|X_1| \mathbf{1}\{|X_1| > K\}]$. Do đó $\mathbb{E}[|\bar X_n| \mathbf{1}_A] \le \frac1n \sum_i \mathbb{E}[|X_i| \mathbf{1}_A] \le K \, \mathbb{P}(A) + t(K)$. Chọn $K$ với $t(K) < \varepsilon/2$ và $\delta = \varepsilon/(2K)$.
3. Theo phần 2 và @thm:pexp-vitali, với giới hạn là hằng số $\mathbb{E}[X_1]$.
:::

::: solution exr:pexp-typewriter
1. $|X_n|^p = X_n$ là hàm chỉ thị của một khoảng có độ dài $2^{-k}$ khi $2^k \le n < 2^{k + 1}$, nên $\mathbb{E}|X_n|^p = 2^{-k} \to 0$.
2. Mỗi khối phủ $[0, 1)$, nên mỗi điểm nằm trong một khoảng của mỗi khối và $\sup_n X_n = 1$. Định lý hội tụ bị trội giả thiết hội tụ hầu chắc chắn và kết luận về sự hội tụ của các kỳ vọng. Nó không bao giờ chứng minh hội tụ hầu chắc chắn.
3. $n_k = 2^{k + 1} - 1 = 2^k + (2^k - 1)$ là hàm chỉ thị của $[1 - 2^{-k}, 1)$. Với $\omega < 1$, khoảng này không chứa $\omega$ ngay khi $2^{-k} < 1 - \omega$.
:::

::: solution exr:pexp-scheffe-normal
1. $f_\mu(x) / f_0(x) = e^{\mu x - \mu^2/2}$, lớn hơn $1$ khi và chỉ khi $x > \mu/2$.
2. Theo chứng minh của @prop:pexp-scheffe, $\int |f_\mu - f_0| = 2 \int (f_\mu - f_0)^+ = 2\big(P_\mu(X > \frac\mu2) - P_0(X > \frac\mu2)\big) = 2\big(\Phi(\frac\mu2) - (1 - \Phi(\frac\mu2))\big)$, tức là $2(2\Phi(\mu/2) - 1)$. Hiệu lớn nhất đạt tại $A = (\mu/2, \infty)$.
3. Với $n = 1$, $\Phi(0.5) \approx 0.691462$ cho $0.765850$. Với $n = 16$, $\Phi(1/32) \approx 0.512465$ cho $0.049860$.
:::

::: solution exr:pexp-wald-stopping
1. $N > n$ khi và chỉ khi $X_1 + \cdots + X_n \le 1$, và biến cố này có xác suất $1/n!$, là thể tích của đơn hình $\{x_i \ge 0, \sum x_i \le 1\}$. Theo công thức đuôi, $\mathbb{E}[N] = \sum_{n \ge 0} 1/n! = e$.
2. $\{N \ge i\} = \{X_1 + \cdots + X_{i - 1} \le 1\}$ chỉ phụ thuộc vào $X_1, \ldots, X_{i-1}$, nên nó độc lập với $X_i$. Khi đó $\mathbb{E}[X_1 + \cdots + X_N] = \frac12 e \approx 1.359$.
3. Đặt $S_n = X_1 + \cdots + X_n$. Trên $\{N = n + 1\}$ ta có $S_{N-1} = S_n$, và $N = n + 1$ nghĩa là $S_n \le 1 < S_n + X_{n+1}$, điều này có xác suất $S_n$ khi biết $S_n \le 1$. Vậy $\mathbb{E}[S_{N - 1}] = \sum_{n \ge 1} \mathbb{E}[S_n^2 \mathbf{1}\{S_n \le 1\}] = \sum_{n \ge 1} \int_0^1 \frac{s^{n+1}}{(n-1)!} \, ds = \sum_{m \ge 0} \frac{1}{(m + 3) \, m!}$. Tổng này bằng $\int_0^1 x^2 e^x \, dx = e - 2$. Do đó $\mathbb{E}[X_N] = \frac{e}{2} - (e - 2) = 2 - \frac{e}{2} \approx 0.641$. Số hạng cuối không có phân phối đều: số hạng vượt qua mức $1$ thường lớn.
:::

::: solution exr:pexp-tilt-laws
1. $M(\theta) = e^{\sigma^2 \theta^2/2}$, và $e^{\theta x} e^{-x^2/(2\sigma^2)} \propto e^{-(x - \sigma^2 \theta)^2/(2\sigma^2)}$: đó là phân phối chuẩn với kỳ vọng $\sigma^2 \theta$ và phương sai $\sigma^2$. $M'/M = \sigma^2 \theta$.
2. $M(\theta) = \frac{\lambda}{\lambda - \theta}$, và hàm mật độ nghiêng là $(\lambda - \theta) e^{-(\lambda - \theta) x}$: đó là phân phối mũ với cường độ $\lambda - \theta$ và kỳ vọng $\frac{1}{\lambda - \theta} = M'/M$.
3. $M(\theta) = e^{\lambda(e^\theta - 1)}$, và các trọng số nghiêng tỉ lệ với $(\lambda e^\theta)^k / k!$: đó là phân phối Poisson với kỳ vọng $\lambda e^\theta = M'/M$.
:::

::: solution exr:pexp-vitali-converse
$\mathbb{E}|X_n| \le \mathbb{E}|X| + \mathbb{E}|X_n - X|$ bị chặn. Cố định $\varepsilon > 0$ và $n_0$ sao cho $\mathbb{E}|X_n - X| < \varepsilon$ với $n > n_0$. Họ hữu hạn $X_1, \ldots, X_{n_0}, X$ khả tích đều, nên theo @prop:pexp-ui-forms có $\delta$ sao cho $\mathbb{E}[|Y| \mathbf{1}_A] < \varepsilon$ với mọi $Y$ trong họ khi $\mathbb{P}(A) < \delta$. Với $n > n_0$, $\mathbb{E}[|X_n| \mathbf{1}_A] \le \mathbb{E}[|X| \mathbf{1}_A] + \mathbb{E}|X_n - X| < 2\varepsilon$. Vậy cả hai phần của @prop:pexp-ui-forms đều đúng.
:::

::: solution exr:pexp-vallee-poussin-converse
1. Với mỗi $j$, tính khả tích đều cho một $K$ với $\sup_i \mathbb{E}[|X_i| \mathbf{1}\{|X_i| > K\}] \le 2^{-j}$, và khi đó $\sup_i \mathbb{E}[(|X_i| - K)^+] \le 2^{-j}$. Chọn $K_j$ như vậy với $K_j > K_{j-1}$ và $K_j \ge j$.
2. Mỗi $(x - K_j)^+$ lồi và không giảm, và với $x$ cố định chỉ có hữu hạn chỉ số $j$ với $K_j < x$ đóng góp vào tổng, nên $G$ hữu hạn, lồi và không giảm. Với $x \ge 2K_j$, mỗi số hạng trong $j$ số hạng đầu tiên ít nhất bằng $x/2$, nên $G(x) \ge jx/2$ và $G(x)/x \ge j/2$.
3. Theo định lý hội tụ đơn điệu cho chuỗi, $\mathbb{E}[G(|X_i|)] = \sum_j \mathbb{E}[(|X_i| - K_j)^+] \le \sum_j 2^{-j} = 1$.
:::

::: solution exr:pexp-density-machine
Với $g = \mathbf{1}_B$: $\mathbb{E}[\mathbf{1}_B(X)] = \mu_X(B) = \int \mathbf{1}_B f \, dx$, theo giả thiết. Với $g \ge 0$ đơn giản: tính tuyến tính của cả hai vế. Với $g \ge 0$ đo được: lấy các hàm đơn giản $0 \le g_k \uparrow g$ (N6, @thm:mfn-simple-approx), khi đó $g_k(X) \uparrow g(X)$ và $g_k f \uparrow g f$, rồi dùng định lý hội tụ đơn điệu (N6, @thm:mct-monotone) cho cả hai vế. Với $\int |g| f \, dx < \infty$: trường hợp $g \ge 0$ áp dụng cho $|g|$ cho thấy $g(X)$ khả tích, và các phần $g^+$ và $g^-$ cho công thức. Với $g(x) = x$, đây là $\mathbb{E}[X] = \int x f(x) \, dx$, và với $g(x) = (x - m)^2$, đây là $\operatorname{Var}(X) = \int (x - m)^2 f(x) \, dx$, tức là các công thức của P1.
:::

::: solution exr:pexp-metric-probability
1. Với hằng số $X = 1$: $d(2X, 0) = \min(2, 1) = 1$, nhưng $2 \, d(X, 0) = 2$.
2. Chọn $n_k$ sao cho $d(X_m, X_{n_k}) < 4^{-k}$ với $m \ge n_k$. Theo bất đẳng thức bên trái trong chứng minh của @prop:pexp-metric-probability với $\varepsilon = 2^{-k}$, ta có $\mathbb{P}(|X_{n_{k+1}} - X_{n_k}| > 2^{-k}) < 2^{-k}$. Theo bổ đề của Borel và Cantelli, hầu chắc chắn $|X_{n_{k+1}} - X_{n_k}| \le 2^{-k}$ với mọi $k$ đủ lớn, nên $\sum_k |X_{n_{k+1}} - X_{n_k}| < \infty$ và $X_{n_k}$ hội tụ hầu chắc chắn tới một giới hạn $X$. Khi đó $d(X_{n_k}, X) \to 0$ theo định lý hội tụ bị trội, và $d(X_m, X) \le d(X_m, X_{n_k}) + d(X_{n_k}, X)$ nhỏ khi $m$ lớn.
3. Giả sử có $\rho$ như vậy. Dãy máy chữ $X_n$ dần tới $0$ theo xác suất, nên theo phần 2 của @prop:pexp-subsequence, mỗi dãy con có một dãy con của nó dần tới $0$ hầu chắc chắn, tức là theo $\rho$. Trong một không gian mêtric, điều này kéo theo $\rho(X_n, 0) \to 0$: nếu không, sẽ có một dãy con luôn cách $0$ một khoảng $\ge \eta > 0$, và không dãy con nào của nó có thể dần tới $0$. Vậy dãy máy chữ sẽ hội tụ hầu chắc chắn, nhưng điều đó không xảy ra.
:::

::: solution exr:pexp-escape-ui
Vì $(x - K)^+ \le x \mathbf{1}\{x > K\} \le 2 (x - K/2)^+$ với $x \ge 0$, khối lượng thoát đi trong @prop:pexp-escape bằng $0$ khi và chỉ khi $\lim_K \limsup_n \mathbb{E}[X_n \mathbf{1}\{X_n > K\}] = 0$. Giả sử $\mathbb{E}[X_n] \to \mathbb{E}[X]$. Khi đó $\mathbb{E}[X_n] < \infty$ với $n \ge n_0$. Cho trước $\varepsilon$, chọn $K$ và $n_1$ sao cho $\mathbb{E}[X_n \mathbf{1}\{X_n > K\}] < \varepsilon$ với $n \ge n_1$. Hữu hạn các $X_n$ khả tích với $n_0 \le n < n_1$ có kỳ vọng đuôi nhỏ hơn $\varepsilon$ tại một $K'$ lớn hơn nào đó. Vậy $(X_n)_{n \ge n_0}$ khả tích đều. Chiều ngược lại suy ra từ cùng bất đẳng thức đó và @prop:pexp-escape. Cần chỉ số $n_0$ vì hữu hạn các $X_n$ có thể có kỳ vọng $\infty$ mà không ảnh hưởng gì tới giới hạn, còn một họ khả tích đều thì khả tích. Nếu mọi $X_n$ đều khả tích, ta lấy được $n_0 = 1$.
:::

::: solution exr:pexp-vallee-poussin-1915
De la Vallée Poussin đòi hỏi các tích phân $\int_A |f_n|$ nhỏ đều trên các tập $A$ có độ đo nhỏ, tức là tính liên tục tuyệt đối đều trong phần 2 của @prop:pexp-ui-forms. Ông chứng minh rằng trên một tập có độ đo hữu hạn, điều này tương đương với một chặn $\sup_n \int G(|f_n|) < \infty$ với $G(x)/x \to \infty$. Đây là @thm:pexp-vallee-poussin. Với chặn dùng $x \log^+ x$: hàm $G(x) = x \log^+ x$ thỏa $\ge 0$ và $G(x)/x = \log^+ x \to \infty$, nên phần “nếu” của định lý áp dụng được; chứng minh của phần đó không dùng tính lồi. Một họ khả tích đều nhưng không thỏa chặn này là họ chỉ gồm một biến $X \ge e$ với hàm mật độ $c / (x^2 \log^2 x)$ trên $[e, \infty)$. Biến này khả tích, vì $\int_e^\infty \frac{dx}{x \log^2 x} < \infty$, và $\mathbb{E}[X \log X] = c\int_e^\infty \frac{dx}{x \log x} = \infty$.
:::

::: solution exr:pexp-scheffe-1947
Định lý của Scheffé nói rằng nếu các hàm mật độ xác suất $f_n$ dần tới một hàm mật độ xác suất $f$ hầu khắp nơi, thì $\int |f_n - f| \to 0$, và do đó $P_n(A) \to P(A)$ đều theo mọi tập Borel $A$.

1. $|F_n(x) - F(x)| = |P_n((-\infty, x]) - P((-\infty, x])| \le \frac12 \int |f_n - f| \to 0$ tại mọi $x$.
2. $F_n(x) = x + \frac{1 - \cos(2\pi n x)}{2\pi n} \to x$ với $x \in [0, 1]$, nên $P_n \to$ phân phối đều theo phân phối. Nhưng $\int_0^1 |\sin(2\pi n x)| \, dx = \frac{2}{\pi}$.
3. Theo @eq:pexp-total-variation, có các biến cố $A_n$ với $P_n(A_n) - P(A_n) = \frac1\pi$ với mọi $n$, chẳng hạn tập mà tại đó $\sin(2\pi n x) > 0$. Hội tụ theo phân phối kiểm soát từng khoảng cố định, chứ không kiểm soát mọi biến cố cùng một lúc.
:::

::: solution exr:pexp-ui-compute
Với $200\,000$ lần rút, chương trình in ra các giá trị của @ex:pexp-ui-three-families. Chúng vào khoảng $1.019$ tại mọi $K$ cho các gai, $0.706$, $0.176$, $0.045$, $0$ cho các gai nhỏ hơn, và từ $16.2$ đến $12.1$ cho họ Pareto, trong khi các giá trị chính xác của họ này lớn hơn $1020$. Trong một mẫu cỡ $m$, các giá trị lớn nhất ở gần $m$, nên ước lượng của $\mathbb{E}[X_n \mathbf{1}\{X_n > K\}]$ vào khoảng $(n + 1)(K^{-1/n} - m^{-1/n}) \approx \log(m/K)$ khi $n$ lớn, cộng thêm nhiễu. Số lần rút gấp mười lần chỉ thêm vào khoảng $\log 10 \approx 2.3$. Để đạt tới giá trị chính xác $1025$, mẫu cần khoảng $e^{1000}$ lần rút. Chính lý thuyết, chứ không phải mô phỏng, cho thấy họ này không khả tích đều.
:::

::: solution exr:pexp-lean
Ví dụ thứ nhất là `MeasureTheory.integral_map`, định lý này cần $X$ đo được hầu khắp nơi và $g$ đo được mạnh hầu khắp nơi đối với độ đo ảnh. Ví dụ thứ hai là `MeasureTheory.mul_meas_ge_le_integral_of_nonneg`, tức là bất đẳng thức Markov cho tích phân Bochner.

```lean
open MeasureTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) {X : Ω → ℝ} (hX : Measurable X)
    {g : ℝ → ℝ} (hg : Measurable g) :
    ∫ x, g x ∂(P.map X) = ∫ ω, g (X ω) ∂P := by
  exact integral_map hX.aemeasurable hg.aestronglyMeasurable

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) {X : Ω → ℝ}
    (hX0 : 0 ≤ᵐ[P] X) (hXi : Integrable X P) (a : ℝ) :
    a * P.real {ω | a ≤ X ω} ≤ ∫ ω, X ω ∂P := by
  exact mul_meas_ge_le_integral_of_nonneg hX0 hXi a
```

Cả hai mệnh đề đều không cần `P` là một xác suất. Trong mệnh đề thứ nhất, Mathlib cũng xử lý trường hợp $g$ không khả tích: khi đó cả hai vế đều bằng $0$ theo quy ước của tích phân Bochner.
:::

::: hint exr:pexp-geometric-tail
Trên mỗi khoảng $[k, k + 1)$, hàm $t \mapsto \mathbb{P}(N > t)$ là hằng.
:::

::: hint exr:pexp-escape-ui
So sánh $(x - K)^+$ và $x \mathbf{1}\{x > K\}$ theo cả hai chiều.
:::

::: hint exr:pexp-wald-stopping
Với phần 1, thể tích của $\{x \in [0, 1]^n : x_1 + \cdots + x_n \le 1\}$ là $1/n!$.
:::
