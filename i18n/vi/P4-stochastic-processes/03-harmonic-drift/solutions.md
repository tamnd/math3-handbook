---
title: Lời giải
source: content/P4-stochastic-processes/03-harmonic-drift/solutions.md
source_hash: "9f3c706d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:drift-opening
1. Từ $0$, trung bình là $\rho = 0.8$. Từ $7$, trung bình là $7 - 1 + 0.8 = 6.8$.
2. Lượng công việc trung bình đến trong một đơn vị thời gian là $2\rho$ đơn vị phục vụ, nên cường độ tải là $2\rho$. Hàng chờ chỉ ổn định khi $\rho < \frac12$.
3. Bất đẳng thức chặn $X_n$ từ dưới. Với $\rho < 1$, cận này tiến đến $-\infty$, và nó không cho biết gì thêm ngoài $X_n \ge 0$.
:::

::: answer chk:drift-harmonic
1. Trung bình của $y_1 y_2$ trên bốn điểm lân cận của $x$ là $\frac14 \big( (x_1 + 1) x_2 + (x_1 - 1) x_2 + x_1 (x_2 + 1) + x_1 (x_2 - 1) \big) = x_1 x_2$. Vậy $x_1 x_2$ điều hòa. Trung bình của $y_1^2$ là $x_1^2 + \frac12$, nên $x_1^2$ không điều hòa.
2. Ở đây $r = \frac13$, nên $h(2) = \frac19$. Xác suất quay lại là $0.25 + 0.75 \cdot \frac13 = \frac12$.
3. Lấy $c = \mathbf{1}_{\{y\}}$ và $\varphi = 0$. Khi đó chi phí đếm các thời điểm $k < \tau_A$ với $X_k = y$.
:::

::: answer chk:drift-superharmonic
1. Ta có $P \min(f, g) \le Pf \le f$ và $P \min(f, g) \le Pg \le g$. Vậy $P \min(f, g) \le \min(f, g)$.
2. Hàm $(\frac23)^x$ điều hòa tại $x \ge 1$. Tại $0$, trung bình của nó sau một bước là $0.4 + 0.6 \cdot \frac23 = 0.8 \le 1$.
3. Sự hội tụ của $f(X_n)$ cần một martingale trên bị chặn dưới. Hàm $f(x) = x$ điều hòa đối với bước ngẫu nhiên đơn giản trên $\mathbb{Z}$, vốn hồi quy, và nó không phải hằng. Ở đây $f(X_n) = X_n$ không hội tụ.
:::

::: answer chk:drift-transience
1. Lấy $F = \{0\}$ và $f(x) = (\frac23)^x$. Hàm này điều hòa tại $x \ge 1$, và $f(1) = \frac23 < 1 = f(0)$.
2. Chứng minh cần một $\alpha$ với $0 < \alpha < d - 2$. Khi $d = 2$ không có số nào như vậy. Tổng trong @eq:drift-power-laplacian là $\alpha^2 |z|^{-\alpha - 2} > 0$, nên $|x|^{-\alpha}$ không siêu điều hòa ở xa.
3. Hàm hằng $f = 1$ bị chặn và siêu điều hòa đối với mọi xích, kể cả một xích hồi quy.
:::

::: answer chk:drift-recurrence
1. Độ trôi là $p_x (2x + 1) + (1 - p_x)(1 - 2x) = 1 + 2x (2 p_x - 1) = 1 + 4c$.
2. Tại $x \ge 1$, độ trôi là $\mathbb{E}[(A_1 - 1)^2] = 1$, và tại $0$ nó là $\mathbb{E}[A_1^2] = 2$. Cả hai đều dương, nên $x^2$ không giúp được gì.
3. Chứng minh giữ quỹ đạo trong $\{V \le M\}$ và cần đến việc một quỹ đạo trong tập này thăm một trạng thái nào đó vô hạn lần. Với $V = 1$, tập $\{V \le 1\}$ là $S$, và một quỹ đạo tạm thời rời khỏi mỗi tập hữu hạn.
:::

