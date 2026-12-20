---
title: Lời giải
source: content/P3-probability-theory/12-markov-processes/solutions.md
source_hash: "6e290a7a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mkv-kernels
1. $Pf(x) = \frac{x^2}{4} + 1$, nên $P^2 f(x) = \frac14 \big(\frac{x^2}{4} + 1\big) + 1 = \frac{x^2}{16} + \frac54$. Ngoài ra $P^2(x, \cdot) = \mathcal{N}(\frac{x}{4}, \frac54)$, và mômen bậc hai của nó là $\frac{x^2}{16} + \frac54$.
2. $(\pi P)(1) = \frac14 \cdot 0.5 + \frac12 \cdot 0.25 = \frac14$, $(\pi P)(2) = 0.5 \, (\frac14 + \frac12 + \frac14) = \frac12$, và $(\pi P)(3) = \frac14$ theo tính đối xứng.
3. Mỗi $\delta_{2x}$ là một độ đo xác suất, và $x \mapsto \delta_{2x}(B) = \mathbf{1}_B(2x)$ đo được vì $x \mapsto 2x$ đo được. Xích là dãy $X_n = 2^n X_0$, không còn tính ngẫu nhiên nào sau thời điểm ban đầu.
:::

::: answer chk:mkv-canonical
1. $\mathbb{P}(X_0 \in B_0, X_1 \in B_1, X_2 \in B_2) = \sum_{x_0 \in B_0} \sum_{x_1 \in B_1} \sum_{x_2 \in B_2} \mu(x_0) P(x_0, x_1) P(x_1, x_2)$.
2. $C = \{\omega : \omega_k \in B \text{ với một } k \ge 0\} = \bigcup_k \{X_k \in B\}$, vì $X_k \circ \theta_5 = X_{k+5}$.
3. Mỗi $\nu_{n+1}$ gán khối lượng $1$ cho $S^{n+1}$, nên phân phối giới hạn gán khối lượng $1$ cho mỗi tập $\{x_n \in S\}$. Tập $S^{\mathbb{N}}$ là giao đếm được của các tập này.
:::

::: answer chk:mkv-strong-markov
1. $\{\tau + 1 = n\} = \{\tau = n - 1\} \in \mathcal{F}_{n-1} \subseteq \mathcal{F}_n$, nên $\tau + 1$ là một thời điểm dừng. Nói chung $\tau - 1$ thì không: $\{\tau - 1 = n\} = \{\tau = n + 1\}$ cần đến $X_{n+1}$. Với lần thăm đầu tiên tới $3$, đó là biến cố bước ngẫu nhiên ở $2$ tại thời điểm $n$ và bước tiếp theo đi lên.
2. Bước ngẫu nhiên xuất phát dưới $3$ và di chuyển từng bước $\pm 1$, nên lần đầu nó tới $3$ là bằng một bước đi lên từ $2$. Sau $\tau$ bước ngẫu nhiên bắt đầu lại từ đầu, nên bước tiếp theo của nó đi lên với xác suất $0.6$.
3. $\frac12 \big(\frac{i-1}{6} + \frac{i+1}{6}\big) = \frac{i}{6}$. Bước ngẫu nhiên tới $\{0, 6\}$ hầu chắc chắn, nên @prop:mkv-harmonic-hitting cho $\mathbb{P}_2(\text{đến } 6 \text{ trước } 0) = \frac13$.
:::

::: answer chk:mkv-poisson
1. $\mathbb{P}(T_1 > t) = \mathbb{P}(G_1 > t) = e^{-\lambda t}$, và $\mathbb{P}(N_t = 0) = e^{-\lambda t}$. Hai giá trị bằng nhau, vì $\{T_1 > t\} = \{N_t = 0\}$.
2. $\mathbb{E}[N_t N_s] = \mathbb{E}[N_s^2] + \mathbb{E}[N_s] \, \mathbb{E}[N_t - N_s] = \lambda s + \lambda^2 s^2 + \lambda s \cdot \lambda (t - s) = \lambda s + \lambda^2 s t$.
3. Theo @prop:mkv-order-statistics, khi biết $N_1 = 1$ thời điểm $T_1$ có phân phối đều trên $[0, 1]$. Khi biết $N_1 = 2$, $T_1$ là điểm nhỏ hơn trong hai điểm đều độc lập, với $\mathbb{E}[T_1] = \int_0^1 (1 - u)^2 \, du = \frac13$.
:::

