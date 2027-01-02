---
title: "Lời giải"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/solutions.md
source_hash: "3e8c7080"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:drmc-opening

1. Thứ nhất, việc chia ô làm mất thông tin: khoảng cách theo ô không vượt quá $d_{TV}(P^n(x_0, \cdot), \pi)$, nên thống kê này bị chệch xuống. Thứ hai, $\hat p_j$ là ngẫu nhiên, và $\mathbb{E}|\hat p_j - \frac{1}{20}| \ge |\mathbb{E}\hat p_j - \frac{1}{20}|$, nên nhiễu làm nó chệch lên. Đây là mức sàn $0.0173$ của bài.
2. $\pi(|x| > 403) = (2/\pi)\arctan(1/403) = 0.0016$, và $\hat d_{400} = 0.032$. Cận của bài có bậc độ lớn đúng nhưng nhỏ hơn: nó chỉ đếm khối lượng mà các xích chưa thể tới được.
3. Một ô có $\hat p_j = 1$ và $19$ ô còn lại có $\hat p_j = 0$. Vậy $\hat d_0 = \frac12 \bigl( (1 - \frac{1}{20}) + 19 \cdot \frac{1}{20} \bigr) = \frac12 (0.95 + 0.95) = 0.95$.
:::

::: answer chk:drmc-drift

1. $\pi(V) = 1 + \mathbb{E}Z^2 = 2$, và $K/(1 - \gamma) = 2(1 - \rho^2)/(1 - \rho^2) = 2$. Cận $\pi(V) \le K/(1 - \gamma)$ của @prop:drmc-invariant-exists xảy ra dấu bằng, vì điều kiện trôi xảy ra dấu bằng.
2. $d_\beta(1, 2) = 2 + 0 + 3 = 5$, và $[\varphi]_\beta = |\varphi(2) - \varphi(1)|/d_\beta(1, 2) = 1/5$.
3. Chứng minh thay $\varphi$ bằng $\varphi + c$, và $\mu_1(c) - \mu_2(c) = c(\mu_1(E) - \mu_2(E))$ bằng $0$ chỉ khi hai khối lượng bằng nhau. Với các độ đo có khối lượng khác nhau, các hằng $\varphi = c$ có $[\varphi]_\beta = 0$, nên cận trên đúng trong Phần 3 là vô hạn.
:::

::: answer chk:drmc-harris

1. $\gamma_0 = \frac12 + \frac{2}{8} = \frac34$ và $\beta = \varepsilon_0/K = \frac14$. Khi đó $1 - \varepsilon + \varepsilon_0 = \frac34$ và $(2 + \beta\gamma_0 R)/(2 + \beta R) = (2 + \frac32)/(2 + 2) = \frac78$, nên $\bar\alpha = \frac78$.
2. Chỉ trong các hằng số: nó cho $2K/R < 1 - \gamma$, nên $\gamma_0 < 1$ và cận $f(R) < 1$ trong Trường hợp A. Trường hợp B chỉ dùng $x, y \in C$.
3. Bước chứng minh tính duy nhất áp dụng phép co cho $\pi$ và $\pi'$, và việc này cần cả hai thuộc $\mathcal{P}_V$. Khi đó $\rho_\beta(\pi, \pi')$ hữu hạn, và $\rho \le \bar\alpha\rho$ buộc $\rho = 0$. Với $\rho = \infty$ bất đẳng thức không nói gì.
:::

::: answer chk:drmc-countable

