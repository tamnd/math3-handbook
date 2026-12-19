---
title: Lời giải
source: content/P3-probability-theory/08-large-deviations/solutions.md
source_hash: "0bf5a7db"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ldev-rare
1. $I(0.7) = 0.7 \log 1.4 + 0.3 \log 0.6 = 0.082283$. Với $k = 70$, @eq:ldev-coin-bounds cho $e^{-8.2283}/101 = 2.6435 \times 10^{-6} \le \mathbb{P}(S_{100} \ge 70) \le e^{-8.2283} = 2.6699 \times 10^{-4}$. Giá trị chính xác là $3.9251 \times 10^{-5}$.
2. $n - S_n$ có cùng phân phối với $S_n$, nên $\mathbb{P}(S_n \le 0.4n) = \mathbb{P}(S_n \ge 0.6n)$, và giới hạn là $-I(0.6) = -0.020136$. Tổng quát, $I(1 - x) = I(x)$.
3. $e^{-0.020136 n} < 10^{-6}$ đòi hỏi $n > \log(10^6)/0.020136 = 686.1$, nên $n \ge 687$.
:::

::: answer chk:ldev-legendre
1. $\Lambda(\theta) = \log \cosh \theta$, và $\Lambda'(\theta) = \tanh \theta = x$ cho $\theta = \frac12 \log\frac{1 + x}{1 - x}$ với $\lvert x \rvert < 1$. Khi đó $\cosh \theta = 1/\sqrt{1 - x^2}$, và $I(x) = \theta x - \Lambda(\theta) = \frac x2 \log\frac{1 + x}{1 - x} + \frac12 \log(1 - x^2)$, đúng là công thức cần tìm. Tại $x = 1$, $\theta - \log\cosh\theta = \log 2 - \log(1 + e^{-2\theta})$ tăng tới $\log 2$ khi $\theta \to \infty$, nên $I(1) = \log 2$, cũng là giá trị của công thức. Do tính đối xứng, $I(-1) = \log 2$. Với $\lvert x \rvert > 1$, $I(x) = \infty$.
2. $\Lambda_Y(\theta) = b\theta + \Lambda_X(a\theta)$. Đặt $s = a\theta$: $I_Y(y) = \sup_s \big( s\frac{y - b}{a} - \Lambda_X(s) \big) = I_X\big(\frac{y - b}{a}\big)$.
3. Không. Với phân phối Bernoulli có $0 < p < 1$, $I(x)$ hữu hạn trên $[0, 1]$, với $I(1) = -\log p$, và $I(x) = \infty$ với $x > 1$. Vậy $I$ nhảy tại $1$. Hàm này nửa liên tục dưới, như mọi cận trên đúng của các hàm liên tục.
:::

::: answer chk:ldev-upper
1. $N$ có phân phối của $S_{100}$ với các biến Poisson có kỳ vọng $1$. Tốc độ là $I(2) = 2\log 2 - 1 = 0.386294$, nên $\mathbb{P}(N \ge 200) \le e^{-38.6294} = 1.6728 \times 10^{-17}$. Giá trị chính xác là $9.3432 \times 10^{-19}$.
2. Kỳ vọng là $m = 3.5$. Chứng minh dùng $x_+ = 5$, điểm nhỏ nhất của $F$ nằm trên $m$, và $x_- = 2$, điểm lớn nhất của $F$ nằm dưới $m$.
3. Với $x < m$ và $\theta \ge 0$, bất đẳng thức Jensen cho $\Lambda(\theta) \ge \theta m$, nên $\theta x - \Lambda(\theta) \le \theta(x - m) \le 0$. Khi đó cận Chernoff với $\theta \ge 0$ chỉ cho $\mathbb{P}(S_n \ge nx) \le 1$. Không thể có gì tốt hơn, vì $\mathbb{P}(S_n \ge nx) \to 1$ theo luật yếu.
:::