::: answer chk:drift-foster
1. Độ trôi là $p - (1 - p) = -(1 - 2p)$ tại $x \ge 1$. Với $F = \{0\}$ và $\varepsilon = 1 - 2p$ ta được $\mathbb{E}_x[\tau_0] \le x/(1 - 2p)$.
2. Độ trôi là $1 + 4c$ tại $x \ge x_0$. Nó là một hằng số âm khi $c < -\frac14$.
3. Trung bình cần $50/(1 - 0.95) = 1000$ bước.
:::

::: answer chk:drift-comparison
1. Theo @eq:drift-queue-x, $PV = V - (1 - \rho) \mathbf{1}_{\{x \ge 1\}} + \rho \mathbf{1}_{\{0\}}$. Vậy $(1 - \rho)(1 - \pi(0)) \le \rho \, \pi(0)$, tức là $\pi(0) \ge 1 - \rho$. Theo @eq:drift-queue-empty, đây là một đẳng thức.
2. Cận là $0.5 \cdot 1.5 / (2 \cdot 0.5) = 0.75$.
3. Lấy $V(x) = 0.8^{-x}$, $F = \{0\}$ và $\lambda = 0.8 \, e^{0.2} \approx 0.97712$. Khi đó $\mathbb{P}_{10}(\tau_0 \ge 301) \le 0.8^{-10} \lambda^{301} \approx 0.0088$.
:::

## Bài tập

::: solution exr:drift-two-servers
1. Trạng thái kế tiếp có trung bình $\max(x - 2, 0) + 1.5$. Độ trôi là $1.5$ tại $0$, $0.5$ tại $1$ và $-0.5$ tại $x \ge 2$.
2. Xích tối giản: khi không có ai đến, nó giảm $2$, hoặc về $0$ từ $1$ hay $2$, và từ $0$ nó đến được mọi trạng thái trong một bước. Hàm $V(x) = x$ có độ trôi $\rho - 2 < 0$ ngoài $F = \{0, 1\}$, và $PV$ hữu hạn trên $F$. Do đó @thm:drift-foster áp dụng được.
3. Theo @thm:drift-foster, ta có $\mathbb{E}_{10}[\tau_F] \le 10/0.5 = 20$. Trước $\tau_F$, hàng chờ có ít nhất $2$ khách hàng, nên $X_{\tau_F} = 10 + \sum_{i \le \tau_F} (A_i - 2)$. Đẳng thức Wald cho $\mathbb{E}_{10}[X_{\tau_F}] = 10 - \frac12 \mathbb{E}_{10}[\tau_F]$. Vậy $\mathbb{E}_{10}[\tau_F] = 2 (10 - \mathbb{E}_{10}[X_{\tau_F}])$. Vì $X_{\tau_F} \in \{0, 1\}$, giá trị này nằm giữa $18$ và $20$.
:::

::: solution exr:drift-walk-numbers
Ở đây $r = \frac37$. Theo @ex:drift-walk-minimal, bước ngẫu nhiên chạm $0$ từ $4$ với xác suất $(\frac37)^4 = \frac{81}{2401} \approx 0.0337$. Nó quay lại $0$ với xác suất $0.3 + 0.7 \cdot \frac37 = 0.6$. Theo tính Markov mạnh, số lần quay lại bằng $k$ với xác suất $0.6^k \cdot 0.4$. Trung bình của nó là $0.6/0.4 = 1.5$.
:::

::: solution exr:drift-maximum
1. Cho $f$ điều hòa, với giá trị lớn nhất $M = f(x)$. Khi đó $M = \sum_y P(x, y) f(y)$ là một trung bình của các số không vượt quá $M$. Vậy $f(y) = M$ với mỗi $y$ có $P(x, y) > 0$. Ta lặp lại điều này dọc theo các đường đi. Vì $P$ tối giản, $f = M$ trên $S$.
2. Cho $f$ siêu điều hòa, với giá trị nhỏ nhất $m = f(x)$. Khi đó $m \le Pf(x) \le f(x) = m$, nên $f(y) = m$ với mỗi $y$ có $P(x, y) > 0$, và một lần nữa $f = m$ trên $S$.
3. Trên một tập vô hạn, $f$ có thể không có giá trị lớn nhất hay nhỏ nhất. Chẳng hạn, $f(x) = x$ điều hòa đối với bước ngẫu nhiên đơn giản trên $\mathbb{Z}$.
:::