1. $\lambda = 2\sqrt{0.3 \cdot 0.7} = 2\sqrt{0.21} = 0.9165$. Với $z^2 = q/p = 7/3$, ta có $V(4) = z^4 = 49/9 = 5.44 \le 6.79$, và $V(5) = z^5 = 5.44 \cdot 1.5275 = 8.32 > 6.79$.
2. Số $N = N_0 + \max_{z \in F} k_z$ và giá trị nhỏ nhất $\theta$ của $P^n(z, y_0)$ trên $z \in F$ và $N \le n \le N + k$ được lấy trên $F$. Với một $F$ vô hạn, $N$ có thể vô hạn và $\theta$ có thể bằng $0$.
3. Cho $\pi$ là một xác suất bất biến với $p = q = 1/2$. Phương trình tại $0$ là $\pi(0) = q\pi(0) + q\pi(1)$, nên $p\pi(0) = q\pi(1)$. Khi đó phương trình tại $x \ge 1$ cho $p\pi(x) = q\pi(x + 1)$ bằng quy nạp, nên $\pi$ là hằng, và không hằng nào có khối lượng $1$. Vậy bước ngẫu nhiên không hồi quy dương. Một độ trôi hình học về phía một tập hữu hạn với $V \ge 1$ sẽ làm cho nó hồi quy dương theo @prop:drmc-countable-geometric.
:::

::: answer chk:drmc-mh-geometric

1. Với $g = \frac12$ trên $[-1, 1]$ và $s = a/2$, $r(\frac12) = 1 - \frac12 \int_0^1 (1 - e^{-z/2})^2 \, dz = 1 - \frac12 (-2 + 4e^{-1/2} - e^{-1}) = 2 - 2e^{-1/2} + \frac12 e^{-1} = 0.970878$.
2. Một bước từ $x$ rơi vào $[x - b, x + b]$. Với $x \ge x_0 + b$, khoảng này nằm trong $[x_0, \infty)$, nơi @eq:drmc-exp-tails đúng. Vậy mỗi bước di chuyển vào trong đều được chấp nhận, mỗi bước di chuyển ra ngoài một đoạn $z$ được chấp nhận với xác suất không vượt quá $e^{-az}$, và $V(x \pm z) = e^{s(x \pm z)}$. Với $x_0 \le x < x_0 + b$, một bước vào trong có thể rời khỏi miền của điều kiện đuôi.
3. Cận là $2^{-n}$, và $2^{-n} < 10^{-6}$ khi và chỉ khi $n \ge 20$, vì $2^{20} = 1048576$.
:::

::: answer chk:drmc-poisson

1. $Pg(x) = (\rho^2 x^2 + s^2 - 1)/(1 - \rho^2) = \rho^2 (x^2 - 1)/(1 - \rho^2)$, nên $g - Pg = x^2 - 1 = f - \pi(f)$.
2. Phần 4 lấy tích phân của $g^2$ và $\bar f g$ theo $\pi$. Các hàm này bị chặn bởi một bội của $1 + V^{2\theta}$, và $\pi(V) < \infty$ chỉ kiểm soát được điều này khi $2\theta \le 1$.
3. Chứng minh áp dụng @cor:drmc-m-step cho $W = V^\theta$, và việc này cần tập mức $\{W \le R_W\} = \{V \le R_W^{1/\theta}\}$ là nhỏ. Độ cao $R_W^{1/\theta}$ phụ thuộc vào $\theta$, $\gamma$ và $K$, nên một tập mức nhỏ cố định là không đủ.
:::

::: answer chk:drmc-martingale-clt

1. Có. $\mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}] = \varepsilon_{k-1} \mathbb{E}\varepsilon_k = 0$, và $v_k = \varepsilon_{k-1}^2 \mathbb{E}\varepsilon_k^2 = 1$. Vậy định lý áp dụng được với $\sigma^2 = 1$, mặc dù các $\xi_k$ không độc lập.
2. Hàm chỉ thị phải là $\mathcal{F}_{k-1}$-đo được, để phần 4 của @thm:cexp-properties đưa nó ra ngoài và $\tilde X_k$ vẫn là một hiệu martingale. $V_k$ là $\mathcal{F}_{k-1}$-đo được, nhưng $V_{k+1}$ và $S_k$ chỉ là $\mathcal{F}_k$-đo được.
3. $h(1) = e(1 - 1) - 1 = -1$, nên $|h(1)| = 1 \le e/2 = 1.359$.
:::

