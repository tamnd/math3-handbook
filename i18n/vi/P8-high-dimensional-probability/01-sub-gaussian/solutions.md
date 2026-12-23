---
title: "Lời giải"
source: content/P8-high-dimensional-probability/01-sub-gaussian/solutions.md
source_hash: "f70e00fe"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sgv-opening
1. $e^{-2 \cdot 50^2/1000} = e^{-5} \approx 6.7 \cdot 10^{-3}$. Giá trị chính xác nhỏ hơn khoảng 8 lần.
2. Chỉ với $\lambda = 0$. Với $\lambda \ne 0$, hàm $e^{\lambda x}|x|^{-4}$ không khả tích tại vô cực ở một phía. Vậy không có cận nào như thế.
:::

::: answer chk:sgv-psi2
1. Ở đây $K = 1/\sqrt{5}$. Vậy $\lVert X \rVert_{\psi_2} \le \sqrt{3/5} \approx 0.77$, và $\mathbb{E}[X^4] \le (K\sqrt{4})^4 = \frac{16}{25}$, theo hằng số cho $p \ge 2$ trong chứng minh.
2. Khi $|\lambda|K \le 1$, số hạng $\lambda\,\mathbb{E}[X]$ là $\lambda$ và không triệt tiêu. Với $\lambda > 0$, số hạng này có cấp một, còn $K^2\lambda^2$ có cấp hai.
:::

::: answer chk:sgv-examples
1. Với $X$, phương trình là $\frac{1}{2} + \frac{1}{2}e^{1/s^2} = 2$, nên chuẩn là $1/\sqrt{\log 3} \approx 0.954$. Biến $X - \frac{1}{2}$ là một nửa của một dấu ngẫu nhiên, với chuẩn $\frac{1}{2\sqrt{\log 2}} \approx 0.601$.
2. Viết $X = 3 + 2g$. Chuẩn không vượt quá $3/\sqrt{\log 2} + 2\sqrt{8/3} \approx 6.87$.
:::

::: answer chk:sgv-sums
1. Tổng là biến Gauss với phương sai $n$, nên chuẩn của nó là $\sqrt{8n/3}$. Cận là $\sqrt{\frac{16}{3} \cdot n \cdot \frac{8}{3}}$. Cận này lớn hơn chuẩn đó $\frac{4}{\sqrt{3}} \approx 2.3$ lần.
2. Với $X_1 = X_2 = \varepsilon_1$, bình phương của chuẩn của tổng là $4\lVert \varepsilon_1 \rVert_{\psi_2}^2$, còn tổng các bình phương là $2\lVert \varepsilon_1 \rVert_{\psi_2}^2$.
:::

::: answer chk:sgv-psi1
1. Biến $X/\mu$ có phân phối mũ với kỳ vọng 1, nên $\lVert X \rVert_{\psi_1} = 2\mu$. Theo @lem:sgv-product, $\lVert \sqrt{X} \rVert_{\psi_2} = \sqrt{2\mu}$.
2. $\lVert gg' \rVert_{\psi_1} \le \frac{8}{3}$, nên $\mathbb{P}(|gg'| \ge t) \le 2e^{-3t/8}$.
:::

::: answer chk:sgv-bernstein
1. $V = 16n$ và $M = 4$, nên chỗ chuyển là tại $t = 2V/M = 8n$. Với $t > 8n$, số hạng $\frac{t}{2M} = \frac{t}{8}$ là số nhỏ hơn.
2. Hoeffding cho $e^{-2 \cdot 50^2/(4 \cdot 10^4)} = e^{-1/8} \approx 0.88$. Với Bernstein, $\sigma^2 = 100$ và $M = 1$, và cận là $e^{-2500/(2 \cdot 116.7)} \approx 2.2 \cdot 10^{-5}$.
:::

::: answer chk:sgv-bennett
1. $e^{-h(4)} = e^{4 - 5\log 5} \approx 0.017$. Cận dưới của mệnh đề là $0.0029$.
2. $d \ge 6 \cdot 100 \cdot \log 10^6 \approx 8290$.
:::