::: solution exr:drift-walk-mean
Tại $x \ge 1$, độ trôi của $x^2$ là $p(2x + 1) + (1 - p)(1 - 2x) = 1 - 2(1 - 2p) x$. Tại $0$ nó là $p$. Vậy @eq:drift-comparison đúng với $g(x) = 2(1 - 2p) x$, $s(0) = p$ và $s(x) = 1$ với $x \ge 1$. Phân phối dừng là $\pi(k) = (1 - r) r^k$ với $r = p/(1 - p)$, nên $1 - \pi(0) = r$ và
$$ \pi(s) = p (1 - r) + r = p + (1 - p) r = 2p . $$
Do đó $\sum_x x \pi(x) \le p/(1 - 2p)$. Trung bình chính xác là $r/(1 - r) = p/(1 - 2p)$, nên cận là một đẳng thức. Với $p = 0.4$, cả hai đều bằng $2$.
:::

::: solution exr:drift-uniqueness
Cho $\mathbb{P}_x(\tau_A < \infty) = 1$ với mọi $x$. Theo P3, @prop:mkv-harmonic-hitting, mỗi nghiệm có dạng $f(x) = \mathbb{E}_x[\varphi(X_{\tau_A})]$, nên có nhiều nhất một nghiệm. Hàm này là một nghiệm. Với $\varphi \ge 0$, đây là @thm:drift-minimal-solution với $c = 0$, và trong trường hợp tổng quát ta cộng một hằng số vào $\varphi$.

Ngược lại, lấy $\varphi = 1$. Các hàm $1$ và $h(x) = \mathbb{P}_x(\tau_A < \infty)$ đều bị chặn, điều hòa ngoài $A$ và bằng $1$ trên $A$. Nếu nghiệm là duy nhất thì $h = 1$.
:::

::: solution exr:drift-outward-bounded
1. Một hàm điều hòa $f$ thỏa mãn $f(x) = p_x f(x + 1) + (1 - p_x) f(x - 1)$ với $0 < p_x < 1$. Vậy $f(0)$ và $f(1)$ lần lượt xác định $f(2), f(3), \ldots$ và $f(-1), f(-2), \ldots$. Vì $h(0) = \frac12$ và $h(1) = \frac23$ khác nhau, có $\alpha$ và $\beta$ với $\alpha + \beta h(0) = f(0)$ và $\alpha + \beta h(1) = f(1)$. Hàm $\alpha + \beta h$ điều hòa và có cùng hai giá trị đó, nên nó bằng $f$.
2. Xác suất đó là $h(-3) = \frac12 (\frac23)^3 = \frac{4}{27} \approx 0.148$.
3. Tính chất Liouville nói về các hàm bị chặn, còn $(\frac23)^x$ không bị chặn khi $x \to -\infty$. Hàm này một lần nữa cho thấy bước ngẫu nhiên là tạm thời, theo @thm:drift-recurrence-superharmonic.
:::

::: solution exr:drift-least
1. Hàm $V(x) = \mathbb{E}_x[\tau_F]$ thỏa mãn $V = 1 + PV$ ngoài $F$, theo @eq:drift-system với $c = 1$ và $\varphi = 0$. Nếu $w \ge 0$ và $Pw \le w - 1$ ngoài $F$ thì $w \ge 0$ trên $F$ và $w \ge 1 + Pw$ ngoài $F$, nên $w \ge V$ theo @thm:drift-minimal-solution.
2. Hàm $5x$ có độ trôi $5 (0.4 - 0.6) = -1$ tại mỗi $x \ge 1$. Hiệu của hai nghiệm điều hòa tại mỗi $x \ge 1$. Vậy theo @ex:drift-walk-minimal, các nghiệm là $V(x) = 5x + \alpha + \beta (\frac32)^x$. Khi $x \to \infty$ ta cần $\beta \ge 0$, và tại $0$ ta cần $\alpha + \beta \ge 0$. Dưới hai điều kiện này, $V(x) = 5x + (\alpha + \beta) + \beta \big( (\frac32)^x - 1 \big) \ge 5x$. Vậy nghiệm nhỏ nhất là $5x = \mathbb{E}_x[\tau_0]$, với $\alpha = \beta = 0$.
:::