::: answer chk:drmc-chain-clt

1. $\sigma^2_\infty = (1 + \rho)/(1 - \rho) = 0.5/1.5 = 1/3$. Các tương quan âm làm cho trung bình chính xác hơn một trung bình của các mẫu độc lập.
2. Hiệu $\xi_k$ ghép $g(X_k)$ với $Pg(X_{k-1})$. Tổng của $g(X_k) - Pg(X_k)$ với $0 \le k \le n - 1$ chứa $Pg(X_{n-1})$, và số hạng này ghép với $g(X_n)$ trong $\xi_n$. Vậy $g(X_n)$ được cộng vào rồi trừ đi, và nó ở lại trong số hạng biên.
3. Mọi bước đều dùng $\mathbb{E}_\mu V(X_k) \le B$. Không có điều này, $g(X_k)$ không nhất thiết khả tích, nên Bước 1 hỏng trước tiên; các cận của Bước 2 đến Bước 4 cũng hỏng. Bản thân định lý vẫn có thể đúng, nhưng chứng minh này không chỉ ra được điều đó.
:::

::: answer chk:drmc-batch-means

1. $\gamma_k = 0.5^k$, nên $\sigma^2_\infty = 1.5/0.5 = 3$, $\Gamma = -2 \cdot 0.5/0.25 = -4$, và cỡ mẫu hiệu dụng là $10^4/3 = 3333$.
2. Phương sai của $\sqrt b \, \bar Y_j$ là $\gamma_0 + 2\sum_{k < b} (1 - k/b)\gamma_k$. Với các $\gamma_k$ dương, số này nhỏ hơn $\sigma^2_\infty$, vì các trọng số $1 - k/b$ nhỏ hơn $1$ và các số hạng với $k \ge b$ bị thiếu.
3. Số hạng thứ hai chỉ giảm nếu $\alpha^{-(1-r)} A^r < 1$. Ở đây $\alpha^{-1} < 1$ nhưng $A > 1$, nên điều này cần $r < \log\alpha / \log(\alpha A)$. Một $r$ lớn hơn có lợi cho số hạng thứ nhất, nên $r$ là một sự dung hòa.
:::

## Bài tập

::: solution exr:drmc-ar1-quartic
Với $\mathbb{E}Z^2 = 1$, $\mathbb{E}Z^4 = 3$ và các mômen bậc lẻ bằng $0$,
$$ PV(x) = 1 + \mathbb{E}(\rho x + sZ)^4 = 1 + \rho^4 x^4 + 6\rho^2 s^2 x^2 + 3s^4 . $$
Với $A > 0$, $Cx^2 \le Ax^4 + C^2/(4A)$. Với $C = 6\rho^2 s^2$ và $A = (1 - \rho^4)/2$, điều này cho $6\rho^2 s^2 x^2 \le \frac{1 - \rho^4}{2} x^4 + \frac{18\rho^4 s^4}{1 - \rho^4}$. Vậy $PV(x) \le \gamma x^4 + K \le \gamma V(x) + K$ với $\gamma$ và $K$ đã nêu.
:::

::: solution exr:drmc-ar1-square
Viết $X_k = \rho^k X_0 + N_k$, trong đó $N_k$ có phân phối $\mathcal{N}(0, 1 - \rho^{2k})$ và độc lập với $X_0$. Khi đó $X_k^2 = \rho^{2k} X_0^2 + 2\rho^k X_0 N_k + N_k^2$, và
$$ \operatorname{Cov}(X_0^2, X_k^2) = \rho^{2k} \operatorname{Var}(X_0^2) + 2\rho^k \mathbb{E}[X_0^3] \mathbb{E}[N_k] = 2\rho^{2k} . $$
Vậy $\sigma^2_\infty(f) = 2 + 4\sum_{k \ge 1} \rho^{2k} = 2(1 + \rho^2)/(1 - \rho^2)$. Để kiểm tra, $Pg = \rho^2 g$, nên $g^2 - (Pg)^2 = (1 - \rho^4) g^2$ và $\pi(g^2) = \pi((x^2 - 1)^2)/(1 - \rho^2)^2 = 2/(1 - \rho^2)^2$. Tích của chúng là $2(1 + \rho^2)/(1 - \rho^2)$.
:::