::: answer chk:sgv-maxima
1. Cận là $2\sqrt{2\log 500} \approx 7.05$. Không cần các hiệp phương sai.
2. Cận là $N^{1/4}$, bằng 10 khi $N = 10^4$.
:::

::: answer chk:sgv-computing
1. Hiệu này có sai số làm tròn tuyệt đối vào khoảng $10^{-16}$. So với $10^{-10}$, chỉ khoảng 6 chữ số là đúng, và một đuôi nhỏ hơn $10^{-16}$ sẽ bị mất.
2. Theo @eq:sgv-three-points với $q = \frac{1}{3}$ và $a = 1$, chuẩn là $1/\sqrt{\log\frac{5}{2}} \approx 1.045$.
:::

## Bài tập

::: solution exr:sgv-constant
Bất đẳng thức $e^{a^2/s^2} \le 2$ đúng khi $s \ge |a|/\sqrt{\log 2}$, nên $\lVert X \rVert_{\psi_2} = |a|/\sqrt{\log 2} \approx 1.20\,|a|$. Tương tự, $\lVert X \rVert_{\psi_1} = |a|/\log 2 \approx 1.44\,|a|$. Biến đã quy tâm là 0, với chuẩn 0.
:::

::: solution exr:sgv-sixes
Kỳ vọng là 100, phương sai là $600 \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{250}{3}$, và $t = 40$.

Chebyshev: $\frac{250}{3 \cdot 1600} \approx 0.052$. Cận này chỉ dùng phương sai.

Hoeffding: $e^{-2 \cdot 1600/600} = e^{-16/3} \approx 4.8 \cdot 10^{-3}$. Cận này dùng tính độc lập và đoạn $[0, 1]$.

Bernstein: các biến chỉ thị đã quy tâm có $|X_i| \le \frac{5}{6}$. Cận là $\exp(-\frac{1600}{2(83.3 + 11.1)}) = e^{-8.47} \approx 2.1 \cdot 10^{-4}$. Cận này dùng tính độc lập, cận của các giá trị và phương sai.
:::

::: solution exr:sgv-which
Biến $X$ là dưới Gauss, nên cũng là dưới mũ. Biến $X^2$ là dưới mũ với chuẩn $\frac{8}{3}$ (@lem:sgv-product). Biến này không phải là dưới Gauss, vì hàm sinh mômen của nó bằng vô cực khi $\lambda \ge \frac{1}{2}$, còn (4) sẽ cho một hàm sinh mômen hữu hạn của $X^2 - 1$. Biến $e^X$ không thuộc loại nào trong hai loại. Các mômen của nó là $\mathbb{E}[e^{pX}] = e^{p^2/2}$, nên $\lVert e^X \rVert_{L^p} = e^{p/2}$, và đại lượng này không bị chặn bởi một bội của $p$.
:::

::: solution exr:sgv-best-lambda
Parabol có giá trị nhỏ nhất tại $\lambda_0 = \frac{t}{2V}$. Nếu $\lambda_0 \le \frac{1}{M}$, tức là $t \le \frac{2V}{M}$, thì giá trị nhỏ nhất là $-\frac{t^2}{4V}$. Nếu $\lambda_0 > \frac{1}{M}$ thì hàm giảm trên cả khoảng, và giá trị nhỏ nhất là $\frac{V}{M^2} - \frac{t}{M}$. Tỉ số của số mũ chính xác và $-\frac{t}{2M}$ là $2 - \frac{2V}{Mt}$. Tỉ số này nhỏ hơn 2, nên số mũ đơn giản hơn mất không quá một nhân tử 2.
:::

