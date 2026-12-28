---
title: "Tổng điều hòa"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/05-melh-sums.md
source_hash: "c648399b"
translator: agent
reviewed_by: ""
---

## Một tích cho một tổng các phép co giãn

Cho $g$ là một hàm trên $(0, \infty)$, và cho $\lambda_k \in \mathbb{C}$ và $\mu_k > 0$ với $k$ thuộc một tập hữu hạn hoặc đếm được. Tổng
$$ G(x) = \sum_k \lambda_k \, g(\mu_k x) $$ {#eq:melh-harmonic-sum}
là một **tổng điều hòa** (harmonic sum) với *hàm cơ sở* $g$, các *biên độ* $\lambda_k$ và các *tần số* $\mu_k$. Tổng $D(x)$ của @sec:melh-opening có $g(x) = e^{-x}$, $\lambda_n = d(n)$ và $\mu_n = n$. Biến đổi Mellin tách $g$ khỏi các số $\lambda_k$ và $\mu_k$. Các số này đi vào một chuỗi Dirichlet.

::: theorem thm:melh-harmonic (Biến đổi của một tổng điều hòa) {lean="none: Mathlib có biến đổi của một tổng các hàm mũ; trường hợp hàm cơ sở tổng quát sẽ có cùng với tệp Lean của tập này"}
Cho $g$ khả tích địa phương trên $(0, \infty)$, và cho $\sigma$ là một số thực với
$$ \int_0^\infty |g(x)| \, x^{\sigma - 1} \, dx < \infty , \qquad \sum_k |\lambda_k| \, \mu_k^{-\sigma} < \infty . $$ {#eq:melh-harmonic-condition}

1. Chuỗi @eq:melh-harmonic-sum hội tụ tuyệt đối với hầu hết mọi $x > 0$, và $G^*(s)$ hội tụ tuyệt đối với $\operatorname{Re} s = \sigma$. Tại đó
$$ G^*(s) = \Lambda(s) \, g^*(s) , \qquad \Lambda(s) = \sum_k \lambda_k \, \mu_k^{-s} . $$ {#eq:melh-harmonic}
2. Nếu ngoài ra $g$ liên tục và $|g(x)| \le C x^{-\sigma}$ với mọi $x > 0$, thì chuỗi hội tụ tuyệt đối với mọi $x > 0$, và $G$ liên tục.
:::

::: proof
*Phần 1.* Phép thế $y = \mu_k x$ cho $\int_0^\infty |g(\mu_k x)| \, x^{\sigma - 1} \, dx = \mu_k^{-\sigma} \int_0^\infty |g(y)| \, y^{\sigma - 1} \, dy$. Vậy theo @thm:fub-tonelli
$$ \int_0^\infty \sum_k |\lambda_k \, g(\mu_k x)| \, x^{\sigma - 1} \, dx = \sum_k |\lambda_k| \, \mu_k^{-\sigma} \int_0^\infty |g(y)| \, y^{\sigma - 1} \, dy < \infty . $$
Do đó chuỗi hội tụ tuyệt đối hầu khắp nơi. Theo @thm:fub-fubini, ta có thể lấy tích phân theo từng số hạng, và quy tắc cho $g(\mu_k x)$ dẫn tới @eq:melh-harmonic.

*Phần 2.* Với $x \ge \alpha > 0$ ta có $|\lambda_k \, g(\mu_k x)| \le C \, |\lambda_k| \, \mu_k^{-\sigma} \max(\alpha^{-\sigma}, x^{-\sigma})$. Vậy trên mỗi khoảng $[\alpha, \beta]$, chuỗi có một chuỗi trội hội tụ, và tổng của chuỗi liên tục.
:::

Nếu các điều kiện đúng với mọi $\sigma$ trong một khoảng $(a, b)$, thì dải $a < \operatorname{Re} s < b$ nằm trong dải cơ bản của $G$. Khi đó @thm:melh-converse áp dụng được cho $G$, nếu tích $\Lambda(s) g^*(s)$ đủ nhỏ trên các đường thẳng đứng. Với $\mu_n = n$ và $\lambda_n = 1$ ta có $\Lambda = \zeta$, và @exr:psum-zeta-general của N8 xét trường hợp này cho các hàm Schwartz chẵn.

Cận cho $\zeta$ đến từ Chương 2. Với mỗi số nguyên $m \ge 1$ có một hằng số $K_m$ sao cho
$$ |\zeta(s)| \le K_m \, |s|^{2m} \qquad \text{với } \tfrac32 - 2m \le \operatorname{Re} s \le 2 , \; |\operatorname{Im} s| \ge 1 . $$ {#eq:melh-zeta-bound}
Ta lấy @thm:eums-zeta với $N = 1$. Tổng thứ nhất là tổng rỗng. Các số hạng $\frac12$ và $\frac{1}{s - 1}$ có môđun không vượt quá 1. Các tích $(s)_{2j-1}$ và $(s)_{2m}$ là những đa thức theo $s$ có bậc không vượt quá $2m$, và $|s| \ge 1$. Trong tích phân, $|\tilde B_{2m}(x) \, x^{-s-2m}| \le |B_{2m}| \, x^{-3/2}$ theo @eq:eums-bernoulli-size. Vậy mọi số hạng đều không vượt quá một hằng số nhân với $|s|^{2m}$.

## Các tổng theo ước

::: proposition prop:melh-divisors (Tổng theo các ước) {lean="none: Mathlib không có khai triển tại 0 của một chuỗi Lambert"}
Khi $x \to 0+$,
$$ \sum_{n=1}^\infty d(n) \, e^{-nx} = \frac{\gamma - \ln x}{x} + \frac14 - \frac{x}{144} + O(x^3) . $$ {#eq:melh-divisors}
:::

::: proof
Đặt $g(x) = e^{-x}$, $\lambda_n = d(n)$, $\mu_n = n$. Với mỗi $\sigma > 1$, cả hai điều kiện của @thm:melh-harmonic đều được thỏa mãn, và $e^{-x} \le C_\sigma x^{-\sigma}$. Vậy $D$ liên tục, và $D^*(s) = \Gamma(s) \zeta(s)^2$ với $\operatorname{Re} s > 1$, như trong @eq:melh-divisor-transform. Hàm $\Gamma(s) \zeta(s)^2$ phân hình trên cả mặt phẳng. Ta kiểm tra các điều kiện của @thm:melh-converse với $M = \frac72$ và $c = 2$.

*Các cực điểm.* Trong $-\frac72 \le \operatorname{Re} s \le 2$, các cực điểm chỉ có thể là $1$, $0$, $-1$, $-2$ và $-3$. Không có cực điểm nào trên đường thẳng $\operatorname{Re} s = -\frac72$. Tại $s = -2$ không có cực điểm, vì $\zeta(s)^2$ có một không điểm ở đó.

*Độ lớn.* Theo @eq:melh-zeta-bound với $m = 3$, ta có $|\zeta(s)|^2 \le K_3^2 \, |s|^{12}$ với $-\frac72 \le \operatorname{Re} s \le 2$ và $|t| \ge 1$, trong đó $t = \operatorname{Im} s$. Theo @cor:eums-vertical, $|\Gamma(s)| \le K |t|^{3/2} e^{-\pi|t|/2}$ trong cùng miền này. Tích không vượt quá một hằng số nhân với $|s|^{-2}$.

Vậy $D(x)$ là tổng các thặng dư tại $1$, $0$, $-1$ và $-3$ cộng với $O(x^{7/2})$. Ba thặng dư đầu có trong @sec:melh-opening. Thặng dư cuối cùng là $-\frac{x^3}{86400}$, và cùng với sai số, thặng dư này là $O(x^3)$.
:::

Với $M$ lớn hơn ta được nhiều số hạng hơn. Với $j \ge 1$, cực điểm tại $1 - 2j$ cho số hạng $-\frac{1}{(2j - 1)!} \big( \frac{B_{2j}}{2j} \big)^2 x^{2j-1}$, do $\zeta(1 - 2j) = -\frac{B_{2j}}{2j}$. Với mỗi $x$ cố định, các số hạng này tiến tới $\infty$ về môđun, vì $|B_{2j}|$ tăng như $\frac{2 \, (2j)!}{(2\pi)^{2j}}$. Vậy tổng của tất cả các thặng dư phân kỳ. Khai triển này là khai triển tiệm cận, theo nghĩa của @def:asxp-expansion, và @thm:melh-converse chỉ cho khai triển này với từng $M$ hữu hạn.

::: example ex:melh-theta (Một tổng với hai số hạng)
Đặt $G(x) = \sum_{n \ge 1} e^{-n^2 x}$. Ở đây $g(x) = e^{-x}$, $\lambda_n = 1$ và $\mu_n = n^2$, nên $\Lambda(s) = \zeta(2s)$ và
$$ G^*(s) = \Gamma(s) \, \zeta(2s) \qquad (\operatorname{Re} s > \tfrac12) . $$
Thừa số $\zeta(2s)$ có một cực điểm tại $\frac12$ với thặng dư $\frac12$. Thừa số $\Gamma(s)$ có các cực điểm tại $0, -1, -2, \dots$, nhưng $\zeta(-2) = \zeta(-4) = \dots = 0$, nên chỉ còn lại $s = 0$. Các cận cũng như trong chứng minh vừa rồi, với mỗi $M$. Với $\Gamma(\frac12) = \sqrt\pi$ và $\zeta(0) = -\frac12$, ta được
$$ \sum_{n=1}^\infty e^{-n^2 x} = \frac12 \sqrt{\frac{\pi}{x}} - \frac12 + O(x^M) \qquad \text{với mỗi } M > 0 . $$ {#eq:melh-theta}
Mọi số hạng tiếp theo đều bằng 0. Với $x = \frac12$, tổng là $0.7533141440$, còn hai số hạng cho $0.7533141373$. Công thức biến đổi của hàm theta (@prop:gz-theta) cho biết còn thiếu gì: với $\theta(\frac x\pi) = 1 + 2 G(x)$, sai số là $\sqrt{\pi/x} \, \sum_{n \ge 1} e^{-\pi^2 n^2/x}$. Với $x = \frac12$, sai số này là $6.7 \cdot 10^{-9}$. Sai số ấy nhỏ hơn mọi lũy thừa của $x$, và không cực điểm nào có thể cho thấy sai số ấy.
:::

*Các hàm cắt trơn.* Số $-\frac{1}{12}$ trong @thm:smby-smooth-cutoff có cùng nguồn gốc ấy. Cho $\eta$ là một hàm trơn có giá compact trên $[0, \infty)$ với $\eta(0) = 1$, và đặt $x = \frac1N$. Tổng $\sum n \, \eta(nx)$ có biến đổi $\zeta(s - 1) \, \eta^*(s)$ với $\operatorname{Re} s > 2$. Cực điểm của $\zeta(s - 1)$ tại 2 cho $\eta^*(2) \, x^{-2} = N^2 \int_0^\infty y \, \eta(y) \, dy$. Theo @thm:melh-direct, tại $s = -k$ hàm $\eta^*$ có một cực điểm đơn với thặng dư $\frac{\eta^{(k)}(0)}{k!}$. Vậy cực điểm tại $0$ cho $\zeta(-1) = -\frac{1}{12}$, cực điểm tại $-1$ cho $\zeta(-2) \, \eta'(0) \, x = 0$, và cực điểm tại $-2$ cho $\zeta(-3) \, \frac{\eta''(0)}{2} \, x^2 = \frac{\eta''(0)}{240 N^2}$. Đó là các số hạng của định lý trong Chương 3. Mỗi số hạng ứng với một cực điểm.

## Một tổng dao động

Các cực điểm trên một đường thẳng đứng cho một số hạng không giảm về 0 và cũng không hội tụ.

::: example ex:melh-binary (Một tổng nhị phân)
Cho $x > 0$ và đặt
$$ B(x) = \sum_{k=0}^\infty \big( 1 - e^{-x/2^k} \big) . $$ {#eq:melh-binary-sum}
Khoảng $\log_2 x$ số hạng gần bằng 1, nên $B(x)$ tăng như $\log_2 x = \frac{\ln x}{\ln 2}$. Ta muốn biết phần còn lại khi $x \to \infty$.

*Biến đổi.* Đặt $g(x) = 1 - e^{-x}$. Vì $0 \le g(x) \le \min(1, x)$, biến đổi của $g$ hội tụ với $-1 < \operatorname{Re} s < 0$. Hàm $x g'(x) = x e^{-x}$ có biến đổi $\Gamma(s + 1)$, nên $g^*(s) = -\frac{\Gamma(s + 1)}{s} = -\Gamma(s)$. Với $\mu_k = 2^{-k}$ ta có $\Lambda(s) = \sum_{k \ge 0} 2^{ks} = \frac{1}{1 - 2^s}$ với $\operatorname{Re} s < 0$. Theo @thm:melh-harmonic, $B$ liên tục (lấy $\sigma = -\frac12$ trong phần 2, vì $\min(1, x) \le x^{1/2}$) và
$$ B^*(s) = -\frac{\Gamma(s)}{1 - 2^s} \qquad (-1 < \operatorname{Re} s < 0) . $$
Vì $B$ liên tục và $B^*$ giảm theo hàm mũ trên $\operatorname{Re} s = -\frac12$, ta có thể áp dụng @thm:melh-inversion trên đường thẳng này.

*Các cực điểm.* Với $x \to \infty$, ta dời đường thẳng về bên phải, đến $\operatorname{Re} s = 1$. Mẫu số bằng 0 tại các điểm $\chi_j = \frac{2\pi i j}{\ln 2}$ với $j \in \mathbb{Z}$. Có vô hạn điểm như vậy, nên không thể áp dụng @thm:melh-converse nguyên dạng. Nhưng ta có thể chọn các cạnh ngang của hình chữ nhật ở chính giữa hai cực điểm, tại $\operatorname{Im} s = \pm \frac{(2n + 1)\pi}{\ln 2}$. Ở đó $2^s = -2^{\operatorname{Re} s}$, nên $|1 - 2^s| > 1$, và thừa số $\Gamma(s)$ làm cho các tích phân trên các cạnh này tiến tới 0 khi $n \to \infty$. Tổng các thặng dư hội tụ tuyệt đối, vì $|\Gamma(\chi_j)|$ giảm theo hàm mũ khi $|j|$ tăng (@cor:eums-vertical).

*Các thặng dư.* Tại $s = 0$ ta có $1 - 2^s = -s \ln 2 \, (1 + \frac{s \ln 2}{2} + O(s^2))$ và $\Gamma(s) = \frac1s - \gamma + O(s)$. Vậy $B^*(s) x^{-s}$ là
$$ \frac{1}{\ln 2} \cdot \frac{1}{s^2} \Big( 1 - \gamma s - \frac{s \ln 2}{2} - s \ln x + O(s^2) \Big) , $$
và thặng dư là $-\log_2 x - \frac{\gamma}{\ln 2} - \frac12$. Tại $\chi_j$ với $j \ne 0$, mẫu số có đạo hàm $-\ln 2$, và thặng dư là $\frac{1}{\ln 2} \Gamma(\chi_j) \, x^{-\chi_j}$ với $x^{-\chi_j} = e^{-2\pi i j \log_2 x}$.

*Tích phân trên* $\operatorname{Re} s = 1$. Ở đây $-\frac{1}{1 - 2^s} = \sum_{k \ge 1} 2^{-ks}$, và @eq:melh-exp-line đưa tích phân về $\sum_{k \ge 1} e^{-2^k x}$. Ta có thể đổi thứ tự của tổng và tích phân, vì $\sum_k 2^{-k} \int |\Gamma(1 + it)| \, dt < \infty$. Khi đường thẳng dời về bên phải, các thặng dư mang dấu trừ. Với mọi $x > 0$
$$ B(x) = \log_2 x + \frac{\gamma}{\ln 2} + \frac12 + P(\log_2 x) + \sum_{k=1}^\infty e^{-2^k x} , \qquad P(v) = -\frac{1}{\ln 2} \sum_{j \ne 0} \Gamma(\chi_j) \, e^{-2\pi i j v} . $$ {#eq:melh-binary}
Hàm $P$ có chu kỳ 1 và giá trị trung bình 0. Hàm này không hằng, vì $\Gamma$ không có không điểm, nhưng nhỏ: $|P(v)| < 1.58 \cdot 10^{-6}$. @fig:melh-periodic cho thấy hàm này.
:::

::: figure fig:melh-periodic {fig=n23-melh-periodic width=0.85}
Hiệu $B(x) - \log_2 x - \frac{\gamma}{\ln 2} - \frac12$ với $16 \le x \le 128$, vẽ theo $\log_2 x$. Một chu kỳ ứng với một thừa số 2 của $x$. Biên độ là $1.57 \cdot 10^{-6}$. Các điểm được tính từ tổng @eq:melh-binary-sum, còn đường cong là số hạng của $P$ có $j = \pm 1$.
:::

Tổng này có một ý nghĩa trong xác suất. Giả sử số người chơi là một biến Poisson có trung bình $x$, và mỗi người chơi tung một đồng xu cân đối cho đến khi ra mặt sấp lần đầu. Số người chơi có nhiều hơn $k$ lần tung có phân phối Poisson với trung bình $x/2^k$. Vậy ván chơi dài nhất có nhiều hơn $k$ lần tung với xác suất $1 - e^{-x/2^k}$, và $B(x)$ là độ dài trung bình của ván này.

::: pitfall pit:melh-limit (Một bảng cho thấy một giới hạn)
Với $x = 10$, $100$ và $1000$, hiệu $B(x) - \log_2 x$ là $1.332747$, $1.332745$ và $1.332747$. Người ta sẽ viết rằng hiệu này tiến tới $1.33275$. Hiệu này không có giới hạn. Bảng không thể cho thấy điều đó, vì số hạng dao động có cỡ $10^{-6}$. Các cực điểm của $B^*$ trên đường thẳng $\operatorname{Re} s = 0$ cho thấy điều đó ngay lập tức.
:::

::: check chk:melh-sums
1. Tìm $G^*$ đối với $G(x) = \sum_{n \ge 1} (-1)^{n-1} e^{-nx}$. Còn lại những cực điểm nào, và dạng đóng của $G(x)$ là gì?
2. Gọi $\sigma(n)$ là tổng các ước của $n$. Chỉ ra rằng $\sum \sigma(n) e^{-nx} = \frac{\pi^2}{6x^2} - \frac{1}{2x} + \frac{1}{24} + O(x^M)$ với mỗi $M$. Dùng $\sum \sigma(n) n^{-s} = \zeta(s) \zeta(s - 1)$.
3. Thay 2 bằng 10 trong @eq:melh-binary-sum. Số hạng dao động lớn hơn hay nhỏ hơn?
:::