::: solution exr:drmc-independence-normal
$w(x) = \dfrac{(2\pi)^{-1/2} e^{-x^2/2}}{(4\pi)^{-1/2} e^{-x^2/4}} = \sqrt2 \, e^{-x^2/4}$, nên $M = \sqrt2$ tại $x = 0$, và $d_{TV}(\mu P^n, \pi) \le (1 - 1/\sqrt2)^n = 0.2929^n$. Với $q = \mathcal{N}(0, 1/2)$, hàm $w(x) = 2^{-1/2} e^{x^2/2}$ không bị chặn. Khi đó $q/\pi$ có cận dưới cốt yếu bằng $0$, và xích thậm chí không ergodic hình học [@mengersentweedie1996, Theorem 2.1].
:::

::: solution exr:drmc-jensen
(a) Với $u + v > 0$, đặt $t = u/(u + v) \in [0, 1]$. Khi đó $t^\theta + (1 - t)^\theta \ge t + (1 - t) = 1$, và nhân với $(u + v)^\theta$ ta được khẳng định. (b) Ánh xạ $y \mapsto y^\theta$ lõm trên $[0, \infty)$, và bất đẳng thức Jensen cho xác suất $P(x, \cdot)$ cho $PV^\theta(x) \le (PV(x))^\theta$. Khi đó $(PV)^\theta \le (\gamma V + K)^\theta \le \gamma^\theta V^\theta + K^\theta$ theo (a). (c) $PV^{1/2}(0) = \mathbb{E}(1 + s^2 Z^2)^{1/2}$ và $(PV(0))^{1/2} = (1 + s^2)^{1/2}$. Bất đẳng thức Jensen là ngặt, vì hàm căn bậc hai lõm ngặt và $1 + s^2 Z^2$ không là hằng với $s > 0$.
:::

::: solution exr:drmc-doeblin-case
(a) $PV = 1 = \gamma + (1 - \gamma)$. Ngoài ra $\|\varphi\|_\beta = \sup|\varphi|/(1 + \beta)$, nên $\rho_\beta$ bằng $(1 + \beta)$ lần cận trên đúng của $|\mu_1(\psi) - \mu_2(\psi)|$ trên các $|\psi| \le 1$, và cận trên đúng này là $2d_{TV}$ theo @eq:drmc-tv-functions.

(b) Ở đây $2K/(1 - \gamma) = 2$, và với $R > 2$ tập mức là $E$, và tập này là $(1, \varepsilon, \nu)$-nhỏ. Cho $\eta > 0$, và lấy $\varepsilon_0 < \min(\eta, \varepsilon)$ và $\gamma = \eta/2$. Khi đó $\beta = \varepsilon_0/(1 - \gamma)$ cố định, và khi $R \to \infty$,
$$ \frac{2 + \beta\gamma_0 R}{2 + \beta R} = \frac{2 + 2\beta(1 - \gamma) + \beta\gamma R}{2 + \beta R} \to \gamma = \frac{\eta}{2} . $$
Với $R$ lớn, số hạng này nhỏ hơn $\eta$, nên $\bar\alpha \le \max(1 - \varepsilon + \eta, \eta) \le 1 - \varepsilon + \eta$. Theo (a), phép co này là một phép co theo $d_{TV}$, và nó cho $d_{TV}(\mu P^n, \pi) \le \bar\alpha^n d_{TV}(\mu, \pi)$. Vậy định lý Harris cho mọi tốc độ lớn hơn tốc độ $1 - \varepsilon$ của @thm:gssc-doeblin, nhưng không cho chính tốc độ đó.
:::