::: solution exr:sgv-tails-moments
Theo định lý Tonelli, $\mathbb{E}|X|^p = \int_0^\infty pt^{p-1}\,\mathbb{P}(|X| \ge t)\,dt$. Dùng giả thiết và phép đổi biến $t = K\sqrt{v}$, ta được
$$ \mathbb{E}|X|^p \le 2\int_0^\infty pt^{p-1}e^{-t^2/K^2}\,dt = 2K^p\,\frac{p}{2}\int_0^\infty v^{p/2 - 1}e^{-v}\,dv = 2\,\Gamma\Big(\frac{p}{2} + 1\Big)K^p . $$
Ta cần $\Gamma(x + 1) \le x^x$ với $x \ge 1$. Với $1 \le x \le 2$ và $v > 0$, tính lồi của $y \mapsto v^y$ cho $v^{x - 1} \le (2 - x) + (x - 1)v$. Nhân với $e^{-v}$ rồi lấy tích phân: $\Gamma(x) \le (2 - x) + (x - 1) = 1$. Vậy $\Gamma(x + 1) = x\,\Gamma(x) \le x \le x^x$. Nếu khẳng định đúng với một $x \ge 1$ nào đó thì $\Gamma(x + 2) = (x + 1)\Gamma(x + 1) \le (x + 1)x^x \le (x + 1)^{x + 1}$, nên khẳng định đúng với $x + 1$.

Với $p \ge 2$, đặt $x = \frac{p}{2}$. Khi đó $\mathbb{E}|X|^p \le 2(\frac{p}{2})^{p/2}K^p = 2^{1 - p/2}\,p^{p/2}K^p \le (K\sqrt{p})^p$. Với $1 \le p < 2$ ta dùng $\lVert X \rVert_{L^p} \le \lVert X \rVert_{L^2} \le K\sqrt{2} \le K\sqrt{2p}$.
:::

::: solution exr:sgv-uniform
Với $z = s^{-2}$, các số hạng của chuỗi mũ không âm, nên $\mathbb{E}[e^{zX^2}] = \sum_{k \ge 0} \frac{z^k}{k!}\int_0^1 x^{2k}\,dx = \sum_{k \ge 0} \frac{z^k}{k!\,(2k + 1)}$. Số hạng $k = 0$ là 1, và tổng phải bằng 2. Tổng các số hạng có $1 \le k \le 6$ là
$$ \frac{z}{3} + \frac{z^2}{10} + \frac{z^3}{42} + \frac{z^4}{216} + \frac{z^5}{1320} + \frac{z^6}{9360} . $$
Tại $z = 1.67$ giá trị này là $0.9946$, và tổng đầy đủ nhỏ hơn $0.9953$, vì số hạng tiếp theo nhỏ hơn $0.0005$ và mỗi số hạng sau đó giảm hơn 4 lần. Tại $z = 1.68$ sáu số hạng cho $1.0046$. Vậy $1.67 < z < 1.68$ và $0.771 < z^{-1/2} < 0.774$, từ đó $\lVert X \rVert_{\psi_2} \approx 0.77$. Chương trình cho $0.7727$. Cận cho mọi biến có $|X| \le 1$ là $1/\sqrt{\log 2} \approx 1.20$, và một dấu ngẫu nhiên đạt cận này.
:::

::: solution exr:sgv-psi1-proof
(3) kéo theo (1). Bất đẳng thức Markov cho $\mathbb{P}(|X| \ge t) \le e^{-t/K}\,\mathbb{E}\,e^{|X|/K} \le 2e^{-t/K}$.

(1) kéo theo (2). Như trong @exr:sgv-tails-moments, $\mathbb{E}|X|^p \le 2\int_0^\infty pt^{p-1}e^{-t/K}\,dt = 2\,\Gamma(p + 1)K^p \le 2(Kp)^p$. Vậy $\lVert X \rVert_{L^p} \le 2^{1/p}Kp \le 2Kp$.

(2) kéo theo (3). Đặt $s = 2eK$. Dùng $k! \ge (k/e)^k$, ta được $\mathbb{E}\,e^{|X|/s} \le 1 + \sum_{k \ge 1} (\frac{e}{k})^k(\frac{Kk}{s})^k = 1 + \sum_{k \ge 1} 2^{-k} = 2$.