::: answer chk:ldev-tilting
1. $\mu_\theta$ có mật độ $e^{\theta y} e^{-y} (1 - \theta)$ trên $y > 0$, với $\theta < 1$. Đây là $\operatorname{Exp}(1 - \theta)$, có kỳ vọng $1/(1 - \theta)$. Kỳ vọng $2$ đòi hỏi $\theta = \frac12$, và phân phối nghiêng là $\operatorname{Exp}(\frac12)$.
2. $\mu_\theta$ có mật độ tỉ lệ với $e^{\theta y}$ đối với $\mu$. Nghiêng nó theo $t$ nhân mật độ với $e^{ty}$, cho một mật độ tỉ lệ với $e^{(\theta + t)y}$. Cả hai đều là phân phối, nên các hằng số khớp nhau, và kết quả là $\mu_{\theta + t}$.
3. $W = e^{-\theta S_n + n\Lambda(\theta)} = e^{-n(0.6\theta - \Lambda(\theta))} = e^{-nI(0.6)}$, vì $\theta = \log 1.5$ đạt cận trên đúng. Với $n = 100$, giá trị này là $e^{-2.0136} = 0.13351$.
:::

::: answer chk:ldev-cramer
1. $x = 1$ là đầu mút $s$. Phần 2 cho $\frac1n \log \mathbb{P}(S_n \ge n) \to -I(1) = -\log 2$. Thật vậy, $\mathbb{P}(S_n \ge n) = \mathbb{P}(S_n = n) = 2^{-n}$ một cách chính xác.
2. $S_n$ là $N(0, n)$, nên $\mathbb{P}(S_n \ge nx) = 1 - \Phi(x\sqrt{n})$. Với $z > 0$, $\frac{z}{1 + z^2} \varphi(z) \le 1 - \Phi(z) \le \frac{\varphi(z)}{z}$, với $\varphi(z) = e^{-z^2/2}/\sqrt{2\pi}$. Với $z = x\sqrt{n}$, logarit của cả hai cận đều là $-nx^2/2 + O(\log n)$. Vậy giới hạn là $-x^2/2 = -I(x)$.
3. Tại $x = s$, $g'(\theta) = s - \Lambda'(\theta) > 0$ với mọi $\theta$, vì $\Lambda'(\theta)$ là kỳ vọng của $\mu_\theta$, nhỏ hơn $s$ trừ khi $X_1 = s$ hầu chắc chắn. Vậy $g$ không có điểm cực đại, và không có phân phối nghiêng nào có kỳ vọng $s$. Bước 5 xử lý trường hợp này.
:::

::: answer chk:ldev-sanov
1. $H(\mu \mid \nu) = 0.5 \log\frac{0.5}{0.4} + 0.5 \log\frac{0.5}{0.6} = 0.020411$, lớn hơn một chút so với $H(\nu \mid \mu) = 0.020136$. Entropy tương đối không đối xứng.
2. $\binom{6}{2} = 15$. Năm kiểu có $\nu_1 = 0$ là $(0, \frac j4, \frac{4 - j}4)$ với $j = 0, \ldots, 4$.
3. Phân phối $(\frac{2}{15}, \ldots, \frac{2}{15}, \frac13)$. Các mặt $1$ đến $5$ đóng vai trò như nhau, nên chúng nên nhận cùng một khối lượng, và $\nu_6$ nên nhỏ nhất mà $\Gamma$ cho phép. @exr:ldev-sixes chứng minh điều này, với giá trị $0.082287$.
:::

::: answer chk:ldev-uses
1. $e^{-nI(x)}/p - 1 = 3.694$, nên cận là $\sqrt{3.694/10^6} = 0.0019$.
2. $\mathbb{E}[e^{RY_1}] = e^R$, nên @eq:ldev-lundberg trở thành $e^R - 1 = 2R$. Phương pháp chia đôi cho $R = 1.256$.
3. $\Lambda$ lồi, với $\Lambda'(0) = \mathbb{E}_0[X_1] = -H(\mu_0 \mid \mu_1)$ và $\Lambda'(1) = \mathbb{E}_1[X_1] = H(\mu_1 \mid \mu_0)$, trong đó $\mathbb{E}_1$ là kỳ vọng theo $\mu_1$. Các tiếp tuyến tại $0$ và $1$ nằm dưới $\Lambda$, nên với $0 \le t \le 1$, $\Lambda(t) \ge -tH(\mu_0 \mid \mu_1) \ge -H(\mu_0 \mid \mu_1)$ và $\Lambda(t) \ge -(1 - t) H(\mu_1 \mid \mu_0) \ge -H(\mu_1 \mid \mu_0)$. Vậy $C = -\min \Lambda$ không vượt quá cả hai.
:::