::: answer chk:mkv-poisson-operations
1. Theo @thm:mkv-thinning các cuộc gọi dài tạo thành một quá trình Poisson cường độ $1$ mỗi giờ. Xác suất không có cuộc gọi dài nào trong hai giờ là $e^{-2} \approx 0.135$.
2. $\mathbb{P}(N^1_1 = k \mid N_1 = 5) = \mathbb{P}(N^1_1 = k) \mathbb{P}(N^2_1 = 5 - k) / \mathbb{P}(N_1 = 5) = \binom{5}{k} r^k (1 - r)^{5-k}$ với $r = \lambda_1 / (\lambda_1 + \lambda_2)$. Vậy đó là $\operatorname{Bin}(5, r)$.
3. Dùng phần 1 của @prop:mkv-inspection. Với xác suất $e^{-\lambda t}$ tuổi bằng $t$, và khi đó $L_t > x$ nghĩa là $R_t > x - t$. Trong trường hợp còn lại, tuổi $a < t$ có hàm mật độ $\lambda e^{-\lambda a}$. Vậy
$$ \mathbb{P}(L_t > x) = e^{-\lambda t} e^{-\lambda (x - t)} + \int_0^t \lambda e^{-\lambda a} e^{-\lambda (x - a)} \, da = (1 + \lambda t) e^{-\lambda x} . $$
Giá trị này nhỏ hơn $(1 + \lambda x) e^{-\lambda x}$ với $x > t$, vì tuổi không vượt quá $t$.
:::

::: answer chk:mkv-continuous-time
1. Các tốc độ rời là $q = (3, 2, 3)$. Các hàng của ma trận nhảy là $(0, \frac23, \frac13)$, $(\frac12, 0, \frac12)$ và $(\frac13, \frac23, 0)$. Các thời gian lưu trung bình là $\frac13$, $\frac12$ và $\frac13$.
2. $\mathbb{P}_1(X_t = 2) = \frac12 + e^{-4t} (0 - \frac12) = \frac12 - \frac12 e^{-4t}$. Tại $t = 0.5$ giá trị này là $\frac12 - \frac12 e^{-2} = 0.4323$.
3. Với mỗi $y$, $\sum_{x \ne y} \pi(x) q(x) \Pi(x, y) = \sum_{x \ne y} \pi(x) q(x, y) = \pi(y) q(y)$, theo cột $y$ của $\pi Q = 0$. Vậy $\tilde\pi$ là phân phối dừng của ma trận nhảy. Ở đây $\pi(x) q(x) = (\frac34, 1, \frac34)$ và $\tilde\pi = (0.3, 0.4, 0.3)$, nên tỉ lệ $0.4$ các bước nhảy đi tới dạng $2$. Mỗi lần ở dạng $2$ kéo dài trung bình $\frac12$, so với $\frac13$ ở các dạng khác, nên ít lần thăm hơn vẫn cho nó một nửa thời gian.
:::

::: answer chk:mkv-queue
1. $\sum_{k \ge 3} \frac13 (\frac23)^k = (\frac23)^3 = \frac{8}{27} \approx 0.296$.
2. $L = \rho / (1 - \rho)$ và $W = 1 / (\mu - \lambda)$ đều dần tới $\infty$. Với $\rho = 0.9$, $L = 9$, và với $\rho = 0.99$, $L = 99$.
3. Theo @prop:mkv-little, $W = L / \lambda = 10 / 40$ giờ, tức là $15$ phút.
:::

## Bài tập