(1) kéo theo (3). Với $s > K$, như trong @thm:sgv-equivalence, $\mathbb{E}\,e^{|X|/s} \le 1 + \frac{2}{s}\int_0^\infty e^{-u(1/K - 1/s)}\,du = 1 + \frac{2K}{s - K}$, và vế phải bằng 2 khi $s = 3K$.

(4) kéo theo kỳ vọng bằng 0 như trong chứng minh của @thm:sgv-equivalence, vì $e^{|X|/K} \le e^{X/K} + e^{-X/K}$ và chỉ cần xét các $\lambda$ nhỏ.

(4) kéo theo (1). Áp dụng cận Chernoff với $\lambda = \frac{1}{K}$ cho $X$ và $-X$, ta được $\mathbb{P}(|X| \ge t) \le 2e^{1 - t/K}$. Nếu $t \ge \frac{5}{3}K$ thì $1 - \frac{t}{K} \le -\frac{2t}{5K}$, và đó là (1) với $\frac{5}{2}K$. Nếu $t < \frac{5}{3}K$ thì $2e^{-2t/(5K)} > 2e^{-2/3} > 1$, nên (1) không nói gì.
:::

::: solution exr:sgv-poisson-lower
Với $\lambda \ge 0$ ta có $\mathbb{E}[e^{-\lambda(X - \mu)}] = \exp(\mu(e^{-\lambda} - 1 + \lambda)) \le e^{\mu\lambda^2/2}$, vì $e^{-\lambda} \le 1 - \lambda + \frac{\lambda^2}{2}$ với $\lambda \ge 0$. Áp dụng cận Chernoff cho $\mu - X$ với $\lambda = \frac{t}{\mu}$, ta được $\mathbb{P}(\mu - X \ge t) \le e^{\mu\lambda^2/2 - \lambda t} = e^{-t^2/(2\mu)}$. Với $\mu = 100$ và $t = 40$, cận là $e^{-8} \approx 3.4 \cdot 10^{-4}$, gấp khoảng 30 lần giá trị chính xác.
:::

::: solution exr:sgv-nonnegative
Với $x \ge 0$ ta có $e^{-x} \le 1 - x + \frac{x^2}{2}$. Vậy với $\lambda \ge 0$
$$ \mathbb{E}[e^{-\lambda X_i}] \le 1 - \lambda\,\mathbb{E}[X_i] + \frac{\lambda^2}{2}\,\mathbb{E}[X_i^2] \le \exp\Big(-\lambda\,\mathbb{E}[X_i] + \frac{\lambda^2}{2}\,\mathbb{E}[X_i^2]\Big) . $$
Theo tính độc lập và cận Chernoff cho $-\sum_i X_i$, xác suất không vượt quá $e^{\lambda^2B/2 - \lambda t}$. Lựa chọn $\lambda = t/B$ cho $e^{-t^2/(2B)}$.

Với đuôi trên, ta chỉ giả thiết rằng hai mômen đầu hữu hạn. Một biến có mật độ $3x^{-4}$ trên $[1, \infty)$ có mômen cấp hai hữu hạn và $\mathbb{P}(X \ge t) = t^{-3}$.
:::

::: solution exr:sgv-median-of-means
1. Trung bình của một khối có kỳ vọng $\mu$ và phương sai $\frac{\sigma^2}{m}$. Ta gọi một khối là xấu nếu trung bình của khối cách $\mu$ xa hơn $2\sigma/\sqrt{m}$. Theo bất đẳng thức Chebyshev, một khối là xấu với xác suất $q \le \frac{1}{4}$. Nếu $\hat\mu > \mu + 2\sigma/\sqrt{m}$ thì ít nhất một nửa các trung bình của khối lớn hơn $\mu + 2\sigma/\sqrt{m}$, và các khối này đều xấu. Ở phía bên kia cũng vậy. Vậy số $Z$ các khối xấu ít nhất là $\frac{k}{2}$. Các khối độc lập, nên $Z$ là một tổng của $k$ biến chỉ thị độc lập với kỳ vọng không quá $\frac{k}{4}$. Bất đẳng thức Hoeffding (@thm:hoeffding) với $t = \frac{k}{4}$ cho $\mathbb{P}(Z \ge \frac{k}{2}) \le e^{-2(k/4)^2/k} = e^{-k/8}$.
2. Bây giờ $e^{-k/8} \le \delta$, và $m = \frac{n}{k}$ cho $2\sigma/\sqrt{m} = 2\sigma\sqrt{k/n}$. Sai số này có cỡ $\sigma\sqrt{\log(1/\delta)/n}$, như với trung bình của các biến Gauss. Với trung bình thông thường, bất đẳng thức Chebyshev cho sai số $\sigma/\sqrt{n\delta}$. Khi $\delta = 10^{-6}$, nhân tử là $2\sqrt{111} \approx 21$ trong trường hợp thứ nhất và 1000 trong trường hợp thứ hai.
:::