::: solution exr:drift-general-arrivals
1. Chứng minh của @cor:drift-queue cho $\rho < 1$ chỉ dùng trung bình của $A_1$, nên xích hồi quy dương và $\pi(0) = 1 - \rho$. Với $V(x) = x^2$, độ trôi tại $x \ge 1$ là $-2(1 - \rho) x + \mathbb{E}[(A_1 - 1)^2] = -2(1 - \rho) x + \sigma^2 + (1 - \rho)^2$, và tại $0$ nó là $\sigma^2 + \rho^2$. Với $g(x) = 2(1 - \rho) x$, @thm:drift-comparison cho
$$ 2 (1 - \rho) \sum_x x \pi(x) \le (1 - \rho)(\sigma^2 + \rho^2) + \rho \big( \sigma^2 + (1 - \rho)^2 \big) = \sigma^2 + \rho (1 - \rho) . $$
2. Với $x \ge 1$, độ trôi của $x^3$ là $-3 (1 - \rho) x^2 + 3 x \, \mathbb{E}[(A_1 - 1)^2] + \mathbb{E}[(A_1 - 1)^3]$. Với mọi $x$ đủ lớn, biểu thức này không vượt quá $-(1 - \rho) x^2$. Vậy @eq:drift-comparison đúng với $g(x) = (1 - \rho) x^2$ và một hàm $s$ bị chặn và bằng $0$ khi $x$ lớn. Do đó $\pi(x^2) < \infty$. Vậy $V(x) = x^2$ là $\pi$-khả tích, và ta có thể lấy tổng đẳng thức $PV = V - g + s$ của phần 1 theo $\pi$ rồi giản ước $\pi(PV) = \pi(V)$. Điều này cho $\pi(g) = \pi(s)$.
3. Ở đây $\rho = 0.8$ và $\sigma^2 = 1.6 - 0.64 = 0.96$. Độ dài trung bình của hàng chờ là $0.4 + 0.96/0.4 = 2.8$. Với số khách đến có phân phối Poisson, $\sigma^2 = 0.8$, và trung bình là $2.4$. Khách đến theo cặp biến động nhiều hơn, và hàng chờ dài hơn ở cùng một cường độ tải.
:::

::: solution exr:drift-tail
Với $x \ge 1$ ta có $PV(x) = \lambda V(x)$ với $\lambda = \rho \, e^{1 - \rho}$. Tại $0$, $PV(0) = \mathbb{E}[\rho^{-A_1}] = e^{1 - \rho}$. Vậy $PV = \lambda V + b \mathbf{1}_{\{0\}}$ với $b = (1 - \rho) e^{1 - \rho}$. Áp dụng @thm:drift-comparison với $g = (1 - \lambda) V$, ta được $(1 - \lambda) \pi(V) \le b \, \pi(0) = b (1 - \rho)$, chính là điều cần chứng minh. Vì $V(x) \ge \rho^{-k}$ với $x \ge k$, ta có $\pi(\{k, k + 1, \ldots\}) \le \rho^k \pi(V)$. Với $\rho = 0.8$, cận cho $\pi(V)$ xấp xỉ $2.1355$, và $2.1355 \cdot 0.8^{20} \approx 0.0246$.
:::

