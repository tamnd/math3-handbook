---
title: Lời giải
source: content/P4-stochastic-processes/07-renewal-theory/solutions.md
source_hash: "a7099724"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:renw-opening
1. Mỗi khoảng cách dài 10 phút, nên khoảng cách mà bạn rơi vào có độ dài 10. Thời gian chờ có phân phối đều trên $[0, 10]$ và có trung bình 5 phút.
2. Bạn rơi vào khoảng cách 15 phút với xác suất $\frac34$. Khoảng cách trung bình mà bạn rơi vào là $\frac34 \cdot 15 + \frac14 \cdot 5 = 12.5$ phút. Thời gian chờ trung bình bằng một nửa con số đó, tức $6.25$ phút, dù khoảng cách trung bình là 10.
3. Tích là $87.12$. Các lần hỏng tới $87.6$ bỏ qua bóng đèn vẫn đang cháy, và bóng đèn này không phải là điển hình. Mục 7.2 cho hệ thức chính xác: $2 \cdot (43.56 + 1) = 89.12$ là thời điểm trung bình mà bóng đèn hiện tại hỏng, vào khoảng $87.6 + 1.5$.
:::

::: answer chk:renw-process
1. Đẳng thức $N_t = n$ có nghĩa là $n$ là chỉ số cuối cùng với $S_n \le t$. Vì các $S_k$ tăng nên điều này tương đương với $S_n \le t < S_{n+1}$. Biến cố được quyết định bởi $X_1, \ldots, X_{n+1}$.
2. Ta có $N_t = U(t) = \lfloor t/c \rfloor$ và $R_t = c (\lfloor t/c \rfloor + 1) - t$. Vế phải của @eq:renw-count-residual là $\frac tc - 1 + \lfloor \frac tc \rfloor + 1 - \frac tc = \lfloor \frac tc \rfloor$.
3. Ta có $\mathbb{E}[R_t] = 2 (U(t) + 1) - t = \frac32 + \frac12 e^{-2t}$. Tại $t = 0$ giá trị này là $2$, tức đời sống trung bình, vì bóng đèn còn mới.
:::

::: answer chk:renw-elementary
1. Đặt $Y = X_1 + X_2$. Nếu $Y > t$ thì $N_t$ bằng $0$ hoặc $1$, và nó chẵn khi $X_1 > t$. Nếu $Y \le t$ thì hai lần đổi mới đã qua, và tính chẵn lẻ bắt đầu lại từ đầu. Vậy $Z(t) = \mathbb{P}(X_1 > t) + \mathbb{E}[Z(t - Y) \mathbf{1}_{\{Y \le t\}}]$.
2. Chứng minh cần một cận trên của $\mathbb{E}[S_{N_t + 1}] - t$, tức thời gian còn lại trung bình. Với một phân phối có $\mathbb{E}[X^2] = \infty$, trung bình này không bị chặn theo $t$.
3. Với $t \le 1$, phương trình là $U(t) = t + \int_0^t U(s) \, ds$. Vậy $U' = 1 + U$ với $U(0) = 0$, và $U(t) = e^t - 1$.
:::

::: answer chk:renw-key
1. Các bước là $2$ và $\frac16$, vì $\frac12 = \frac36$ và $\frac13 = \frac26$. Phân phối thứ ba không có dạng lưới, vì $\sqrt 2$ là số vô tỉ.
2. Các khoảng cách có trung bình $7$, và bước là $1$, vì cả $2$ và $3$ đều có thể xảy ra. Vậy xác suất tiến tới $\frac17$.
3. Hàm thứ nhất khả tích Riemann trực tiếp, theo @lem:renw-dri-monotone. Hàm thứ hai thì không, vì tích phân của nó vô hạn.
:::