::: solution exr:sgv-gaussian-max
Đặt $L = \sqrt{2\log N}$ và $Z_N = \max_{i \le N} g_i$, và cho $0 < \eta < 1$. Theo @prop:sgv-maximum, $\mathbb{E}[Z_N] \le L$. Để có cận dưới, đặt $u = (1 - \eta)L$. Mật độ của $g$ giảm trên $[u, u + 1]$, nên $\mathbb{P}(g \ge u) \ge \frac{1}{\sqrt{2\pi}}e^{-(u + 1)^2/2}$. Vì $N = e^{L^2/2}$, ta có
$$ N\,\mathbb{P}(g \ge u) \ge \frac{1}{\sqrt{2\pi}}\exp\Big(\frac{L^2}{2}\big(1 - (1 - \eta)^2\big) - (1 - \eta)L - \frac{1}{2}\Big) \to \infty . $$
Do tính độc lập, $\mathbb{P}(Z_N < u) = (1 - \mathbb{P}(g \ge u))^N \le e^{-N\,\mathbb{P}(g \ge u)} \to 0$. Trên biến cố $Z_N < u$ ta dùng $Z_N \ge g_1 \ge -|g_1|$. Vậy
$$ \mathbb{E}[Z_N] \ge u\,\mathbb{P}(Z_N \ge u) - \mathbb{E}|g_1| . $$
Chia cho $L$. Giới hạn dưới của $\mathbb{E}[Z_N]/L$ ít nhất là $1 - \eta$, và điều này đúng với mọi $\eta$.
:::

::: solution exr:sgv-khinchin-l1
1. Khai triển $S^4$. Kỳ vọng của $\varepsilon_i\varepsilon_j\varepsilon_k\varepsilon_l$ bằng 0, trừ khi các chỉ số bằng nhau theo từng cặp. Cả bốn chỉ số bằng nhau ở các số hạng $a_i^4$, và có ba cách tạo hai cặp khác nhau. Vậy $\mathbb{E}[S^4] = \sum_i a_i^4 + 3\sum_{i \ne j} a_i^2a_j^2 = 3|a|^4 - 2\sum_i a_i^4 \le 3|a|^4$. Áp dụng bất đẳng thức Hölder với các số mũ $\frac{3}{2}$ và 3 cho $S^2 = |S|^{2/3}\,|S|^{4/3}$, ta được $|a|^2 \le (\mathbb{E}|S|)^{2/3}(\mathbb{E}[S^4])^{1/3} \le (\mathbb{E}|S|)^{2/3}\,3^{1/3}|a|^{4/3}$. Vậy $\mathbb{E}|S| \ge |a|/\sqrt{3}$.
2. Lấy $n = 1$ và $a_1 = 1$. Cho $X$ nhận mỗi giá trị $\pm\delta^{-1/2}$ với xác suất $\frac{\delta}{2}$, và nhận giá trị 0 trong trường hợp còn lại. Khi đó $\mathbb{E}[X^2] = 1$ và $\mathbb{E}|X| = \sqrt{\delta}$. Theo @eq:sgv-three-points, chuẩn là $K_\delta = \big(\delta\log(1 + \frac{1}{\delta})\big)^{-1/2}$, tiến tới vô cực khi $\delta \to 0$. Vậy $c(K_\delta) \le \sqrt{\delta} \to 0$. Hàm $c$ giảm, vì với $K$ lớn hơn, lớp các biến được phép rộng hơn, nên $c(K) \to 0$.
:::