## Bài tập

::: solution exr:ldev-coin-rate
1. $I(0.05) = 0.05 \log\frac{0.05}{0.1} + 0.95 \log\frac{0.95}{0.9} = 0.016707$.
2. $0.05 \le m = 0.1$, nên $\mathbb{P}(S_{100} \le 5) \le e^{-1.6707} = 0.18812$. Cận này gấp khoảng $3.3$ lần giá trị chính xác $0.057577$. Thừa số đa thức mà cận bỏ qua là lớn với $n = 100$.
:::

::: solution exr:ldev-chernoff-100
1. $\operatorname{Var} S_{100} = 25$, nên bất đẳng thức Chebyshev cho $\mathbb{P}(S_{100} \ge 60) \le \mathbb{P}(\lvert S_{100} - 50 \rvert \ge 10) \le 25/100 = 0.25$. Cận Chernoff là $e^{-100 I(0.6)} = e^{-2.0136} = 0.13351$. Bất đẳng thức Hoeffding cho $e^{-2 \cdot 100 \cdot 0.1^2} = e^{-2} = 0.13534$. Giá trị chính xác là $0.028444$, nhỏ hơn cận Chernoff khoảng $4.7$ lần.
2. Theo @eq:ldev-hoeffding-rate với $a = 0$ và $b = 1$, $I(x) \ge 2(x - \frac12)^2$. Vậy $e^{-nI(x)} \le e^{-2n(x - 1/2)^2}$.
:::

::: solution exr:ldev-poisson-cgf
1. $N$ có phân phối của $S_{20}$ với các biến Poisson có kỳ vọng $1$, và $\{N \le 10\} = \{S_{20} \le 0.5 \cdot 20\}$. Tốc độ là $I(0.5) = 0.5 \log 0.5 - 0.5 + 1 = 0.153426$. Phần 2 của @thm:ldev-upper cho $\mathbb{P}(N \le 10) \le e^{-3.0685} = 0.04649$.
2. Cận này gấp $4.3$ lần giá trị chính xác $0.010812$.
:::

::: solution exr:ldev-exponential-rate
1. $\mathbb{E}[e^{\theta X}] = \int_0^\infty e^{(\theta - 1)y} \, dy = 1/(1 - \theta)$ với $\theta < 1$, và bằng $\infty$ với $\theta \ge 1$. Vậy $\Lambda(\theta) = -\log(1 - \theta)$ trên $D_\Lambda = (-\infty, 1)$. Với $x > 0$, $\Lambda'(\theta) = 1/(1 - \theta) = x$ cho $\theta = 1 - 1/x$, và $I(x) = x - 1 - \log x$. Với $x \le 0$, $I(x) = \infty$.
2. $0$ nằm trong phần trong của $D_\Lambda$ và $2 \ge m = 1$, nên phần 1 của @thm:ldev-upper cho $\mathbb{P}(S_n \ge 2n) \le e^{-nI(2)}$, với $I(2) = 1 - \log 2 = 0.306853$.
3. Lần đến thứ $n$ xảy ra sau thời điểm $2n$ đúng khi có nhiều nhất $n - 1$ lần đến rơi vào $[0, 2n]$. Vậy $\mathbb{P}(S_n \ge 2n) = \mathbb{P}(N \le n - 1)$ với $N$ là biến Poisson có kỳ vọng $2n$. Với $n = 10$, xác suất này là $0.0049954$, so với cận $0.04649$. Với $n = 100$, nó là $1.8439 \times 10^{-15}$, so với $4.7158 \times 10^{-14}$. Cận với $n = 10$ trùng với số trong @exr:ldev-poisson-cgf, vì $10 I_{\mathrm{Exp}}(2) = 10(1 - \log 2) = 20 I_{\mathrm{Poisson}}(0.5)$. Hai biến cố chỉ khác nhau ở chỗ $N \le 9$ hay $N \le 10$.
:::