::: answer chk:renw-age
1. Xác suất là $\frac12 \int_1^\infty (1 + s) e^{-s} \, ds = \frac12 \cdot 3 e^{-1} \approx 0.552$.
2. Hàm mật độ là $2 (1 + r)^{-3}$, nên $\mathbb{P}(R_t > r) \to (1 + r)^{-2}$. Trung bình của nó là $\int_0^\infty (1 + r)^{-2} \, dr = 1$, gấp đôi khoảng cách trung bình. Điều này khớp với $\mathbb{E}[X^2] / (2 \mu) = 1$.
3. Với các khoảng cách nguyên và $t$ nguyên, tuổi là một số nguyên, nên phân phối giới hạn của nó không có hàm mật độ. Theo phần 2 của @thm:renw-key, $\mathbb{P}(A_n = i) \to \mathbb{P}(X > i)/\mu$ nếu bước là $1$. Với $t$ thực thì không có giới hạn, vì phần lẻ của $A_t$ bằng phần lẻ của $t$.
:::

::: answer chk:renw-reward
1. Nó làm việc $\frac{9}{10}$ thời gian. Các cặp gồm một thời gian làm việc và thời gian sửa chữa kế tiếp phải là i.i.d., nhưng hai thời gian trong một cặp có thể phụ thuộc nhau.
2. Lấy $Q_t = A_t$ và $B = (1, \infty)$. Thời gian trung bình ở trong $B$ trong một chu kỳ là $\mathbb{E}[(X - 1)^+] = \int_1^\infty \mathbb{P}(X > s) \, ds$, và chia cho $\mu$ ta lại được $0.552$.
3. Không. Thu nhập mỗi giờ tiến tới $\mathbb{E}[Y_1] / \mathbb{E}[X_1]$, theo @thm:renw-reward. Trung bình của các tỉ số gán cho các chuyến đi ngắn trọng số quá lớn.
:::

::: answer chk:renw-queues
1. Ta có $L = \lambda W = 40 \cdot 6 = 240$ giường.
2. Lấy $\mathbb{E}[B] = 1$ và $\lambda = \frac12$. Với thời gian phục vụ hằng số, $L = 0.5 + \frac{0.25}{2 \cdot 0.5} = 0.75$, còn với thời gian phục vụ mũ, $\mathbb{E}[B^2] = 2$ và $L = 0.5 + 0.5 = 1$.
3. Thời gian ở chỗ người phục vụ là $B$, và số khách ở chỗ người phục vụ là $0$ hoặc $1$. Vậy tỉ lệ thời gian mà người phục vụ bận là $\lambda \, \mathbb{E}[B] = \rho$. Điều này khớp với $\pi(0) = 1 - \rho$.
:::

::: answer chk:renw-chain-clt
1. Nếu $1 - a = b$ thì cả hai hàng của $P$ đều là $(b, a)$, nên trạng thái kế tiếp không phụ thuộc vào trạng thái hiện tại. Khi đó $\lambda = 0$ và $\sigma^2 = \pi_0 \pi_1 = ab$, tức phương sai của một lần rút độc lập.
2. Ở đây $\lambda = 0.98$, nên $\sigma^2 = \pi_0 \pi_1 \cdot \frac{1.98}{0.02} = 99 \, \pi_0 \pi_1$. Cần khoảng $9900$ bước.
3. Ở đây $\lambda = -1$, nên $\sigma^2 = 0$. Các số hạng $\bar f(X_k)$ lần lượt là $-\frac12$ và $\frac12$, nên $|T_n| \le \frac12$ với mọi $n$.
:::

## Bài tập

::: solution exr:renw-exponential
1. Biến $S_n$ có hàm mật độ $\lambda^n s^{n-1} e^{-\lambda s} / (n - 1)!$. Tổng các hàm mật độ này theo $n \ge 1$ là $\lambda e^{-\lambda s} e^{\lambda s} = \lambda$. Vậy $U(t) = \int_0^t \lambda \, ds = \lambda t$.
2. Ta có $1 - e^{-\lambda t} + \int_0^t \lambda (t - s) \lambda e^{-\lambda s} \, ds = 1 - e^{-\lambda t} + \lambda t - (1 - e^{-\lambda t}) = \lambda t$.
3. Ta có $\lambda t = \lambda t - 1 + \lambda \, \mathbb{E}[R_t]$, nên $\mathbb{E}[R_t] = 1/\lambda$ với mỗi $t$.
:::