::: solution exr:mkv-ar1-square
1. Quy nạp cho $P^n f(x) = a^{2n} x^2 + 1 + a^2 + \cdots + a^{2(n-1)}$, bằng $a^{2n} x^2 + \frac{1 - a^{2n}}{1 - a^2}$ khi $a^2 \ne 1$ và bằng $x^2 + n$ khi $a^2 = 1$. Đây là bình phương của trung bình cộng với phương sai của $P^n(x, \cdot) = \mathcal{N}(a^n x, \frac{1 - a^{2n}}{1 - a^2})$.
2. Với $\mathbb{E}[\varepsilon^2] = 1$, $\mathbb{E}[\varepsilon^4] = 3$ và các mômen bậc lẻ bằng $0$, $Pg(x) = \mathbb{E}[(ax + \varepsilon)^4] = a^4 x^4 + 6 a^2 x^2 + 3$.
:::

::: solution exr:mkv-no-arrival
1. $N_{s+t} - N_s \sim \operatorname{Poisson}(\lambda t)$, nên xác suất là $e^{-\lambda t}$.
2. Với $u = \lambda t$, $\mathbb{P}(N_t \ge 2) = 1 - e^{-u}(1 + u)$. Hàm này của $u$ bằng $0$ tại $u = 0$ và có đạo hàm $u e^{-u} \le u$, nên nó không vượt quá $u^2 / 2$. Khi đó $\mathbb{P}(N_t \ge 2) / t \le \lambda^2 t / 2 \to 0$.
:::

::: solution exr:mkv-order-mean
Theo @prop:mkv-order-statistics, $T_k$ là điểm nhỏ thứ $k$ trong $n$ điểm đều độc lập của $[0, t]$. Các điểm cắt $[0, t]$ thành $n + 1$ khoảng $D_1, \ldots, D_{n+1}$ có tổng bằng $t$. Hàm mật độ $n! / t^n$ trên đơn hình không thay đổi dưới mỗi hoán vị của các khoảng, vì hoán vị đó là một ánh xạ afin của $(D_1, \ldots, D_n)$ với định thức $\pm 1$ biến đơn hình thành chính nó. Vậy các khoảng có cùng một phân phối, mỗi khoảng có trung bình $t / (n + 1)$, và $\mathbb{E}[T_k] = \mathbb{E}[D_1 + \cdots + D_k] = k t / (n + 1)$.
:::

::: solution exr:mkv-two-state-q
$$ Q = \begin{pmatrix} -\alpha & \alpha \\ \beta & -\beta \end{pmatrix} , \qquad \Pi = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Phương trình $\pi Q = 0$ có dạng $\alpha \pi(0) = \beta \pi(1)$, nên $\pi = \big(\frac{\beta}{\alpha + \beta}, \frac{\alpha}{\alpha + \beta}\big)$.
:::

::: solution exr:mkv-ar1-stationary
1. Hàm đặc trưng của $P^n(x, \cdot)$ là $\exp\big(i s a^n x - \frac{s^2}{2} \frac{1 - a^{2n}}{1 - a^2}\big)$. Nó dần tới $\exp\big(-\frac{s^2}{2(1 - a^2)}\big)$, hàm đặc trưng của $\pi$, với mỗi $s$. Vậy $P^n(x, \cdot) \Rightarrow \pi$ theo @thm:chf-levy-continuity.
2. Cho $\nu$ là phân phối dừng, tức là $\nu = \nu P^n$. Với $h$ liên tục bị chặn, $\int h \, d\nu = \int P^n h(x) \, \nu(dx)$. Theo phần 1, $P^n h(x) \to \int h \, d\pi$ với mỗi $x$, và $\lvert P^n h \rvert \le \sup \lvert h \rvert$. Định lý hội tụ bị trội cho $\int h \, d\nu = \int h \, d\pi$ với mọi $h$ liên tục bị chặn, nên $\nu = \pi$.
3. Với $a = 1$, $P^n(x, \cdot) = \mathcal{N}(x, n)$ và $P^n(x, [-K, K]) \le K / \sqrt{n}$, vì hàm mật độ của $\mathcal{N}(x, n)$ không vượt quá $1 / (2 \sqrt{n})$. Một phân phối dừng $\nu$ sẽ có $\nu([-K, K]) = \int P^n(x, [-K, K]) \, \nu(dx) \le K / \sqrt{n}$ với mỗi $n$, nên $\nu([-K, K]) = 0$ với mỗi $K$ và $\nu(\mathbb{R}) = 0$.
:::