::: solution exr:drift-plane
Đặt $g(z) = (\log |z|)^{1/2}$ với $|z| > 1$, và viết $L = \log |z|$. Với một hàm $\phi(\log |z|)$ trên mặt phẳng, toán tử Laplace cho $\phi''(\log |z|)/|z|^2$. Với $\phi(u) = u^{1/2}$, kết quả là $-\frac14 L^{-3/2} |z|^{-2}$. Một đạo hàm riêng cấp ba của $g$ là một tổng các số hạng $\phi^{(k)}(L) q(z)$ với $k = 1, 2, 3$, trong đó $q$ thuần nhất bậc $-3$. Các đạo hàm $\phi^{(k)}$ bị chặn trên $[\log 2, \infty)$. Vậy các đạo hàm cấp ba không vượt quá $C |z|^{-3}$ khi $|z| \ge 2$. Như trong chứng minh của @prop:drift-zd, với $|x| \ge 4$,
$$ PV(x) - V(x) = \frac14 \Big( -\frac{1}{4 |x|^2 (\log |x|)^{3/2}} + O(|x|^{-3}) \Big) . $$
Vì $(\log |x|)^{3/2}/|x| \to 0$, biểu thức này âm với mọi $|x|$ đủ lớn. Hàm $V$ không âm và tiến ra vô cùng trên $\mathbb{Z}^2$. Vậy bước ngẫu nhiên hồi quy theo @prop:drift-recurrence-criterion.

Hàm $\log |z|$ điều hòa, nên số hạng chính của nó bằng $0$, và dấu của độ trôi phụ thuộc vào sai số. Đây chính là khó khăn của @pit:drift-critical-power.
:::

::: solution exr:drift-green
1. Theo tính Markov mạnh tại $\tau_y$, $G(x, y) = \mathbb{P}_x(\tau_y < \infty) \, G(y, y) \le G(y, y)$, và đại lượng này hữu hạn vì $y$ tạm thời (P1, @thm:recurrence-criterion). Ngoài ra $\sum_z P(x, z) G(z, y) = \sum_{n \ge 0} P^{n+1}(x, y) = G(x, y) - \mathbf{1}_{\{x = y\}}$. Vậy $G(\cdot, y)$ điều hòa ngoài $y$, và tại $y$ độ trôi của nó là $-1$. Một hàm hằng có độ trôi $0$, nên $G(\cdot, y)$ không phải hằng.
2. Nếu $P$ hồi quy và $f$ siêu điều hòa với $|f| \le M$ thì $f + M \ge 0$ là hằng theo @thm:drift-recurrence-superharmonic. Nếu $P$ tạm thời, phần 1 cho một hàm siêu điều hòa bị chặn không phải hằng. Với các hàm điều hòa, chiều đảo sai: bước ngẫu nhiên thứ nhất của @ex:drift-outward là tạm thời, và các hàm điều hòa bị chặn của nó đều là hằng.
3. Với $x \le 0$, bước ngẫu nhiên chạm $0$ hầu chắc chắn. Với $x > 0$, nó chạm $0$ với xác suất $(\frac23)^x$. Từ $0$ nó quay lại với xác suất $0.6 \cdot \frac23 + 0.4 = 0.8$, nên $G(0, 0) = 1/0.2 = 5$. Do đó $G(x, 0) = 5$ với $x \le 0$ và $G(x, 0) = 5 (\frac23)^x$ với $x > 0$. Tại $0$, độ trôi là $0.6 \cdot \frac{10}{3} + 0.4 \cdot 5 - 5 = -1$.
:::

::: solution exr:drift-finite-range
Cho $|\xi_1| \le K$, cho $0 < \alpha < d - 2$ và $g(z) = |z|^{-\alpha}$. Đặt $f = g$ trên $\mathbb{Z}^d \setminus \{0\}$ và $f(0) = 1$. Với $|x| \ge 2K$, đoạn thẳng từ $x$ đến $x + \xi_1$ nằm trong $\{|z| \ge |x|/2\}$, nơi các đạo hàm cấp ba của $g$ không vượt quá $C' |x|^{-\alpha - 3}$. Công thức Taylor tại $x$ cho
$$ \mathbb{E}[g(x + \xi_1)] - g(x) = \sum_i \partial_i g(x) \, \mathbb{E}[\xi_{1,i}] + \frac12 \sum_{i,j} \partial_i \partial_j g(x) \, \mathbb{E}[\xi_{1,i} \xi_{1,j}] + O(|x|^{-\alpha - 3}) . $$
Tổng thứ nhất bằng $0$, và tổng thứ hai bằng $\sigma^2$ nhân với toán tử Laplace. Theo @eq:drift-power-laplacian, vế phải là $\frac{\sigma^2}{2} \alpha (\alpha + 2 - d) |x|^{-\alpha - 2} + O(|x|^{-\alpha - 3})$, và nó âm khi $|x| \ge R$. Vì $f(x) \to 0$, @prop:drift-transience-criterion với $F = \{|x| < R\}$ cho thấy bước ngẫu nhiên là tạm thời.
:::