::: solution exr:ldev-poisson-tilt
1. $\mu_\theta(\{k\}) = e^{\theta k} e^{-\lambda} \frac{\lambda^k}{k!} e^{-\lambda(e^\theta - 1)} = e^{-\lambda e^\theta} \frac{(\lambda e^\theta)^k}{k!}$.
2. Theo phần 1 của @prop:ldev-tilted-mean, $\Lambda'(\theta)$ là kỳ vọng của $\mu_\theta$, tức là $\lambda e^\theta$. Với $x > 0$, $\lambda e^\theta = x$ cho $\theta = \log(x/\lambda)$. Khi đó $I(x) = \theta x - \Lambda(\theta) = x \log(x/\lambda) - (x - \lambda)$.
3. $\mu_\theta(\{1\}) = pe^\theta / (1 - p + pe^\theta)$ và $\mu_\theta(\{0\}) = (1 - p)/(1 - p + pe^\theta)$.
:::

::: solution exr:ldev-rate-zero
1. $\mathbb{E}[X] = c \sum_k k^{-2} = c \pi^2 / 6 = 1.3684$. Với $\theta > 0$, các số hạng $c e^{\theta k} / k^3$ tiến tới $\infty$, nên tổng của chúng bằng $\infty$.
2. Chỉ các $\theta \le 0$ được tính trong @eq:ldev-rate. Với chúng, bất đẳng thức Jensen cho $\Lambda(\theta) \ge \theta m$, nên $\theta x - \Lambda(\theta) \le \theta(x - m) \le 0$ khi $x \ge m$. Giá trị tại $\theta = 0$ là $0$. Vậy $I(x) = 0$.
3. Mọi $X_i \ge 1 > 0$, nên $S_n \ge X_1$, và $\mathbb{P}(S_n \ge nx) \ge \mathbb{P}(X_1 = \lceil nx \rceil) = c / \lceil nx \rceil^3$. Đại lượng này chỉ giảm như một lũy thừa của $n$, nên $\frac1n \log \mathbb{P}(S_n \ge nx) \to 0$ với mỗi $x$. Không có cận $e^{-na}$ nào với $a > 0$ có thể đúng. Định lý cần $0$ nằm trong phần trong của $D_\Lambda$, còn ở đây $D_\Lambda = (-\infty, 0]$. Một số hạng lớn là cách rẻ nhất để có một tổng lớn.
:::

::: solution exr:ldev-type-count
1. $\binom{10 + 5}{5} = \binom{15}{5} = 3003$.
2. $\mathbb{P}(L_{10} = \nu) = \binom{10}{6} 2^{-10} = 0.20508$. Với $H(\nu \mid \mu) = I(0.6) = 0.020136$, các cận là $e^{-0.20136}/121 = 0.006757$ và $e^{-0.20136} = 0.81762$.
3. Một kiểu được xác định bởi $k - 1$ số đếm đầu tiên, mỗi số thuộc $\{0, \ldots, n\}$, nên có nhiều nhất $(n + 1)^{k - 1}$ kiểu. Trong chứng minh phần 3 của @prop:ldev-types-count, $\mathbb{P}^\nu(L_n = \nu)$ là số lớn nhất trong nhiều nhất $(n + 1)^{k - 1}$ số có tổng bằng $1$. Vậy nó ít nhất là $(n + 1)^{-(k - 1)}$, và cận dưới được cải thiện tới cùng lũy thừa đó.
:::

::: solution exr:ldev-sixes
1. Tách tổng trong $H(\nu \mid \mu)$ thành phần của mặt $6$ và phần còn lại. Với $\nu_a = (1 - s)\nu'_a$ và $\mu_a = \frac56 \cdot \frac15$,
$$ \sum_{a \le 5} \nu_a \log\frac{\nu_a}{1/6} = (1 - s) \sum_{a \le 5} \nu'_a \Big( \log\frac{\nu'_a}{1/5} + \log\frac{6(1 - s)}{5} \Big) , $$
đó chính là khẳng định.
2. Theo phần 1 của @prop:ldev-gibbs, số hạng cuối lớn hơn hoặc bằng $0$, với dấu bằng khi $\nu' = \mu'$. Vậy $\inf_\Gamma H = \inf_{s \ge 1/3} J(s)$ với $J(s) = s\log(6s) + (1 - s)\log\frac{6(1 - s)}{5}$. $J$ là hàm tốc độ Bernoulli với $p = \frac16$, hàm này tăng trên $[\frac16, 1]$, nên cận dưới đúng là $J(\frac13) = \frac13 \log 2 + \frac23 \log 0.8 = 0.082287$. Trên phần trong $\{\nu_6 > \frac13\}$, cận dưới đúng vẫn như vậy, vì $J$ liên tục. Vậy hai cận của @thm:ldev-sanov trùng nhau.
3. Số lần ra mặt sáu là tổng của $n$ biến Bernoulli với $p = \frac16$, nên định lý Cramér cho cùng giới hạn $-J(\frac13)$. Đây là @thm:ldev-contraction với $f(a) = \mathbf{1}\{a = 6\}$ thay cho $a$.
:::