::: solution exr:mkv-superposition-race
Cho $S \sim \operatorname{Exp}(\lambda_2)$ là lần đến đầu tiên của $N^2$. Nó độc lập với $N^1$, và $K = N^1_S$. Vậy
$$ \mathbb{P}(K = k) = \int_0^\infty \lambda_2 e^{-\lambda_2 s} e^{-\lambda_1 s} \frac{(\lambda_1 s)^k}{k!} \, ds = \frac{\lambda_2 \lambda_1^k}{(\lambda_1 + \lambda_2)^{k+1}} = r^k (1 - r) , $$
theo $\int_0^\infty s^k e^{-cs} \, ds = k! / c^{k+1}$.
:::

::: solution exr:mkv-two-state-exp
Nhân trực tiếp cho $Q^2 = (\alpha + \beta) \begin{pmatrix} \alpha & -\alpha \\ -\beta & \beta \end{pmatrix} = -(\alpha + \beta) Q$. Với $c = \alpha + \beta$, $Q^k = (-c)^{k-1} Q$ với $k \ge 1$, nên
$$ e^{tQ} = I + \sum_{k \ge 1} \frac{t^k (-c)^{k-1}}{k!} Q = I + \frac{1 - e^{-ct}}{c} Q . $$
Vậy $P_{00}(t) = 1 - \alpha \frac{1 - e^{-ct}}{c} = \frac{\beta + \alpha e^{-(\alpha + \beta) t}}{\alpha + \beta}$, và nó dần tới $\pi(0) = \beta / (\alpha + \beta)$.
:::

::: solution exr:mkv-mm1-line
Số khách phải chờ là $(Q - 1)^+$, nên $L_q = L - \mathbb{P}(Q \ge 1) = \frac{\rho}{1 - \rho} - \rho = \frac{\rho^2}{1 - \rho}$. Thời gian trong hệ thống là thời gian chờ cộng với một lần phục vụ có trung bình $1 / \mu$, nên $W_q = \frac{1}{\mu - \lambda} - \frac{1}{\mu} = \frac{\lambda}{\mu (\mu - \lambda)}$. Khi đó $\lambda W_q = \frac{\lambda^2}{\mu (\mu - \lambda)} = \frac{\rho^2}{1 - \rho} = L_q$, đó là định luật Little cho hàng chờ. Với $\lambda = 2$ và $\mu = 3$, $L_q = \frac43$ và $W_q = \frac23$.
:::

::: solution exr:mkv-expected-exit
Đặt $H = H_A$. Với $k < H$, $(Pg - g)(X_k) = -1$, nên martingale của @prop:mkv-chain-martingale dừng tại $H$ là $g(X_{n \wedge H}) - g(i) + n \wedge H$. Một martingale dừng là một martingale (@thm:mart-transform), nên $\mathbb{E}_i[n \wedge H] = g(i) - \mathbb{E}_i[g(X_{n \wedge H})] \le 2 \sup \lvert g \rvert$. Theo định lý hội tụ đơn điệu $\mathbb{E}_i[H] < \infty$, nên $H < \infty$ hầu chắc chắn. Khi đó $g(X_{n \wedge H}) \to g(X_H) = 0$ và bị chặn, nên $g(i) = \mathbb{E}_i[H]$.

Phương trình là $0.4 \, g(i+1) + 0.6 \, g(i-1) - g(i) = -1$. Một nghiệm riêng là $5i$, vì $q - p = 0.2$, và các nghiệm của phương trình với $0$ thay cho $-1$ là $A + B \cdot 1.5^i$. Các giá trị biên cho
$$ g(i) = 5i - 30 \, \frac{1.5^i - 1}{1.5^6 - 1} = 5 \big(i - 6 f(i)\big) , $$
với $f$ là xác suất tới $6$ trước. Vậy $g(3) = 15 - 30 \cdot \frac{8}{35} = \frac{57}{7} \approx 8.14$.
:::