::: solution exr:drmc-periodic
(a) Với mỗi $m$, $P^m(0, \cdot)$ và $P^m(1, \cdot)$ là các khối lượng điểm tại hai điểm khác nhau. Nếu cả hai đều $\ge \varepsilon\nu$, thì $\nu$ sẽ cho khối lượng $0$ cho mỗi điểm, và điều này không thể xảy ra với một xác suất. (b) $V(1) = PV(0) \le \gamma V(0) + K$ và $V(0) = PV(1) \le \gamma V(1) + K$. Vậy $V(1) \le \gamma^2 V(1) + (1 + \gamma)K$, tức là $V(1) \le K/(1 - \gamma)$; điều tương tự đúng cho $V(0)$. Do đó mọi tập mức ở độ cao $R > 2K/(1 - \gamma)$ đều là $E$, và theo (a) tập này không nhỏ.
:::

::: solution exr:drmc-variance-formula
Theo Phần 1 của @prop:drmc-poisson-solution, $|\bar f|$ và $|g|$ không vượt quá một hằng số nhân với $1 + V^\theta$. Vậy $g^2$, $\bar f g$ và $\bar f^2$ không vượt quá một hằng số nhân với $1 + V^{2\theta} \le 2 + V$, và chúng khả tích theo $\pi$, vì $\pi(V) \le K/(1 - \gamma)$. Phương trình cho $Pg = g - \bar f$, nên $(Pg)^2 = g^2 - 2\bar f g + \bar f^2$, và $\pi(g^2 - (Pg)^2) = 2\pi(\bar f g) - \pi(\bar f^2)$. Với chuỗi, $|\bar f \sum_{n \le N} P^n\bar f| \le |\bar f| \sum_n |P^n \bar f|$, và theo Phần 1 vế phải không vượt quá một hằng số nhân với $(1 + V^\theta)^2$. Định lý hội tụ bị trội cho $\pi(\bar f g) = \sum_{n \ge 0} \pi(\bar f P^n \bar f)$. Khi đó $2\pi(\bar f g) - \pi(\bar f^2) = \pi(\bar f^2) + 2\sum_{n \ge 1} \pi(\bar f P^n \bar f)$.
:::

::: solution exr:drmc-two-state
Phân phối bất biến là $\pi = (q, p)/(p + q)$, nên $\bar f(0) = -p/(p + q)$ và $\bar f(1) = q/(p + q)$. Khi đó
$$ P\bar f(0) = (1 - p)\bar f(0) + p\bar f(1) = \frac{-p(1 - p) + pq}{p + q} = (1 - p - q)\bar f(0) , $$
và cũng như vậy $P\bar f(1) = (1 - p - q)\bar f(1)$. Đặt $\lambda = 1 - p - q$, với $|\lambda| < 1$. Khi đó $P^n\bar f = \lambda^n \bar f$, nên $g = \sum_n \lambda^n \bar f = \bar f/(p + q)$, và $\pi(g) = 0$. Mọi nghiệm khác đều sai khác $g$ một hằng số, vì $(g_1 - g_2) = P(g_1 - g_2)$ và $P^n(g_1 - g_2) \to \pi(g_1 - g_2)$. Theo @eq:drmc-variance-series,
$$ \sigma^2_\infty(f) = \pi(\bar f^2)\Bigl( 1 + 2\sum_{n \ge 1} \lambda^n \Bigr) = \operatorname{Var}_\pi f \cdot \frac{1 + \lambda}{1 - \lambda} = \operatorname{Var}_\pi f \cdot \frac{2 - p - q}{p + q} . $$
Với $p = 0.2$ và $q = 0.3$: $\pi = (0.6, 0.4)$, $g(0) = -0.8$, $g(1) = 1.2$, $\operatorname{Var}_\pi f = 0.24$ và $\sigma^2_\infty(f) = 0.72$.
:::