::: solution exr:sgv-boosting
1. Gọi $S$ là số câu trả lời đúng. Đa số sai nếu $S \le \frac{N}{2}$, tức là nếu $S$ nhỏ hơn kỳ vọng của nó ít nhất $\delta N$. Bất đẳng thức Hoeffding cho $e^{-2(\delta N)^2/N} = e^{-2\delta^2N}$. Giá trị này không vượt quá $\eta$ khi $N \ge \frac{1}{2\delta^2}\log\frac{1}{\eta}$. Với $\delta = 0.1$ và $\eta = 10^{-6}$, đó là $N = 691$. Khi đó xác suất sai chính xác là $5.4 \cdot 10^{-8}$.
2. Đặt $N = 2m + 1$, và gọi $f(x)$ là xác suất để đa số đúng khi một câu trả lời đúng với xác suất $x$. Khi đó $f(x) = \sum_{k > m} \binom{N}{k}x^k(1 - x)^{N - k}$. Trong đạo hàm, các số hạng triệt tiêu theo từng cặp, chỉ còn lại một số hạng, và $f'(x) = N\binom{2m}{m}\big(x(1 - x)\big)^m \le N\binom{2m}{m}4^{-m}$. Đặt $w_m = \binom{2m}{m}4^{-m} = \prod_{k=1}^m \frac{2k - 1}{2k}$. Khi đó
$$ (2m + 1)\,w_m^2 = \prod_{k=1}^m \frac{(2k - 1)(2k + 1)}{(2k)^2} \le 1 , $$
nên $f'(x) \le N/\sqrt{N} = \sqrt{N}$. Do tính đối xứng, $f(\frac{1}{2}) = \frac{1}{2}$, và định lý giá trị trung bình cho $f(\frac{1}{2} + \delta) \le \frac{1}{2} + \delta\sqrt{N}$. Để đúng với xác suất $\frac{3}{4}$, đa số cần $N \ge \frac{1}{16\delta^2}$.
:::

::: solution exr:sgv-sparse-degrees
Đặt $\pi_n = \mathbb{P}(D_1 = k)$. Phân phối của $D_1$ là $\operatorname{Bin}(n - 1, p)$ với kỳ vọng $\mu$, nên
$$ \pi_n = \binom{n - 1}{k}p^k(1 - p)^{n - 1 - k} \to \pi = \frac{\mu^k}{k!}\,e^{-\mu} > 0 . $$
Gọi $A$ là biến cố đỉnh 1 nối với đỉnh 2. Khi cho trước $A$ hoặc phần bù của $A$, các cạnh khác tại đỉnh 1 và các cạnh khác tại đỉnh 2 là những cạnh khác nhau, nên số các cạnh khác tại hai đỉnh là hai biến độc lập, mỗi biến có phân phối $\operatorname{Bin}(n - 2, p)$. Gọi $\alpha_n$ và $\beta_n$ là xác suất của $k$ và của $k - 1$ theo phân phối này. Khi đó
$$ \mathbb{P}(D_1 = D_2 = k) = (1 - p)\,\alpha_n^2 + p\,\beta_n^2 \to \pi^2 , $$
vì $p \to 0$ và $\alpha_n \to \pi$ như trên. Vậy $\mathbb{E}[Y] = n\pi_n$ và $\mathbb{E}[Y^2] = n\pi_n + n(n - 1)\,\mathbb{P}(D_1 = D_2 = k)$. Bất đẳng thức Chebyshev cho
$$ \mathbb{P}(Y = 0) \le \frac{\operatorname{Var}(Y)}{\mathbb{E}[Y]^2} \le \frac{1}{n\pi_n} + \frac{\mathbb{P}(D_1 = D_2 = k)}{\pi_n^2} - 1 \to 0 . $$
:::