::: solution exr:renw-cost
1. Một chu kỳ có độ dài trung bình $2$ và tốn $15$. Theo @thm:renw-reward, chi phí là $7.5$ cho mỗi nghìn giờ, tức $7.5 \cdot 8.76 = 65.7$ mỗi năm.
2. Bóng đèn tốt hơn tốn $20 / 3 \approx 6.67$ cho mỗi nghìn giờ, tức $58.4$ mỗi năm. Nó rẻ hơn, vì nó tiết kiệm được các lần đến.
:::

::: solution exr:renw-uniform
Ở đây $\mu = 1$ và $\mathbb{P}(X > s) = 1 - \frac s2$ trên $[0, 2]$. Hàm mật độ của $R_t$ tiến tới $1 - \frac r2$ trên $[0, 2]$, với trung bình $\int_0^2 r (1 - \frac r2) \, dr = 2 - \frac43 = \frac23$. Hàm mật độ của $L_t$ tiến tới $x \cdot \frac12$ trên $[0, 2]$, với trung bình $\mathbb{E}[X^2]/\mu = \frac43$. Vậy $\mathbb{P}(L_t \le 1) \to \frac14$, dù một nửa số bóng đèn sống không quá 1. Theo @eq:renw-mean-residual, $U(t) - t \to \frac23 - 1 = -\frac13$.
:::

::: solution exr:renw-stock
Trung bình là $t / \mu = 43.8$, và độ lệch chuẩn là $\sqrt{t/4} = \sqrt{21.9} = 4.68$.

1. Ta có $\mathbb{P}(N_t \le 52) \approx \Phi\big( \frac{52.5 - 43.8}{4.68} \big) = \Phi(1.86) \approx 0.968$. Giá trị chính xác là $0.969$: theo @ex:renw-gamma, đó là xác suất để một biến Poisson có trung bình $87.6$ không vượt quá $105$.
2. Ta cần $\frac{n + 0.5 - 43.8}{4.68} \ge 2.326$, nên $n \ge 54.2$, và phân phối chuẩn đòi hỏi $55$ bóng đèn. Các xác suất chính xác là $0.988$ với $54$ bóng và $0.993$ với $55$ bóng.
:::

::: solution exr:renw-finite-zero
1. Vì $X \ge 0$ và $\mathbb{P}(X = 0) < 1$ nên $e^{-X} \le 1$, với bất đẳng thức ngặt xảy ra với xác suất dương, do đó $q < 1$. Phần còn lại của chứng minh không dùng $X > 0$.
2. Bất đẳng thức $N_0 \ge n$ có nghĩa là $S_n = 0$, tức là $X_1 = \cdots = X_n = 0$, với xác suất $r^n$. Vậy $U(0) = \sum_{n \ge 1} r^n = \frac{r}{1 - r}$.
:::

::: solution exr:renw-replace-exponential
1. Ta có $\mathbb{P}(X > c) = e^{-c/2}$ và $\mathbb{E}[\min(X, c)] = 2 (1 - e^{-c/2})$. Với $v = e^{-c/2}$, chi phí cho mỗi đơn vị thời gian là $\frac{5 - 4v}{2 (1 - v)} = 2 + \frac{1}{2 (1 - v)}$. Nó giảm khi $c$ tăng, tiến tới $\frac52$ khi $c = \infty$.
2. Với $c \le 2$ ta có $\mathbb{P}(X \le c) = \frac c2$ và $\mathbb{E}[\min(X, c)] = \int_0^c (1 - \frac s2) \, ds = c - \frac{c^2}{4}$. Chi phí cho mỗi đơn vị thời gian là $\frac{1 + 2c}{c - c^2/4}$. Đạo hàm của nó triệt tiêu khi $2 (c - \frac{c^2}{4}) = (1 + 2c)(1 - \frac c2)$, tức là $c^2 + c - 2 = 0$, nên $c = 1$. Chi phí là $\frac{3}{3/4} = 4$. Với $c = 2$ chi phí là $5$, nên kế hoạch tiết kiệm được 20 phần trăm.
:::