::: solution exr:drift-reducible
1. Các Bước 1 và 2 của chứng minh @thm:drift-foster không dùng tính tối giản. Vậy xích chạm $F$ từ mọi điểm xuất phát và quay lại tập này mãi mãi, nên xích $Y$ trên tập hữu hạn $F$ được xác định. Một xích hữu hạn có một lớp đóng $D \subseteq F$. Cho $a \in D$. Xích $Y$ trên $D$ hữu hạn và tối giản, nên $\mathbb{E}_a[\kappa] < \infty$, và @eq:drift-foster-return cho $\mathbb{E}_a[\tau_a^+] < \infty$. Vậy $a$ hồi quy dương đối với $X$. Lớp của nó là đóng theo @prop:cmc-recurrent-closed, và mọi trạng thái của lớp đó đều hồi quy dương theo @thm:cmc-positive-recurrence, áp dụng cho xích trên lớp này.
2. Cho $C$ là một lớp đóng. Xích xuất phát từ một trạng thái của $C$ ở lại trong $C$ và chạm $F$, nên $C$ giao với $F$. Các lớp khác nhau thì rời nhau, nên có nhiều nhất $|F|$ lớp đóng. Trên $C$, xích tối giản, và nó thỏa mãn @eq:drift-foster với $F \cap C$ thay cho $F$. Vậy $C$ hồi quy dương theo @thm:drift-foster.
3. Từ mọi điểm xuất phát, xích chạm $F$. Xích hữu hạn $Y$ hầu chắc chắn đi vào một trong các lớp đóng của nó. Theo phần 1, các trạng thái của lớp này nằm trong các lớp đóng của $X$.
:::

::: solution exr:drift-log-correction
Đặt $V(x) = (\log x)^\beta$ với $x \ge 2$, trong đó $\beta \ne 0$, và viết $L = \log x$. Độ trôi là $\frac12 (V(x + 1) + V(x - 1) - 2V(x)) + (p_x - \frac12)(V(x + 1) - V(x - 1))$. Các đạo hàm cấp $3$ và cấp $4$ của $V$ là $O(x^{-3} L^{\beta - 1})$ và $O(x^{-4} L^{\beta - 1})$. Vậy độ trôi là
$$ \tfrac12 V''(x) + \Big( \frac{1}{2x} + \frac{2c}{xL} \Big) V'(x) + O(x^{-4} L^{\beta - 1}) . $$
Với $V' = \beta L^{\beta - 1}/x$ và $V'' = \beta (\beta - 1) L^{\beta - 2}/x^2 - \beta L^{\beta - 1}/x^2$, các số hạng chứa $L^{\beta - 1}$ triệt tiêu nhau, và độ trôi là
$$ \frac{\beta L^{\beta - 2}}{x^2} \Big( \frac{\beta - 1}{2} + 2c + O(x^{-2} L) \Big) . $$
Cho $c < \frac14$, và lấy $0 < \beta < 1 - 4c$. Biểu thức trong ngoặc tiến đến một số âm, nên độ trôi âm khi $x$ lớn. Hàm $V$, với các giá trị $V(0), V(1) \ge 0$ bất kỳ, tiến ra vô cùng, và xích hồi quy theo @prop:drift-recurrence-criterion.

Cho $c > \frac14$, và lấy $1 - 4c < \beta < 0$. Biểu thức trong ngoặc tiến đến một số dương, và $\beta < 0$, nên độ trôi âm khi $x$ lớn. Lúc này $V$ bị chặn và giảm về $0$. Với $V(0) = V(1) = 1$ và $F = \{0, \ldots, R - 1\}$ với một $R$ lớn, @prop:drift-transience-criterion cho thấy xích là tạm thời.
:::