::: solution exr:sgv-kearns-saul
Đặt $\ell = \log\frac{1 - p}{p} \ne 0$. Khi đó $1 - 2p = \tanh\frac{\ell}{2}$, nên $c = c(p) = \frac{1}{4\ell}\tanh\frac{\ell}{2} > 0$. Viết $s = \lambda - \ell$. Vì $1 - p + pe^\lambda = (1 - p)(1 + e^s)$, trong đó $1 + e^s = 2e^{s/2}\cosh\frac{s}{2}$ và $1 - p = \frac{e^{\ell/2}}{2\cosh(\ell/2)}$, ta được
$$ \log\mathbb{E}[e^{\lambda(\xi - p)}] = -\lambda p + \frac{\ell}{2} + \frac{s}{2} + \log\frac{\cosh(s/2)}{\cosh(\ell/2)} = \frac{\lambda}{2}\tanh\frac{\ell}{2} + \log\frac{\cosh(s/2)}{\cosh(\ell/2)} . $$
Theo cách chọn $c$, ta có $\frac{\lambda}{2}\tanh\frac{\ell}{2} = 2c\ell\lambda$ và $c\lambda^2 - 2c\ell\lambda = cs^2 - c\ell^2$. Vậy khẳng định nói rằng $G(s) \ge G(\ell)$ với hàm chẵn $G(s) = cs^2 - \log\cosh\frac{s}{2}$. Với $s > 0$
$$ G'(s) = \frac{s}{2}\Big(4c - \frac{\tanh(s/2)}{s}\Big) . $$
Hàm $\tanh$ lõm ngặt trên $[0, \infty)$ và $\tanh 0 = 0$, nên $\frac{\tanh(s/2)}{s}$ giảm ngặt. Tỉ số này bằng $4c$ tại $s = |\ell|$. Vậy $G$ giảm trên $[0, |\ell|]$ rồi tăng sau đó, và giá trị nhỏ nhất của $G$ là $G(|\ell|) = G(\ell)$. Tại $s = \ell$, tức là $\lambda = 2\ell$, có dấu bằng, nên không thể dùng một hằng số nhỏ hơn.

Với $S$ có phân phối $\operatorname{Bin}(n, p)$, điều này cho $\mathbb{P}(S - np \ge t) \le \exp(-\frac{t^2}{4c(p)n})$. Với $p = 0.01$ ta có $c = 0.0533$, nên số mũ của Hoeffding được nhân với $\frac{0.125}{0.0533} \approx 2.3$.
:::

::: solution exr:sgv-best-constant
Gọi $\mathbb{E}[f]$ là kỳ vọng của $f(\varepsilon_1, \ldots, \varepsilon_n)$. Các tích $w_A$ với $A \subseteq \{1, \ldots, n\}$ là trực chuẩn: $\mathbb{E}[w_Aw_B] = 1$ nếu $A = B$ và bằng 0 trong trường hợp còn lại. Có $2^n$ tích như vậy, nên chúng là một cơ sở của không gian các hàm trên $\{-1, 1\}^n$. Viết $f = \sum_A \hat f(A)\,w_A$. Nếu $i \in A$ thì $w_A(x^{(i)}) = -w_A(x)$, còn nếu $i \notin A$ thì hai giá trị này bằng nhau. Vậy $Lw_A = |A|\,w_A$, trong đó $|A|$ là số phần tử, và
$$ \mathbb{E}[f\,Lf] = \sum_A |A|\,\hat f(A)^2 . $$
Hàm $f(x) = |\sum_i a_ix_i|$ chẵn, nên $\hat f(A) = 0$ nếu $|A|$ lẻ. Với các $A \ne \emptyset$ khác, ta có $|A| \ge 2$. Vì $\hat f(\emptyset) = \mathbb{E}[f]$, ta được
$$ \mathbb{E}[f\,Lf] \ge 2\sum_{A \ne \emptyset} \hat f(A)^2 = 2\big(\mathbb{E}[f^2] - \mathbb{E}[f]^2\big) . $$
Bây giờ ta chặn trên $Lf$. Đặt $s = \sum_i a_ix_i$. Bất đẳng thức tam giác cho
$$ \sum_{i=1}^n f(x^{(i)}) = \sum_{i=1}^n |s - 2a_ix_i| \ge |ns - 2s| \ge (n - 2)f(x) , $$
nên $Lf \le \frac{1}{2}(nf - (n - 2)f) = f$. Vì $f \ge 0$, ta được $\mathbb{E}[f\,Lf] \le \mathbb{E}[f^2]$. Kết hợp lại, $\mathbb{E}[f^2] \ge 2\,\mathbb{E}[f^2] - 2\,\mathbb{E}[f]^2$, tức là $\mathbb{E}[f]^2 \ge \frac{1}{2}\,\mathbb{E}[f^2] = \frac{1}{2}|a|^2$.