::: solution exr:renw-pk-wait
1. Theo định luật Little và @eq:renw-pk, $W = L / \lambda = \mathbb{E}[B] + \frac{\lambda \mathbb{E}[B^2]}{2(1 - \rho)}$. Dạng thứ hai suy ra từ $\lambda = \rho / \mathbb{E}[B]$. Thừa số $\mathbb{E}[B^2] / (2 \mathbb{E}[B])$ là thời gian còn lại trung bình của @eq:renw-mean-residual cho lần phục vụ đang diễn ra.
2. Với $B = m$ ta có $\lambda^2 \mathbb{E}[B^2] = \rho^2$. Với các lần phục vụ mũ, $\mathbb{E}[B^2] = 2 m^2$, nên $W_q$ lớn gấp đôi.
3. Lấy $\mathbb{E}[B] = 1$. Các lần phục vụ mũ cho $W_q = \frac{0.8}{0.2} = 4$. Các độ dài bằng nhau cho $2$. Các lần phục vụ ngắn đi 10 phần trăm có cường độ tải $0.72$, và $W_q = \frac{0.72}{0.28} \cdot 0.9 = 2.31$. Các độ dài bằng nhau tốt hơn một chút.
:::

::: solution exr:renw-last-first
1. Người phục vụ lấy thời gian phục vụ kế tiếp, vốn độc lập với việc chọn khách nào. Vậy ta có thể dùng cùng các lần đến và cùng dãy thời gian phục vụ cho cả hai quy tắc. Khi đó các lần rời đi xảy ra tại cùng các thời điểm, và quỹ đạo $(Q_t)$ cùng cặp $(X_1, \nu_1)$ của một chu kỳ là như nhau. Vì $V_1 = \int_0^{X_1} Q_t \, dt$ nên @thm:renw-little cho cùng một $W$.
2. Theo thứ tự đến, các khách rời đi tại $3$, $4$ và $6$, và ở lại trong $3$, $3$ và $4$. Với quy tắc mới, khách thứ ba rời đi tại $4$ và khách thứ hai tại $6$, nên họ ở lại trong $3$, $5$ và $2$. Cả hai tổng đều bằng $10$.
:::

::: solution exr:renw-on-off
1. Chiếc máy làm việc tại $t$ trong chu kỳ đầu tiên khi và chỉ khi $Y_1 > t$. Với điều kiện $X_1 = x \le t$, chiếc máy bắt đầu lại từ đầu tại $x$, nên nó làm việc tại $t$ với xác suất $p(t - x)$. Vậy $p$ thỏa @eq:renw-equation với $z(t) = \mathbb{P}(Y_1 > t)$.
2. Hàm $z$ giảm với $z(0) \le 1$, và tích phân của nó là $\mathbb{E}[Y_1] \le \mu < \infty$. Theo @lem:renw-dri-monotone và @thm:renw-key, $p(t) \to \mathbb{E}[Y_1] / \mu$.
3. Khi đó $X = 2$, một phân phối có dạng lưới. Chiếc máy làm việc trên $[0, 1)$, đứng yên trên $[1, 2)$, và cứ thế tiếp tục. Vậy $p(t)$ lần lượt bằng $1$ và $0$ và không có giới hạn. Tỉ lệ thời gian mà nó làm việc vẫn tiến tới $\frac12$ (@thm:renw-reward).
:::