::: solution exr:drift-foster-queue
1. Vì $a_0 > 0$, từ mỗi $x \ge 1$ xích bước xuống $1$ với một xác suất dương, nên nó đến được $0$ từ mọi nơi. Vì $a_0 + a_1 < 1$, có một $k \ge 2$ với $a_k > 0$, và từ $x \ge 1$ xích đi lên $k - 1 \ge 1$ với một xác suất dương, còn từ $0$ nó đi đến $k$. Vậy từ $0$ nó đến được các trạng thái lớn tùy ý, và bằng các bước đi xuống, đến được mọi trạng thái. Xích là tối giản. Chứng minh của @cor:drift-queue chỉ dùng trung bình của $A_1$, nên nó áp dụng được.
2. Hàm $a(s) - s$ lồi trên $[0, 1]$, có giá trị $0$ tại $1$ và có đạo hàm trái $\rho - 1 < 0$ tại đó. Một hàm lồi nằm phía trên tiếp tuyến của nó, nên $a(s) - s \ge (1 - \rho)(1 - s) > 0$ với $s < 1$. Đặt $\Pi(s) = \sum_x \pi(x) s^x$, và cho $X_0$ có phân phối $\pi$. Khi đó $X_1 = \max(X_0 - 1, 0) + A_1$ cũng có phân phối $\pi$, và $A_1$ độc lập với $X_0$. Vậy với $0 < s < 1$
$$ \Pi(s) = a(s) \Big( \pi(0) + \frac{\Pi(s) - \pi(0)}{s} \Big) , \qquad \Pi(s) \, (a(s) - s) = \pi(0) \, (1 - s) \, a(s) . $$
Theo @eq:drift-queue-empty, $\pi(0) = 1 - \rho$. Tại $s = 0$, công thức trở thành $\pi(0) = 1 - \rho$. Để kiểm tra, $(1 - s)/(a(s) - s) \to 1/(1 - \rho)$ khi $s \to 1$, nên $\Pi(1) = 1$.
3. Xác suất $\pi(1)$ là đạo hàm của @eq:drift-generating tại $0$. Đạo hàm lôgarit của biểu thức đó tại $0$ là $-1 + \frac{a_1}{a_0} - \frac{a_1 - 1}{a_0} = \frac{1}{a_0} - 1$. Vậy $\pi(1) = (1 - \rho) \big( \frac{1}{a_0} - 1 \big)$, và với phân phối Poisson giá trị này là $(1 - \rho)(e^\rho - 1)$. Với $\rho = 0.8$, nó xấp xỉ $0.2451$.
:::

::: solution exr:drift-general-state
1. Ta có $\mathbb{E}[1 + (ax + \xi_1)^2] = 2 + a^2 x^2 = a^2 (1 + x^2) + 2 - a^2$.
2. Đặt $b = 2 - a^2$. Trên $C$, phần 1 cho giá trị không vượt quá $\lambda V(x) + b$. Ngoài $C$ ta có $b < (\lambda - a^2) V(x)$, nên $a^2 V(x) + b < \lambda V(x)$. Chứng minh của @eq:drift-exponential-moment chỉ dùng tính Markov và $V \ge 1$, không dùng việc $S$ đếm được, nên nó cho khẳng định thứ hai.
3. Tập $C$ là một khoảng $[-R, R]$. Với $|x| \le R$, hàm mật độ của $X_1$ tại $y$ là $\varphi(y - ax) \ge \varphi(|y| + |a| R)$, trong đó $\varphi$ là hàm mật độ chuẩn tắc, hàm này giảm theo giá trị tuyệt đối. Đặt $\delta = \int \varphi(|y| + |a| R) \, dy > 0$, và cho $\nu$ có hàm mật độ $\varphi(|y| + |a| R)/\delta$.
4. Nếu $X_0$ có phân phối $\pi$ thì $a X_0 + \xi_1$ có phân phối chuẩn với trung bình $0$ và phương sai $a^2/(1 - a^2) + 1 = 1/(1 - a^2)$. Từ $x$, phân phối của $X_n$ là phân phối chuẩn với trung bình $a^n x$ và phương sai $1 + a^2 + \cdots + a^{2(n - 1)} = (1 - a^{2n})/(1 - a^2)$. Các đại lượng này tiến đến $0$ và $1/(1 - a^2)$, nên các phân phối hội tụ yếu về $\pi$. Ở đây $\int V \, d\pi = 1 + 1/(1 - a^2) = (2 - a^2)/(1 - a^2)$. Giá trị này nhỏ hơn $(2 - a^2)/(1 - \lambda)$ với mỗi $\lambda > a^2$, và cận tiến đến nó khi $\lambda \to a^2$.
:::