Với $a = (1, 1)$ ta có $\mathbb{E}|\varepsilon_1 + \varepsilon_2| = 1$ và $|a| = \sqrt{2}$, nên có dấu bằng. Chứng minh này lấy từ [@latalaoleszkiewicz1994].
:::

::: solution exr:sgv-ratio
Các hàm `LogBinomialTail` và `Bennett` với $v = np(1 - p)$, $m = 1 - p$ và $t = k - np$ cho:

| $p$ | $z$ | $n = 100$ | $n = 1000$ | $n = 10000$ | $\frac{1}{z\sqrt{2\pi}}$ |
| --- | --- | --- | --- | --- | --- |
| $0.5$ | $2$ | $0.186$ | $0.172$ | $0.170$ | $0.199$ |
| $0.5$ | $4$ | $0.048$ | $0.075$ | $0.089$ | $0.100$ |
| $0.1$ | $2$ | $0.216$ | $0.184$ | $0.173$ | $0.199$ |
| $0.1$ | $4$ | $0.119$ | $0.103$ | $0.097$ | $0.100$ |
| $0.01$ | $2$ | $0.294$ | $0.203$ | $0.184$ | $0.199$ |
| $0.01$ | $4$ | $0.205$ | $0.137$ | $0.110$ | $0.100$ |

Khi $n$ lớn, cả đuôi chính xác và cận Bennett đều gần với các giá trị tương ứng của một biến Gauss. Ở đó cận Bennett gần với $e^{-z^2/2}$, và đuôi chính xác gần với $\mathbb{P}(g \ge z) \approx \frac{1}{z\sqrt{2\pi}}e^{-z^2/2}$, nhỏ hơn biểu thức cuối này một chút. Vậy số mũ là đúng, và cận mất một nhân tử cỡ $z$. Với $p = 0.5$, $z = 4$ và $n = 100$, ngay cả số mũ của cận cũng không còn sát, vì một đồng xu cân đối có đuôi nhẹ hơn một biến Poisson có cùng phương sai.
:::

::: solution exr:sgv-lean-sign
Tích phân theo một tổng của hai độ đo là tổng của hai tích phân, nếu hàm khả tích theo cả hai độ đo. Với một bội của độ đo Dirac, tích phân là giá trị của hàm nhân với hệ số.

```lean
open MeasureTheory

example (l : ℝ) :
    ∫ x, Real.exp (l * x)
        ∂((1 / 2 : ENNReal) • Measure.dirac 1 + (1 / 2 : ENNReal) • Measure.dirac (-1))
      = Real.cosh l ∧ Real.cosh l ≤ Real.exp (l ^ 2 / 2) := by
  refine ⟨?_, Real.cosh_le_exp_half_sq l⟩
  have h : ∀ a : ℝ, Integrable (fun x : ℝ => Real.exp (l * x))
      ((1 / 2 : ENNReal) • Measure.dirac a) := fun a =>
    (integrable_dirac (by simp)).smul_measure (by simp)
  rw [integral_add_measure (h 1) (h (-1)), integral_smul_measure,
    integral_smul_measure, integral_dirac, integral_dirac, Real.cosh_eq]
  simp
  ring
```
:::