::: solution exr:mkv-inspection-limit
1. Theo phần 3 của @prop:mkv-inspection, $\mathbb{P}(L_t \le x) = \int_0^x \lambda^2 y e^{-\lambda y} \, dy$ ngay khi $t \ge x$. Vậy các hàm phân phối hội tụ tại mỗi $x$, và @prop:wconv-cdf cho hội tụ theo phân phối.
2. $\int_0^\infty y g(y) \, dy = 1 / \lambda$, và $x g(x) \lambda = \lambda^2 x e^{-\lambda x}$. Trên một quãng thời gian dài, các khoảng cách có độ dài gần $x$ phủ một phần thời gian tỉ lệ với số lượng của chúng nhân với $x$. Một thời điểm cố định ở rất xa rơi vào một khoảng cách như vậy với xác suất tỉ lệ với $x g(x)$. Đây là thiên lệch theo độ dài của khoảng cách phủ một thời điểm cố định.
:::

::: solution exr:mkv-restart-route
Với $n \ge 0$ đặt $A_n = A \cap \{\tau = n, X_n = y\}$. Vì $A \in \mathcal{F}_\tau$, biến cố $A \cap \{\tau = n\}$ chỉ phụ thuộc vào $X_0, \ldots, X_n$, và $A_n$ cũng vậy, với $A_n \subseteq \{X_n = y\}$. Nếu $\mathbb{P}(A_n) > 0$, P1, @prop:markov-restart cho
$$ \mathbb{P}(A_n, X_{n+i} = z_i \text{ với } 1 \le i \le m) = \mathbb{P}(A_n) \, \mathbb{P}_y(X_i = z_i \text{ với } 1 \le i \le m) , $$
và cả hai vế bằng $0$ nếu $\mathbb{P}(A_n) = 0$. Trên $A_n$, $X_{\tau + i} = X_{n+i}$. Lấy tổng theo $n$: các biến cố $A_n$ rời nhau và có hợp là $A \cap \{\tau < \infty, X_\tau = y\}$. Lập luận chỉ dùng việc $\tau$ là một thời điểm dừng, nên nó bao gồm cả $H_B$.
:::

::: solution exr:mkv-grid-route
1. Các số gia trên các khoảng $(t_{i-1}, t_i]$ đếm các lần thành công trong các tập khe rời nhau, nên chúng độc lập với các phân phối $\operatorname{Bin}(n_i, \lambda / m)$. Ở đây $n_i$ là số khe nằm trong $(t_{i-1}, t_i]$, với $\lvert n_i - m (t_i - t_{i-1}) \rvert \le 1$, nên $n_i \lambda / m \to \lambda (t_i - t_{i-1})$. P1, @thm:poisson-limit cho giới hạn của mỗi thừa số của hàm xác suất đồng thời, và giới hạn là một tích các phân phối Poisson.
2. Các khoảng cách $G^{(m)}_1, G^{(m)}_2, \ldots$ giữa số thứ tự của các khe có thành công là độc lập và có phân phối hình học với tham số $\lambda / m$, và $\mathbb{P}(G^{(m)}_1 / m > x) = (1 - \lambda / m)^{\lfloor m x \rfloor} \to e^{-\lambda x}$. Vậy $G^{(m)}_1 / m \Rightarrow E$ với $E \sim \operatorname{Exp}(\lambda)$ (@prop:wconv-cdf), và các hàm đặc trưng hội tụ. Với $s \in \mathbb{R}^K$, hàm đặc trưng của $\sum_j s_j G^{(m)}_j / m$ là tích các hàm đặc trưng của các số hạng, nên nó dần tới hàm đặc trưng của $\sum_j s_j E_j$ với $E_1, \ldots, E_K$ là các bản sao độc lập của $E$. Theo @thm:chf-levy-continuity và @thm:chf-cramer-wold, $(G^{(m)}_j / m)_{j \le K}$ hội tụ theo phân phối tới $(E_j)_{j \le K}$. Các tổng riêng là một ánh xạ liên tục, nên @thm:wconv-mapping cho khẳng định.
3. Cố định $n_1, \ldots, n_k \ge 0$, đặt $s_i = n_1 + \cdots + n_i$ và $K = s_k + 1$. Biến cố các số gia bằng $n_1, \ldots, n_k$ là $\{T_{s_i} \le t_i < T_{s_i + 1} \text{ với mỗi } i\}$, với $T_0 = 0$, đối với $N$, và tương tự đối với $N^{(m)}$. Nó là $\{(T_1, \ldots, T_K) \in D\}$ với một tập $D$ có biên nằm trong hợp của các tập $\{T_j = t_i\}$. Các tập này có xác suất $0$, vì $T_j$ có hàm mật độ. Theo @thm:wconv-portmanteau và phần 2, xác suất đối với $N^{(m)}$ dần tới xác suất đối với $N$. Theo phần 1, nó cũng dần tới tích các xác suất Poisson. Điều này chứng minh các phần 2 và 3.
:::