::: solution exr:ldev-hoeffding-weak
1. $I(0.2) = 0.2 \log 2 + 0.8 \log\frac89 = 0.044403$, và $2(0.1)^2 = 0.02$.
2. Cận Cramér là $e^{-4.4403} = 0.011792$, và cận Hoeffding là $e^{-2} = 0.13534$. Giá trị chính xác là $0.0019786$. Cận Cramér nhỏ hơn cận Hoeffding $11.5$ lần.
3. $I(p) = I'(p) = 0$ và $I''(p) = 1/\Lambda''(\theta_p) = 1/(p(1 - p))$, theo công thức độ cong của @sec:ldev-legendre. Vậy $I(x) = (x - p)^2 / (2p(1 - p)) + O((x - p)^3)$, và tỉ số tiến tới $1/(4p(1 - p))$. Tỉ số này bằng $2.78$ với $p = 0.1$ và chỉ bằng $1$ khi $p = \frac12$. Cận Hoeffding chỉ dùng miền giá trị $[0, 1]$, nên nó phải đúng cho cả phương sai lớn nhất $\frac14$ trong miền đó.
:::

::: solution exr:ldev-geometric
1. $\mathbb{E}[e^{\theta X}] = \sum_k (e^\theta/2)^k = \frac{e^\theta/2}{1 - e^\theta/2}$ với $e^\theta < 2$, và bằng $\infty$ trong trường hợp còn lại. Vậy $\Lambda(\theta) = \theta - \log(2 - e^\theta)$ trên $D_\Lambda = (-\infty, \log 2)$.
2. Phân phối nghiêng là phân phối hình học với $\mathbb{P}_\theta(X = k) = (1 - q)^{k-1} q$, trong đó $1 - q = e^\theta/2$, và kỳ vọng của nó là $1/q$. Kỳ vọng $4$ đòi hỏi $q = \frac14$, nên $e^\theta = \frac32$. Khi đó $\Lambda(\theta) = \log\frac32 - \log\frac12 = \log 3$, và $I(4) = 4 \log\frac32 - \log 3 = \log\frac{27}{16} = 0.523248$.
3. $T_n > 4n$ nghĩa là $4n$ lần tung đầu tiên có ít hơn $n$ lần ra mặt ngửa. Hàm tốc độ của đồng xu cho $4 I_{\mathrm{coin}}(\frac14) = 4\big(\frac14 \log\frac12 + \frac34 \log\frac32\big) = \log\frac{27}{16}$, cùng một số. Theo @thm:ldev-cramer cho đồng xu, $\frac1n \log \mathbb{P}(T_n > 4n) \to -4 I_{\mathrm{coin}}(\frac14)$. Phân phối hình học có $D_\Lambda \ne \mathbb{R}$, nhưng @thm:ldev-upper vẫn cho $\mathbb{P}(T_n > 4n) \le e^{-nI(4)}$. Vậy $I(4) \le 4 I_{\mathrm{coin}}(\frac14)$. Bất đẳng thức ngược lại đến từ cận dưới của @thm:ldev-cramer. Bước 4 của chứng minh đó chỉ dùng phân phối nghiêng tại $\theta = \log\frac32$, nằm trong $D_\Lambda$, nên nó áp dụng được cho phân phối hình học gần $x = 4$. Như trong phần 2 của định lý, áp dụng cho các cửa sổ nhỏ phía trên $4$, nó cho $\liminf_n \frac1n \log \mathbb{P}(T_n > 4n) \ge -I(4)$. Ngưỡng $n - 1$ thay cho $n$ không thay đổi gì: $\mathbb{P}(S_{4n} = n) = \frac{3n + 1}{n} \mathbb{P}(S_{4n} = n - 1)$, nên hai đuôi khác nhau một thừa số không quá $5$. Cả hai số đều là số mũ của cùng các xác suất, nên chúng phải bằng nhau, và cận Chernoff cho $T_n$ có số mũ chính xác. Với $n = 10$, giá trị chính xác là $3.3977 \times 10^{-4}$, còn cận $e^{-10 I(4)}$ là $0.0053403$.
:::