::: solution exr:drift-compute
1. Trung bình chính xác là $50/0.05 = 1000$. Với $10^4$ lần chạy và hạt giống $3$ của phép kiểm thử, trung bình là $1009.0$, với sai số chuẩn $6.4$.
2. Đặt $M_n = \sum_{i \le n} (A_i - \rho)$, một martingale với $\mathbb{E}[M_{n \wedge \tau_0}^2] = \rho \, \mathbb{E}_x[n \wedge \tau_0] \le \rho \, \mathbb{E}_x[\tau_0] < \infty$. Vậy $M_{n \wedge \tau_0}$ bị chặn trong $L^2$ và hội tụ trong $L^2$ về $M_{\tau_0}$ (P3, @exr:mconv-l2-cauchy), và $\mathbb{E}_x[M_{\tau_0}^2] = \rho x/(1 - \rho)$. Vì $0 = x + \sum_{i \le \tau_0} (A_i - 1)$, ta có $M_{\tau_0} = (1 - \rho) \tau_0 - x = (1 - \rho) (\tau_0 - \mathbb{E}_x[\tau_0])$. Vậy $(1 - \rho)^2$ nhân với phương sai của $\tau_0$ bằng $\rho x/(1 - \rho)$. Với $\rho = 0.95$ và $x = 50$, phương sai là $380\,000$, và độ lệch chuẩn xấp xỉ $616$. Sai số chuẩn của trung bình của $10^4$ lần chạy xấp xỉ $6.2$. Độ chênh lệch $9.0$ vào khoảng $1.5$ sai số chuẩn, và đó là điều điển hình.
3. Ta cần $616^2 \approx 3.8 \cdot 10^5$ lần chạy.
:::

::: solution exr:drift-lean-supermartingale
Quá trình $-f$ là một martingale dưới. Với các $f_n$ không âm, chuẩn $L^1$ là tích phân, và tích phân này không vượt quá $\int f_0$ theo tính chất martingale trên trên toàn không gian. Vậy `Submartingale.exists_ae_tendsto_of_bdd` áp dụng được cho $-f$, và ta đổi dấu giới hạn.

```lean
import Mathlib.Probability.Martingale.Convergence
open MeasureTheory Filter Topology

example {Ω : Type*} {m0 : MeasurableSpace Ω} {μ : Measure Ω} [IsFiniteMeasure μ]
    {ℱ : Filtration ℕ m0} {f : ℕ → Ω → ℝ} (hf : Supermartingale f ℱ μ)
    (h0 : ∀ n ω, 0 ≤ f n ω) :
    ∀ᵐ ω ∂μ, ∃ c, Tendsto (fun n => f n ω) atTop (𝓝 c) := by
  have hb : ∀ n, eLpNorm ((-f) n) 1 μ ≤ ENNReal.ofReal (∫ ω, f 0 ω ∂μ) := by
    intro n
    have hm : ∫ ω, f n ω ∂μ ≤ ∫ ω, f 0 ω ∂μ := by
      simpa using hf.setIntegral_le (Nat.zero_le n) MeasurableSet.univ
    rw [Pi.neg_apply, eLpNorm_neg,
      eLpNorm_one_eq_lintegral_eNorm (hf.integrable n).aestronglyMeasurable,
      ← ofReal_integral_norm_eq_lintegral_eNorm (hf.integrable n)]
    simp only [Real.norm_of_nonneg (h0 n _)]
    exact ENNReal.ofReal_le_ofReal hm
  have hs := (iSup_le hb).trans_lt ENNReal.ofReal_lt_top
  filter_upwards [hf.neg.exists_ae_tendsto_of_bdd hs] with ω ⟨c, hc⟩
  exact ⟨-c, by simpa using hc.neg⟩
```
:::