::: solution exr:mkv-colouring
Cố định $0 = t_0 < \cdots < t_k$, đặt $\Delta_j = t_j - t_{j-1}$, và cho $a_{jc} \ge 0$ với $n_j = \sum_c a_{jc}$. Khi biết các số đếm $n_j$ của $N$ trong các khoảng, màu của các điểm trong khoảng $j$ tạo thành một khối của các màu độc lập. Vậy số điểm mỗi màu ở đó có phân phối đa thức, độc lập theo $j$. Do đó xác suất để khoảng $j$ chứa $a_{jc}$ điểm màu $c$ với mỗi $j$ và $c$ là
$$ \prod_{j=1}^{k} e^{-\lambda \Delta_j} \frac{(\lambda \Delta_j)^{n_j}}{n_j!} \cdot \frac{n_j!}{\prod_c a_{jc}!} \prod_c p_c^{a_{jc}} = \prod_{j=1}^{k} \prod_{c=1}^{m} e^{-p_c \lambda \Delta_j} \frac{(p_c \lambda \Delta_j)^{a_{jc}}}{a_{jc}!} , $$
vì $\sum_c p_c = 1$. Vậy $mk$ số gia là độc lập và có phân phối Poisson với các trung bình $p_c \lambda \Delta_j$. Mỗi quá trình màu đếm một phần các điểm của $N$, nên nó thỏa mãn phần 1 của @def:mkv-poisson-process. Các phân phối hữu hạn chiều của $m$ quá trình là các tích, nên các quá trình độc lập.
:::

::: solution exr:mkv-finite-queue
1. Lấy tổng các cột $y \in C$ của $\pi Q = 0$: $\sum_{y \in C} \sum_x \pi(x) q(x, y) = 0$. Với $x \in C$, các hàng có tổng bằng $0$, nên $\sum_{y \in C} q(x, y) = -\sum_{y \notin C} q(x, y)$. Tổng trở thành $-\sum_{x \in C, y \notin C} \pi(x) q(x, y) + \sum_{x \notin C, y \in C} \pi(x) q(x, y) = 0$. Với một xích sinh tử và $C = \{0, \ldots, k\}$, chỉ có các tốc độ $q(k, k+1) = \lambda_k$ và $q(k+1, k) = \mu_{k+1}$ đi qua lát cắt, và điều này cho @eq:mkv-detailed-balance. Chiều đảo là bước cuối cùng của chứng minh @prop:mkv-birth-death-stationary.
2. Ở đây $\lambda_k = \lambda$ với $k < N$, $\lambda_N = 0$ và $\mu_k = \mu$. Vậy $\pi_N(k) = \rho^k (1 - \rho) / (1 - \rho^{N+1})$ với $\rho \ne 1$. Một khách đến bị từ chối khi hàng đợi có $N$ khách. Các lần đến xảy ra với cường độ $\lambda$ bất kể trạng thái, nên trong chế độ dừng một khách đến gặp $N$ khách với xác suất $\pi_N(N) = \rho^N (1 - \rho) / (1 - \rho^{N+1})$. Với $\rho < 1$, $\pi_N(k) \to (1 - \rho) \rho^k$, phân phối của @thm:mkv-mm1. Với $\lambda = \mu$ phân phối là đều trên $\{0, \ldots, N\}$.
:::