::: solution exr:renw-two-state-check
1. Một chuyến đi từ $1$ gồm $1$ và sau đó, với xác suất $b$, một số $H'$ các số không, có phân phối hình học tham số $a$. Vậy $Y = 1 - \pi_1 (1 + I' H') = \pi_0 - \pi_1 I' H'$ và $s^2 = \pi_1^2 \, b (1 + \lambda) / a^2$, như trong ví dụ với $a$ và $b$ đổi chỗ cho nhau. Thời gian quay lại trung bình là $1 / \pi_1$, nên $\sigma^2 = \pi_1^3 b (1 + \lambda) / a^2$. Với $b \pi_1 = a \pi_0$ và $a = \pi_1 (1 - \lambda)$, đại lượng này bằng $\pi_0 \pi_1 \frac{1 + \lambda}{1 - \lambda}$.
2. Hàm $\bar f$ nhận giá trị $-\pi_1$ tại $0$ và $\pi_0$ tại $1$. Ta có $P \bar f(1) = (1 - b) \pi_0 - b \pi_1 = \pi_0 - b = \pi_0 \lambda$, vì $b = \pi_0 (1 - \lambda)$. Tương tự, $P \bar f(0) = -\pi_1 \lambda$. Vậy $P^k \bar f = \lambda^k \bar f$, và hiệp phương sai là $\pi(\bar f \, P^k \bar f) = \lambda^k \pi(\bar f^2) = \lambda^k \pi_0 \pi_1$. Phương sai của tổng là $\pi_0 \pi_1 \big( n + 2 \sum_{k=1}^{n-1} (n - k) \lambda^k \big)$, và $\sum_{k=1}^{n-1} (n - k) \lambda^k = \frac{n \lambda}{1 - \lambda} - \frac{\lambda (1 - \lambda^n)}{(1 - \lambda)^2}$.
3. Số hạng thứ hai là $2 \cdot 0.1602 \cdot \frac{0.3748}{0.6252^2} = 0.307$. Phương sai giảm từ $31.70$ xuống $31.39$, và độ lệch chuẩn giảm từ $5.63$ xuống $5.60$.
:::

::: solution exr:renw-clt-infinite
Xích đi từ $0$ tới mỗi trạng thái trong một bước và đi xuống lại $0$, nên nó tối giản. Thời điểm quay lại $0$ có phân phối của $X$, với trung bình hữu hạn, nên xích hồi quy dương với $\pi(0) = 1/\mu$. Với $x = 0$, tổng khối là $1 - X/\mu$, nên $s^2 = \operatorname{Var}(X) / \mu^2$ và $\sigma^2 = \operatorname{Var}(X) / \mu^3$. Chúng vô hạn khi và chỉ khi $\mathbb{E}[X^2] = \infty$. Sai khác nhiều nhất một số hạng, tổng $T_n$ bằng $N_n - n/\mu$, và $\sigma^2$ là phương sai của @cor:renw-clt-counts.
:::