::: solution exr:drmc-independent-clt
Đặt $\mathcal{F}_k = \sigma(\xi_1, \ldots, \xi_k)$. Vì $\xi_k$ độc lập với $\mathcal{F}_{k-1}$, nên $\mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}] = \mathbb{E}\xi_k = 0$ và $v_k = \mathbb{E}\xi_k^2$. Điều kiện 1 của @thm:drmc-martingale-clt là giả thiết về các trung bình của $\mathbb{E}\xi_k^2$, và các tổng Lindeberg có điều kiện là các tổng tất định đã cho. Định lý cho giới hạn $\mathcal{N}(0, \sigma^2)$. @thm:lind-lindeberg-feller cho cùng kết quả cho mảng $\xi_k/\sqrt n$, $k \le n$, có tổng các phương sai là $\frac1n\sum_{k \le n}\mathbb{E}\xi_k^2 \to \sigma^2$.
:::

::: solution exr:drmc-random-variance
$Z$ là $\mathcal{F}_{k-1}$-đo được và bị chặn, và $\varepsilon_k$ độc lập với $\mathcal{F}_{k-1}$. Vậy $\mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}] = Z\mathbb{E}\varepsilon_k = 0$ và $v_k = Z^2$. Vì $|\xi_k| \le 2$, các tổng Lindeberg bằng $0$ khi $\varepsilon\sqrt n \ge 2$. Nhưng $\frac1n\sum_{k \le n} v_k = Z^2$ không là hằng số. Đặt $T_n = n^{-1/2}\sum_{k \le n}\varepsilon_k$, biến này độc lập với $Z$ và hội tụ theo phân phối tới $\mathcal{N}(0, 1)$. Khi đó
$$ \mathbb{E} e^{itZT_n} = \tfrac12 \mathbb{E}e^{itT_n} + \tfrac12 \mathbb{E}e^{2itT_n} \to \tfrac12 e^{-t^2/2} + \tfrac12 e^{-2t^2} , $$
là hàm đặc trưng của hỗn hợp $\frac12\mathcal{N}(0, 1) + \frac12\mathcal{N}(0, 4)$. Phương sai của nó là $5/2$ và mômen bậc bốn của nó là $\frac12 \cdot 3 + \frac12 \cdot 48 = 25.5$. Một phân phối chuẩn với phương sai $5/2$ có mômen bậc bốn $3 \cdot 25/4 = 18.75$, nên giới hạn không chuẩn.
:::

::: solution exr:drmc-laplace
Với $0 \le u \le v$, $\log\pi(v) - \log\pi(u) = -(v - u)$, và trường hợp $v \le u \le 0$ là đối xứng; vậy $a = 1$ và $x_0 = 0$. Mật độ bước là $g = \frac12$ trên $[-1, 1]$, nên $b = \delta = 1$ và $c = \frac12$. Với $s = \frac12$,
$$ r(\tfrac12) = 1 - \frac12\int_0^1 (1 - e^{-z/2})^2 \, dz = 2 - 2e^{-1/2} + \tfrac12 e^{-1} = 0.970878 , $$
cùng giá trị như với phân phối mục tiêu chuẩn trong @sec:drmc-mh-geometric, và $K = e^{s(x_0 + 2b)} = e$. Với $\pi \propto e^{-|x|^{1/2}}$, ta có $\log\pi(v) - \log\pi(u) = -(v - u)/(\sqrt v + \sqrt u)$ với $0 \le u < v$. Với $u$ lớn, số này lớn hơn $-a(v - u)$ với mọi $a > 0$ cố định, nên @eq:drmc-exp-tails không đúng. Thật ra $\int e^{s|x|} \pi(dx) = \infty$ với mọi $s > 0$, nên xích không ergodic hình học [@mengersentweedie1996, Theorem 3.3].
:::