::: solution exr:ldev-cycles
1. Do tính độc lập, $\mathbb{E}[e^{\theta K_n}] = \prod_{j \le n} \big(1 + (e^\theta - 1)/j\big) \le \prod_j \exp\big((e^\theta - 1)/j\big)$, vì $1 + u \le e^u$.
2. Theo bất đẳng thức Markov, với $\theta \ge 0$, $\mathbb{P}(K_n \ge aH_n) \le \exp\big(-\theta a H_n + (e^\theta - 1)H_n\big)$. Chọn $\theta = \log a \ge 0$ ta được khẳng định. Số mũ $a \log a - a + 1$ là hàm tốc độ của phân phối Poisson có kỳ vọng $1$, nên $K_n$ lệch nhiều nhất như một biến Poisson có kỳ vọng $H_n$.
3. $H_{1000} = 7.48547$, và $2H_{1000} = 14.97$, nên biến cố là $K_{1000} \ge 15$. Cận là $e^{-7.48547 \cdot 0.386294} = 0.055488$, gấp khoảng $12$ lần giá trị chính xác $0.0046183$. Với $n = 100$, cận là $0.13481$ và $\mathbb{P}(K_{100} \ge 11) = 0.0059137$. Tốc độ đúng trên thang $H_n$, nhưng $H_n$ tăng chậm đến mức các thừa số đa thức chiếm ưu thế.
:::

::: solution exr:ldev-window
1. Gọi $A$ là cửa sổ. Như trong Bước 4, $\mathbb{P}(A) \ge e^{-nI(x) - n\lvert\theta\rvert\delta} \, \mathbb{P}_\theta(A)$. Theo $\mathbb{P}_\theta$, $S_n$ có kỳ vọng $nx$ và phương sai $n\Lambda''(\theta)$, nên bất đẳng thức Chebyshev cho $\mathbb{P}_\theta(A^c) \le n\Lambda''(\theta)/(n\delta)^2$.
2. $\theta = \log 1.5 = 0.405465$ và $\Lambda''(\theta) = 0.6 \cdot 0.4 = 0.24$. Cận là $e^{-100(0.020136 + 0.020273)} (1 - 0.96) = 0.00070328$, so với giá trị chính xác $\mathbb{P}(56 \le S_{100} \le 64) = 0.13387$.
3. Phần bên trái của cửa sổ, gần $S_n = 0.55n$, có khả năng xảy ra cao hơn nhiều so với phần gần $0.6n$, vì $I(0.55) = 0.005008$ nhỏ hơn nhiều so với $I(0.6)$. Cận chỉ nhìn vào tâm $0.6n$ và trả thừa số $e^{-n\lvert\theta\rvert\delta}$ cho độ rộng. Với $n = 1000$, cận là $2.55 \times 10^{-18}$ và giá trị chính xác là $6.96 \times 10^{-4}$. Trong chứng minh của @thm:ldev-cramer, điều này không quan trọng, vì $\delta \to 0$.
:::