::: solution exr:renw-stationary
1. Ta có $V(t) = \sum_{n \ge 0} \mathbb{P}(S'_0 + S_n \le t)$. Số hạng $n = 0$ là $G(t)$. Trong số hạng $n \ge 1$, ta lấy điều kiện theo $X_1 = x$. Nó là số hạng $n - 1$ tại $t - x$, nên tổng theo $n \ge 1$ là $\mathbb{E}[V(t - X) \mathbf{1}_{\{X \le t\}}]$. Ngoài ra $V(t) \le 1 + U(t)$, nên $V$ bị chặn địa phương.
2. Theo @prop:renw-equation, chỉ cần chứng tỏ $t / \mu$ là một nghiệm. Ta có $G(t) = \frac1\mu \int_0^t \mathbb{P}(X > s) \, ds$ và $\mathbb{E}[(t - X)^+] = \int_0^t \mathbb{P}(X \le s) \, ds$. Vậy $G(t) + \frac1\mu \mathbb{E}[(t - X)^+] = \frac1\mu \int_0^t 1 \, ds = \frac t\mu$.
3. Ta tách theo $S'_n \le t$ cuối cùng. Theo phần 2, số trung bình các $S'_n$ trong một tập Borel các thời điểm bằng độ dài của tập đó chia cho $\mu$. Vậy
$$ \begin{aligned} \mathbb{P}(R'_t > r) &= \mathbb{P}(S'_0 > t + r) + \frac1\mu \int_0^t \mathbb{P}(X > t + r - s) \, ds \\ &= \frac1\mu \int_{t + r}^\infty \mathbb{P}(X > v) \, dv + \frac1\mu \int_r^{t + r} \mathbb{P}(X > v) \, dv . \end{aligned} $$
Tổng bằng $\frac1\mu \int_r^\infty \mathbb{P}(X > v) \, dv = \mathbb{P}(S'_0 > r)$.
:::

::: solution exr:renw-blackwell-infinite
1. Cho $p_k > 0$, và giả sử $\liminf_i u_{n_i - k} < \alpha$. Chuyển sang một dãy con với $u_{n_i - k} \to \beta < \alpha$. Với mỗi $\varepsilon > 0$, mọi $u_m$ với $m$ lớn đều không vượt quá $\alpha + \varepsilon$, và các số hạng $p_j u_{n - j}$ với $j$ lớn có tổng không vượt quá $\varepsilon$. Vậy $\alpha = \lim u_{n_i} \le p_k \beta + (1 - p_k)(\alpha + \varepsilon) + \varepsilon$. Với $\varepsilon$ nhỏ, vế phải nhỏ hơn $\alpha$, mâu thuẫn. Vì $\limsup u_{n_i - k} \le \alpha$ nên giới hạn là $\alpha$.
2. Dãy dịch chuyển $n_i - k$ có cùng tính chất, nên có thể lặp lại phần 1. Vậy $u_{n_i - j} \to \alpha$ với mỗi $j$ là tổng của các số $k$ có $p_k > 0$. Các số $k$ này có ước chung lớn nhất bằng $1$, vì bước là $1$. Vậy mọi $j$ đủ lớn đều là những tổng như vậy (@lem:markov-aperiodic-power).
3. Các biến cố “$n - j$ là thời điểm đổi mới cuối cùng tới $n$”, với $j = 0, \ldots, n$, tạo thành một phân hoạch, và chúng có xác suất $u_{n-j} \, \mathbb{P}(X > j)$. Áp dụng điều này tại $n = n_i - j_0$. Với mỗi $M$, các số hạng với $j \le M$ cho $\sum_{j \le M} \mathbb{P}(X > j) \, u_{n_i - j_0 - j} \le 1$, và khi $i \to \infty$, ta được $\alpha \sum_{j \le M} \mathbb{P}(X > j) \le 1$. Tổng này tiến tới $\mu = \infty$ khi $M \to \infty$, nên $\alpha = 0$.
:::

::: solution exr:renw-uniform-split
1. Trong @eq:renw-age-z lấy $g(a, y) = 1$ nếu $a \le u y$ và $y \le x$, và bằng $0$ trong trường hợp còn lại. Điều kiện $s \le uX$ kéo theo $X > s$, nên $z(s) = \mathbb{P}(\frac su \le X \le x)$. Hàm này giảm theo $s$, và tích phân của nó là $\mathbb{E}[u X \mathbf{1}_{\{X \le x\}}]$, một số hữu hạn. Vậy @lem:renw-dri-monotone và @thm:renw-key cho giới hạn.
2. Cho $(V, L)$ có phân phối giới hạn: $V$ có phân phối đều trên $[0, 1]$ và độc lập với $L$, biến có phân phối thiên lệch theo kích thước. Giới hạn của $(A_t, R_t)$ là phân phối của $(VL, (1 - V) L)$, vì $(A_t / L_t, L_t)$ hội tụ theo phân phối. Với điều kiện $L = y$, biến cố $VL > a$, $(1 - V) L > r$ có xác suất $(y - a - r)^+ / y$. Vậy xác suất toàn phần là $\frac1\mu \mathbb{E}\big[X \cdot \frac{(X - a - r)^+}{X}\big] = \frac1\mu \int_{a + r}^\infty \mathbb{P}(X > s) \, ds$. Phân phối giới hạn không có khối lượng trên biên của biến cố, nên các xác suất hội tụ.
:::

::: solution exr:renw-blackwell-coupling
1. Các bước $X_n - X'_n$ là i.i.d. với trung bình $0$. Phân phối của chúng có hàm mật độ, nên không có nhóm rời rạc nào chứa chúng, và nhóm đóng nhỏ nhất là $\mathbb{R}$. Hai sự kiện nói rằng $D_n = S_n - S_n^\circ$ với $S_n^\circ = X'_1 + \cdots + X'_n$ đến gần mỗi số thực vô hạn lần. Lại có $S_n - S'_n = D_n - S'_0$, và $S'_0$ độc lập với $(D_n)$. Vậy $K < \infty$ hầu chắc chắn.
2. Chỉ số $K$ là một thời điểm dừng đối với các $\sigma$-đại số $\mathcal{G}_n$ sinh bởi $S'_0$ và $n$ cặp đầu tiên $(X_i, X'_i)$. Với điều kiện $\mathcal{G}_K$, các khoảng cách $X_{K+1}, X_{K+2}, \ldots$ và $X'_{K+1}, X'_{K+2}, \ldots$ đều là i.i.d. với phân phối của $X$. Vậy việc chuyển từ danh sách thứ hai sang danh sách thứ nhất sau $K$ không làm thay đổi phân phối.
3. Gọi $M = N_t + 1$ là chỉ số của lần đổi mới đầu tiên của $S$ sau $t$. Số các $n < K$ với $S_n \in J$ bằng $0$, trừ khi $M < K$, một biến cố thuộc $\mathcal{G}_M$. Với điều kiện $\mathcal{G}_M$, số trung bình mọi lần đổi mới của $S$ trong $J$ không vượt quá $1 + U(h)$. Vậy trung bình đang xét không vượt quá $(1 + U(h)) \, \mathbb{P}(K > N_t + 1)$, đại lượng này tiến tới $0$ vì $N_t \to \infty$. Chứng minh tương tự áp dụng được cho $S''$ và các chỉ số $n < K$, vì ở đó $S''_n = S'_n$.
4. Với $n \ge K$ ta có $S_n - S''_n = S_K - S'_K$, nên $|S_n - S''_n| < \varepsilon$. Vậy, sai khác các sai số tiến tới $0$, số trung bình các $S_n$ trong $(t, t + h]$ không vượt quá số trung bình các $S''_n$ trong $(t - \varepsilon, t + h + \varepsilon]$. Số sau bằng $(h + 2 \varepsilon)/\mu$, theo phần 2 và @exr:renw-stationary. Tương tự, nó không nhỏ hơn $(h - 2 \varepsilon)/\mu$, nhờ cửa sổ $(t + \varepsilon, t + h - \varepsilon]$. Vậy mọi điểm giới hạn của $U(t + h) - U(t)$ nằm trong $[\frac{h - 2 \varepsilon}{\mu}, \frac{h + 2 \varepsilon}{\mu}]$, với mỗi $\varepsilon > 0$.

Với một phân phối không có dạng lưới tổng quát, phần 1 cần cẩn thận hơn, vì $X - X'$ có thể có dạng lưới khi $X$ không có dạng lưới.
:::

::: solution exr:renw-smith
1. Các tổng trên của $|z|$ không vượt quá các tổng trên của $g$, vốn hữu hạn theo @lem:renw-dri-monotone. Cho $\varepsilon > 0$, và chọn $b$ với $\int_{b - 1}^\infty g(s) \, ds \le \varepsilon$. Với $\delta \le 1$, các khoảng bắt đầu sau $b$ đóng góp không quá $2 \delta \sum_{k \delta \ge b} g(k \delta) \le 2 \int_{b - 1}^\infty g(s) \, ds \le 2 \varepsilon$ vào tổng trong @eq:renw-dri. Các khoảng còn lại nằm trong $[0, b + 1]$. Ở đó $z$ bị chặn và liên tục tại hầu khắp mọi điểm, nên nó khả tích Riemann, và phần đóng góp của chúng tiến tới $0$ khi $\delta \to 0$.
2. Như trong @eq:renw-age-z, $\mathbb{P}(Q_t = y) = \mathbb{E}\big[\sum_{n \le N_t} z(t - S_n)\big]$ với $z(s) = \mathbb{P}(X_1 > s, \, Q_s = y)$, trong đó $Q_s$ là quỹ đạo trong chu kỳ đầu tiên. Ta có $z(s) \le g(s) = \mathbb{P}(X > s)$, và $\int_0^\infty g(s) \, ds = \mu$. Hàm $\mathbf{1}_{\{X_1 > s, \, Q_s = y\}}$ liên tục tại $s$ trừ khi quỹ đạo nhảy tại $s$ hoặc $X_1 = s$. Mỗi quỹ đạo có không quá đếm được những điểm $s$ như vậy. Vậy theo định lý Fubini, với hầu hết mọi $s$, một bước nhảy tại $s$ có xác suất $0$, và theo định lý hội tụ bị trội, $z$ liên tục tại những $s$ như vậy. Phần 1 và @thm:renw-key cho giới hạn $\frac1\mu \int_0^\infty z(s) \, ds$, chính là điều cần chứng minh.
3. Số khách trong hệ thống là một quá trình tái sinh với các chu kỳ của Mục 7.7. Một chu kỳ là tổng của một thời gian rảnh có phân phối mũ và một thời gian bận độc lập, nên phân phối của nó có hàm mật độ và không có dạng lưới. Trung bình của nó là $\mu = \frac{1}{\lambda (1 - \rho)}$, và thời gian trung bình ở trạng thái $0$ trong một chu kỳ là $\frac1\lambda$. Vậy giới hạn là $\frac{1/\lambda}{\mu} = 1 - \rho$. Các chứng minh của $\pi(0) = 1 - \rho$ và của trung bình này chỉ dùng $\mathbb{E}[B] < \infty$.
:::

::: solution exr:renw-compute
1. Chương trình cho $U(1) = 0.1956$, $U(2) = 0.6646$ và $U(10) = 4.6667$.
2. Từ hạt giống 2 cho mỗi thời điểm, các trung bình mô phỏng là $0.1951$, $0.6639$ và $4.6651$. Phương sai của $N_{10}$ gần với $\sigma^2 t / \mu^3 = \frac43 \cdot \frac{10}{8} \approx 1.7$, nên sai số chuẩn của trung bình thứ ba vào khoảng $0.0013$. Sai khác $0.0016$ có cỡ này. Hai sai số chuẩn đầu tiên vào khoảng $0.0004$ và $0.0006$, và các sai khác $0.0005$ và $0.0007$ cũng là điển hình.
3. Ta có $\mathbb{E}[X^2] = \mu^2 + \sigma^2 = 4 + \frac43 = \frac{16}{3}$, nên đường thẳng là $\frac t2 + \frac23 - 1 = \frac t2 - \frac13$. Tại $t = 10$ giá trị là $4.6667$. Sai khác so với $U(10)$ nhỏ hơn nhiều so với sai số của mô phỏng.
:::

::: solution exr:renw-lean-slln
Tính độc lập của cả họ kéo theo tính độc lập từng đôi mà định lý đòi hỏi. Với khẳng định thứ hai, ta viết $S_n = (S_n / n) \cdot n$ khi $n > 0$. Thừa số thứ nhất tiến tới $\mu > 0$ và thừa số thứ hai tiến ra vô cùng.

```lean
import Mathlib.Probability.StrongLaw
open MeasureTheory ProbabilityTheory Filter Topology

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} (X : ℕ → Ω → ℝ)
    (hint : Integrable (X 0) P) (hindep : iIndepFun X P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    ∀ᵐ ω ∂P, Tendsto (fun n : ℕ => (∑ i ∈ Finset.range n, X i ω) / n) atTop
      (𝓝 (∫ ω, X 0 ω ∂P)) :=
  strong_law_ae_real X hint (fun _ _ hij => hindep.indepFun hij) hident

example (S : ℕ → ℝ) (μ : ℝ) (hμ : 0 < μ)
    (h : Tendsto (fun n : ℕ => S n / n) atTop (𝓝 μ)) : Tendsto S atTop atTop := by
  have h2 : Tendsto (fun n : ℕ => S n / n * n) atTop atTop :=
    h.pos_mul_atTop hμ tendsto_natCast_atTop_atTop
  refine h2.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have : (n : ℝ) ≠ 0 := by positivity
  field_simp
```
:::