::: solution exr:drmc-batch-compute
Lấy đạo hàm $\sum_{k \ge 0} \rho^k = 1/(1 - \rho)$ để được $\sum_{k \ge 1} k\rho^{k-1} = 1/(1 - \rho)^2$; vậy $\sum_{k \ge 1} k\rho^k = \rho/(1 - \rho)^2$ và $\Gamma = -2\rho/(1 - \rho)^2$. Các hàm `AR1Path` và `BatchVar` trong `examples/C13/drift` thực hiện các lần chạy. Với $\rho = 0.5$, $\sigma^2_\infty = 3$ và $\Gamma = -4$, nên độ chệch nhỏ hơn $0.04$ với $b \ge 100$. Với $\rho = 0.99$, $\sigma^2_\infty = 199$ và $\Gamma = -19800$. Độ chệch vào khoảng $-20$ tại $b = 1000$, tức là một phần mười của giá trị, và vào khoảng $-2$ tại $b = 10^4$, nơi độ lệch chuẩn tương đối $\sqrt{2b/n}$ đã là $0.14$. Các tương quan kéo dài khoảng $1/(1 - \rho)$ bước, và một lô phải dài hơn thế nhiều. Với $\rho = 0.99$, một lần chạy $10^6$ bước là quá ngắn để có một ước lượng tốt.
:::

::: solution exr:drmc-independence-no-gap
(a) $w(x) = e^x/2$. Xác suất của một bước di chuyển từ $x$ là $\int q(y)\min(1, w(y)/w(x)) \, dy \le \int q(y) w(y) \, dy / w(x) = \int \pi(y) \, dy / w(x) = 1/w(x)$. (b) Với $t > 1/2$, $A_t = (\log 2t, \infty)$ và $\pi(A_t) = 1/(2t)$. Với $\varphi = \mathbf{1}_{A_t}$, $(\varphi(x) - \varphi(y))^2$ bằng $1$ khi một điểm nằm trong $A_t$ và điểm kia thì không. Theo tính khả nghịch (@thm:mhgs-detailed-balance), hai phần như vậy của $\mathcal{E}$ bằng nhau, nên $\mathcal{E}(\mathbf{1}_{A_t}) = \int_{A_t} P(x, A_t^c) \, \pi(dx)$. Theo (a), $P(x, A_t^c) \le 1/w(x) < 1/t$ trên $A_t$, nên $\mathcal{E}(\mathbf{1}_{A_t}) \le \pi(A_t)/t$. (c) $\operatorname{Var}_\pi \mathbf{1}_{A_t} = \pi(A_t)(1 - \pi(A_t))$, nên tỉ số không vượt quá $1/(t(1 - 1/(2t))) = 2/(2t - 1)$, và số này dần tới $0$. Bài tập này là của riêng chúng tôi.
:::

::: solution exr:drmc-harris-ar1
(a) $C = \{|x| \le \sqrt{R - 1}\}$, và @prop:gssc-ar1-small cho $\varepsilon = 2\Phi(-|\rho|\sqrt{R - 1}/s)$. Vì $\bar\alpha \ge 1 - \varepsilon + \varepsilon_0 > 1 - \varepsilon$, nên $1 - \bar\alpha < \varepsilon$. (b) Mọi $R$ chấp nhận được đều thỏa mãn $R > 2K/(1 - \gamma) = 4$, nên $\sqrt{R - 1} > \sqrt3$, và $\Phi$ tăng. (c) Đặt $t = \sqrt3|\rho|/s$, số này dần tới $\infty$ khi $|\rho| \to 1$. Vì $1 - |\rho| \ge (1 - \rho^2)/2 = s^2/2$ và $s^2 = 3\rho^2/t^2$,
$$ \frac{1 - \bar\alpha}{1 - |\rho|} < \frac{4\Phi(-t)}{s^2} \le \frac{4 e^{-t^2/2}}{t s^2 \sqrt{2\pi}} = \frac{4t e^{-t^2/2}}{3\rho^2\sqrt{2\pi}} \to 0 . $$
Định lý dự đoán khoảng $1/(1 - \bar\alpha)$ bước. Vì $1 - \bar\alpha < 2\Phi(-t) \le 2e^{-t^2/2}/(t\sqrt{2\pi})$, số này tăng ít nhất như $t e^{t^2/2}$, trong khi số bước thật tăng như $1/(1 - |\rho|)$. Gần $|\rho| = 1$, cận này chậm hơn quá nhiều. Bài tập này là của riêng chúng tôi.
:::