::: solution exr:mkv-erlang1909
Erlang giả thiết rằng các cuộc gọi đến độc lập với nhau, trải đều theo thời gian, với một số trung bình cố định trong mỗi đơn vị thời gian. Ông tìm ra rằng số cuộc gọi trong một khoảng có độ dài cố định có phân phối Poisson, với trung bình tỉ lệ với độ dài. Theo ngôn ngữ của ta, các cuộc gọi tạo thành một quá trình Poisson: số đếm trong một khoảng độ dài $t$ là $\operatorname{Poisson}(\lambda t)$, theo phần 3 của @def:mkv-poisson-process, và số đếm trong các khoảng rời nhau là độc lập, theo phần 2. @thm:mkv-poisson-increments cho thấy các khoảng cách mũ giữa các cuộc gọi cho cùng một mô hình.
:::

::: solution exr:mkv-kolmogorov1931
Kolmogorov xuất phát từ các xác suất chuyển $P(s, x; t, A)$ thỏa mãn phương trình Chapman-Kolmogorov với $s < u < t$. Với hữu hạn trạng thái, ông giả thiết rằng các xác suất chuyển trong thời gian ngắn có đạo hàm, đó là các tốc độ chuyển từ một trạng thái sang trạng thái khác. Dưới các điều kiện này, ông suy ra hai hệ phương trình, một hệ theo thời điểm sau và một hệ theo thời điểm trước. Với các tốc độ không phụ thuộc thời gian, đó là $P'(t) = P(t) Q$ và $P'(t) = Q P(t)$ của @prop:mkv-forward-backward. Với các trạng thái trong $\mathbb{R}$, ông giả thiết rằng hai mômen đầu tiên của các dịch chuyển nhỏ biến thiên tuyến tính theo thời gian, và ông tìm ra các phương trình khuếch tán.
:::

::: solution exr:mkv-gillespie-compute
1. Với hạt giống $s = 1, \ldots, 5$ và $T = 10^4$, các tỉ lệ là $(0.2485, 0.4988, 0.2527)$, $(0.2487, 0.4998, 0.2515)$, $(0.2509, 0.4987, 0.2504)$, $(0.2486, 0.5011, 0.2503)$ và $(0.2541, 0.4936, 0.2523)$. Sai số lớn nhất là $0.0064$.
2. Các lần chạy có $2.5068$, $2.5099$, $2.5213$, $2.5342$ và $2.5402$ bước nhảy mỗi đơn vị thời gian, so với $\sum_x \pi(x) q(x) = \frac34 + 1 + \frac34 = 2.5$.
3. Với hạt giống $1$, các sai số lớn nhất là $0.0391$, $0.0144$, $0.0027$ và $0.0018$ với $T = 10^2$, $10^3$, $10^4$ và $10^5$. Chúng giảm gần như $1 / \sqrt{T}$, tốc độ mà định lý giới hạn trung tâm gợi ý cho các trung bình theo thời gian.
:::

::: solution exr:mkv-lean-poisson-sum
Áp dụng định lý của Mathlib, và tính phân phối của tổng tại $\{k\}$ bằng `HasLaw.measureReal_eq` và `poissonMeasure_real_singleton`.

```lean
open MeasureTheory ProbabilityTheory Real
open scoped NNReal Nat

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {X Y : Ω → ℕ}
    (hXY : IndepFun X Y P) (hX : HasLaw X Po(2) P) (hY : HasLaw Y Po(3) P) (k : ℕ) :
    P.real {ω | X ω + Y ω = k} = exp (-5) * 5 ^ k / k ! := by
  have h := hXY.hasLaw_add_poissonMeasure hX hY
  have e := h.measureReal_eq (p := fun n => n = k) (measurableSet_singleton k)
  simp only [Pi.add_apply] at e
  rw [e, Set.ofPred_eq_eq_singleton, poissonMeasure_real_singleton]
  norm_num
```
:::