::: solution exr:ldev-gibbs-die
1. $H(\nu \mid \mu) = \sum_a \nu_a \log \nu_a + \sum_a \nu_a \log 6 = -h(\nu) + \log 6$.
2. Cực đại hóa $h$ tương đương với cực tiểu hóa $H(\cdot \mid \mu)$. Theo @thm:ldev-contraction với $x = 4$, giá trị nhỏ nhất trong các phân phối có kỳ vọng $4$ chỉ đạt tại phân phối nghiêng $\mu_\theta$ với $\theta = 0.174629$, và giá trị đó là $0.043253$. Vậy entropy lớn nhất là $\log 6 - 0.043253 = 1.748506$.
3. Với $\mu$ đều trên $A$, $h(\nu) = \log\lvert A \rvert - H(\nu \mid \mu)$. Đặt $\Lambda(\beta) = \log \sum_a \mu_a e^{\beta f(a)}$. Như trong Bước 4 của chứng minh @thm:ldev-cramer, áp dụng cho phân phối của $f$ theo $\mu$, tồn tại một $\beta$ với $\Lambda'(\beta) = c$. Khi đó @eq:ldev-gibbs cho $H(\nu \mid \mu) = \beta c - \Lambda(\beta) + H(\nu \mid \mu_\beta)$ với mỗi $\nu$ có $\sum_a \nu_a f(a) = c$. Đại lượng này nhỏ nhất, và $h$ lớn nhất, chỉ khi $\nu = \mu_\beta$, phân phối có các khối lượng tỉ lệ với $e^{\beta f(a)}$. Trong vật lý thống kê, $\mu_\beta$ là phân phối Gibbs với nghịch đảo nhiệt độ $\beta$.
:::

::: solution exr:ldev-sanov-empty-interior
1. $L_n$ chỉ nhận giá trị hữu tỉ, và $1/\sqrt2$ là số vô tỉ, nên $\mathbb{P}(L_n \in \Gamma_1) = 0$, và $\frac1n \log \mathbb{P}(L_n \in \Gamma_1) = -\infty$. Cận dưới đúng của $H$ trên $\Gamma_1$ là $I(1/\sqrt2) = 0.088425$, một số hữu hạn. Vậy cận trên vẫn thỏa mãn nhưng không đạt được dấu bằng. Cận dưới $-\inf_{\Gamma_1^\circ} H = -\infty$ là chặt, vì phần trong rỗng.
2. $\mathbb{P}(L_{2m} = (\frac12, \frac12)) = \binom{2m}{m} 4^{-m}$. Đây là số lớn nhất trong $2m + 1$ khối lượng nhị thức có tổng bằng $1$, nên nó nằm giữa $1/(2m + 1)$ và $1$. Khi đó $\frac1{2m} \log$ của nó tiến tới $0$, tức là $-H(\mu \mid \mu)$.
3. Với một tập có phần trong rỗng, giới hạn có thể là $-\inf_\Gamma H$, như với $\Gamma_2$, hoặc $-\infty$, như với $\Gamma_1$. Định lý Sanov không phân định giữa hai khả năng này, và nó không thể làm vậy, vì nó chỉ dùng cận dưới đúng.
:::

::: solution exr:ldev-cramer1938
Cramér yêu cầu hàm sinh mômen hữu hạn gần $0$, và phân phối có một phần có mật độ. Chứng minh của ông dùng phân phối nghiêng, về sau được gọi là phân phối liên hợp. Định lý chính của ông so sánh $\mathbb{P}(S_n > mn + x\sigma\sqrt n)$ với đuôi chuẩn $1 - \Phi(x)$ khi $x \to \infty$ với $x = o(\sqrt n)$. Tỉ số là $\exp\big(\frac{x^3}{\sqrt n} \lambda(\frac{x}{\sqrt n})\big)\big(1 + O(\frac{x + 1}{\sqrt n})\big)$, với một chuỗi lũy thừa $\lambda$ nay mang tên ông. Vậy xấp xỉ chuẩn đúng khi $x^3/\sqrt n \to 0$ và sai khi $x$ có bậc $n^{1/6}$ hoặc lớn hơn. Với một độ lệch bậc $n$, cùng phương pháp đó cho $\frac1n \log \mathbb{P}(S_n \ge na) \to -I(a)$, chính là giới hạn của @thm:ldev-cramer. Chứng minh của ông nghiêng phân phối tới điểm $x$ và áp dụng một định lý giới hạn trung tâm tinh chỉnh cho tổng đã nghiêng, như trong Bước 4.
:::