::: solution exr:drmc-cauchy
(a) Một bước được chấp nhận có độ dài không vượt quá $b$, và một bước bị từ chối có độ dài $0$. Vậy $|X_n| \le |x| + nb$ dưới $\mathbb{P}_x$, và $B = \{|y| > |x| + nb\}$ có $P^n(x, B) = 0$. Khi đó $d_{TV}(P^n(x, \cdot), \pi) \ge |P^n(x, B) - \pi(B)| = \pi(B)$.

(b) Hàm arctang lõm trên $[0, 1]$ với $\arctan 1 = \pi/4$, nên $\arctan u \ge \pi u/4$ trên đoạn đó. Với $t \ge 1$, $\pi(|y| > t) = (2/\pi)\arctan(1/t) \ge 1/(2t)$. Vậy $d_{TV}(P^n(x, \cdot), \pi) \ge 1/(2(|x| + nb))$ với $|x| + nb \ge 1$. Với mỗi $x$, một cận $M(x) r^n$ với $r < 1$ đều không đúng, vì $r^n(|x| + nb) \to 0$. Vậy xích không ergodic hình học.

(c) Cố định một $x$ với $d_{TV}(P^n(x, \cdot), \pi) \le M(x) r^n$ với mọi $n$. Với $u \ge |x| + b$, đặt $n = \lfloor (u - |x|)/b \rfloor \ge 1$. Khi đó $u \ge |x| + nb$, và theo (a), $\pi(|y| > u) \le M(x) r^n \le M(x) r^{-1} e^{-\lambda(u - |x|)}$ với $\lambda = \log(1/r)/b > 0$. Với $0 < t < \lambda$,
$$ \int e^{t|y|} \pi(dy) = 1 + \int_0^\infty t e^{tu} \pi(|y| > u) \, du < \infty . $$
Đây là trường hợp các bước bị chặn của [@jarnertweedie2003, Theorem 2.2]. Bài tập này là của riêng chúng tôi.
:::

::: solution exr:drmc-lean-contraction
Trên giấy: với $n = 0$ cả hai vế đều là $\operatorname{dist}(x, y)$. Nếu cận đúng với $n$, thì $\operatorname{dist}(T^{n+1}x, T^{n+1}y) \le a \operatorname{dist}(T^n x, T^n y) \le a \cdot a^n \operatorname{dist}(x, y)$, nhờ $a \ge 0$. Chứng minh Lean đi theo cùng phép quy nạp đó. Mathlib có cùng sự kiện này cho các ánh xạ Lipschitz với hằng số trong $\mathbb{R}_{\ge 0}$, dưới tên `LipschitzWith.iterate`.

```lean
example {X : Type*} [PseudoMetricSpace X] (T : X → X) (a : ℝ) (ha : 0 ≤ a)
    (hT : ∀ x y, dist (T x) (T y) ≤ a * dist x y) (n : ℕ) (x y : X) :
    dist (T^[n] x) (T^[n] y) ≤ a ^ n * dist x y := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', pow_succ]
    calc dist (T (T^[n] x)) (T (T^[n] y)) ≤ a * dist (T^[n] x) (T^[n] y) := hT _ _
      _ ≤ a * (a ^ n * dist x y) := mul_le_mul_of_nonneg_left ih ha
      _ = a ^ n * a * dist x y := by ring
```
:::