::: solution exr:ldev-sanov1957
Sanov làm việc với hàm phân phối thực nghiệm của một mẫu số thực, và với các tập hàm phân phối. Tốc độ của ông là $\int \log\frac{dG}{dF} \, dG$, entropy tương đối của @def:ldev-relative-entropy, và ông chứng minh rằng xác suất của một tập là $e^{-n \inf H + o(n)}$ với các tập đủ chính quy. Trường hợp hữu hạn là cốt lõi của chứng minh. Giá trị của hàm phân phối thực nghiệm tại hữu hạn điểm có phân phối đa thức, và phép đếm của @prop:ldev-types-count áp dụng được cho chúng. Khi đó một giới hạn theo các tập điểm ngày càng mịn cho tốc độ tổng quát.
:::

::: solution exr:ldev-tilted-sim
1. Với $10^4$ lần chạy, chương trình Go cho, với $n = 500$: $4.6189 \times 10^{-6}$ (sai số tương đối $0.093$), $4.5779 \times 10^{-6}$ ($0.022$), $5.0467 \times 10^{-6}$ ($0.084$) và $3.8146 \times 10^{-8}$ ($0.80$) với $q = 0.55, 0.6, 0.65, 0.7$. Với $n = 1000$: $1.5342 \times 10^{-10}$ ($0.38$), $1.3758 \times 10^{-10}$ ($0.026$), $1.9693 \times 10^{-10}$ ($0.35$) và $8.0791 \times 10^{-20}$ ($0.58$).
2. $q = 0.6$ tốt nhất với cả hai giá trị của $n$, và ưu thế này tăng theo $n$. Như phần thảo luận sau @prop:ldev-importance cho thấy, phép nghiêng $q = x$ là phép nghiêng duy nhất mà với nó phương sai tương đối tăng chậm hơn hàm mũ. Với $q = 0.55$, các lần trúng là những lần chạy đạt tới $0.6n$, và trọng số của chúng phân tán mạnh. Với $q = 0.65$, phần lớn các lần chạy đều trúng, nhưng trọng số $W$ tại $S_n = 0.6n$ lớn, và những lần chạy đó hiếm.
3. Với $q = 0.7$ và $n = 500$, một lần chạy rơi gần $S_n = 300$ với xác suất khoảng $10^{-5}$. Những lần chạy này mang gần như toàn bộ xác suất $p$, nhưng không lần nào xuất hiện trong $10^4$ lần chạy. Ước lượng chỉ dùng các lần chạy có $S_n$ gần $350$, với trọng số rất nhỏ. Sai số tương đối được ước lượng từ chính các lần chạy đó, nên nó bỏ lỡ cùng những lần chạy hiếm ấy và quá nhỏ. Một sai số được báo cáo chỉ đáng tin nếu các lần chạy thấy được những biến cố quan trọng.
:::

::: solution exr:ldev-lean
Hàm sinh mômen của tổng là một lũy thừa, do tính độc lập và các phân phối bằng nhau. Khi đó cận Chernoff của Mathlib hoàn tất chứng minh:

```lean
open MeasureTheory ProbabilityTheory Real Finset

example {Ω : Type*} {mΩ : MeasurableSpace Ω} {μ : Measure Ω} [IsProbabilityMeasure μ]
    {X : ℕ → Ω → ℝ} (hmeas : ∀ i, Measurable (X i)) (hindep : iIndepFun X μ)
    (hident : ∀ i, IdentDistrib (X i) (X 0) μ μ) (n : ℕ) (x t : ℝ) (ht : 0 ≤ t)
    (hint : Integrable (fun ω ↦ exp (t * ∑ i ∈ range n, X i ω)) μ) :
    μ.real {ω | n * x ≤ ∑ i ∈ range n, X i ω} ≤ exp (-t * (n * x)) * mgf (X 0) μ t ^ n := by
  have hsum : mgf (∑ i ∈ range n, X i) μ t = mgf (X 0) μ t ^ n := by
    rw [hindep.mgf_sum hmeas, Finset.prod_congr rfl
      (fun i _ ↦ mgf_congr_of_identDistrib (X i) (X 0) (hident i) t), prod_const, card_range]
  have h := measure_ge_le_exp_mul_mgf (X := ∑ i ∈ range n, X i) (μ := μ) (n * x) ht
    (by simpa only [Finset.sum_apply] using hint)
  rw [hsum] at h
  simpa only [Finset.sum_apply] using h
```
:::
