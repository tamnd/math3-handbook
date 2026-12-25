---
title: "Ba ứng dụng"
source: content/T3-analytic-number-theory/09-exponential-sums/05-anex-uses.md
source_hash: "ae0631db"
translator: agent
reviewed_by: ""
---

Các tiêu chuẩn đạo hàm cho kết quả trong ba bài toán.

## Hàm zeta trên đường tới hạn

::: theorem thm:anex-zeta-half (Số mũ một phần sáu)
Với $t \ge 2$
$$ \zeta(\tfrac12 + it) = O(t^{1/6} \log t) . $$ {#eq:anex-zeta-half}
:::

::: proof
*Bước 1: một tổng hữu hạn.* Lấy $x = t$ trong @lem:anzf-approximation. Số hạng $\frac{x^{1 - s}}{s - 1}$ không vượt quá $t^{1/2} \cdot t^{-1} \le 1$, và sai số là $O(t^{-1/2})$. Vậy $\zeta(\frac12 + it) = \sum_{n \le t} n^{-1/2 - it} + O(1)$. Cắt tổng này thành số hạng $n = 1$ và các khối $N < n \le \min(2N, t)$ với $N = 1, 2, 4, \dots$ Có $O(\log t)$ khối.

*Bước 2: một khối.* Thừa số $n^{-1/2}$ giảm và không vượt quá $N^{-1/2}$. Theo phép lấy tổng từng phần, mỗi khối không vượt quá $N^{-1/2} \max_M |\sum_{N < n \le M} n^{-it} |$ với $M \le 2N$. Các đạo hàm của pha có trong @ex:anex-zeta-block. Với $N \le t^{2/3}$, ta dùng @thm:anex-third-derivative với $\lambda = \frac{t}{8\pi N^3}$ và $R = 8$. Khối này là $O( N^{1/2} \lambda^{1/6} + \lambda^{-1/6} ) = O( t^{1/6} + N^{1/2} t^{-1/6} ) = O(t^{1/6})$. Với $t^{2/3} < N \le t$, ta dùng @thm:anex-second-derivative với $\lambda = \frac{t}{8\pi N^2}$ và $R = 4$. Khối này là $O( N^{1/2} \lambda^{1/2} + N^{-1/2} \lambda^{-1/2} ) = O( t^{1/2} N^{-1/2} + N^{1/2} t^{-1/2} ) = O(t^{1/6})$. Cộng $O(\log t)$ khối này lại.
:::

Tại $t = 10^5$, ta có $|\zeta(\frac12 + it)| = 5.880$ và $t^{1/6} = 6.813$. Bourgain chứng minh cận $O_\varepsilon(t^{13/84 + \varepsilon})$ với mỗi $\varepsilon > 0$ [@bourgain2017]. Giả thuyết Lindelöf nói rằng mọi số mũ $\varepsilon > 0$ đều đạt được (@fig:anex-exponents).

::: figure fig:anex-exponents {fig=t3-anex-exponents width=0.9}
Các số mũ $\mu$ với $\zeta(\frac12 + it) = O_\varepsilon(t^{\mu + \varepsilon})$: số $\frac14$ theo tính lồi, số $\frac16$ theo @thm:anex-zeta-half, và số $\frac{13}{84} = 0.1548$ của Bourgain. Giả thuyết Lindelöf là điểm 0.
:::

## Một miền rộng hơn không chứa không điểm

Gần đường thẳng $\sigma = 1$, các khối ngắn cũng quan trọng như các khối dài. Với $N = t^{1/u}$ khi $u$ lớn, ta cần một tiêu chuẩn đạo hàm có cấp $k$ lớn.

::: lemma lem:anex-dyadic-power (Các khối ngắn)
Cho $2 \le N \le t$ và $N < N' \le 2N$ với các số nguyên $N$ và $N'$. Đặt $u = \frac{\log t}{\log N}$, nên $u \ge 1$. Khi đó
$$ \Big|\sum_{N < n \le N'} n^{-it} \Big| \le 52 \, N^{1 - 2^{-u - 2}} . $$ {#eq:anex-dyadic-power}
:::

::: proof
Đặt $k = \lfloor u \rfloor + 2$ và $K = 2^{k - 1}$, nên $k \ge 3$ và $1 < k - u \le 2$. Với $f(x) = -\frac{t}{2\pi} \log x$ trên $[N, 2N]$, ta dùng @thm:anex-kth-derivative với $\lambda = \frac{(k - 1)! \, t}{2\pi (2N)^k}$ và $R = 2^k$. Vì $t = N^u$, ta có $\lambda \le (k - 1)! \, N^{-1}$ và $\frac1\lambda \le 2\pi \, 2^k \, N^2$. Cả $(k - 1)!$ và $2\pi \, 2^k$ đều không vượt quá $4^{K - 1}$ (với $k = 3$, các số này là 2, 50.3 và 64). Vậy căn bậc $2K - 2$ của chúng không vượt quá 2. Hơn nữa $R^{2/K} = 2^{2k/K} \le 2^{3/2} \le 3$. Định lý cho cận $36 N^{1 - \frac{1}{2K - 2}} + 16 N^{1 - \frac 2K + \frac{1}{K - 1}}$. Ở đây $\frac2K - \frac{1}{K - 1} = \frac{K - 2}{K (K - 1)} \ge \frac{1}{2K - 2}$ vì $K \ge 4$. Vậy tổng có giá trị tuyệt đối không vượt quá $52 N^{1 - \frac{1}{2K - 2}}$. Cuối cùng $\frac{1}{2K - 2} \ge \frac{1}{2K} = 2^{-k} \ge 2^{-u - 2}$.
:::

::: theorem thm:anex-littlewood (Littlewood)
Có một hằng số $c > 0$ sao cho $\zeta(\sigma + it) \neq 0$ với $t \ge 3$ và
$$ \sigma \ge 1 - c \, \frac{\log\log t}{\log t} . $$ {#eq:anex-littlewood}
:::

::: proof
Viết $L = \log t$, $v = \log\log t$ và $\theta(t) = \frac{v^2}{L}$.

*Bước 1: $\zeta(s) = O(\log^2 t)$ với $\sigma \ge 1 - \theta(t)$ và $t$ lớn.* Với $\sigma \ge 2$, ta có $|\zeta(s)| \le \zeta(2)$. Cho $1 - \theta(t) \le \sigma \le 2$. Như trong chứng minh của định lý trước, @lem:anzf-approximation với $x = t$ cho $\zeta(s) = \sum_{n \le t} n^{-s} + O(1)$, và có $O(L)$ khối. Khối $N = 1$ là $O(1)$. Với $2 \le N \le t$, phép lấy tổng từng phần và @lem:anex-dyadic-power chặn một khối bởi $52 \, N^{1 - \sigma - 2^{-u - 2}} \le 52 \exp(\frac Lu (\theta(t) - 2^{-u - 2}))$. Nếu $2^{-u - 2} \ge \theta(t)$, số này không vượt quá 52. Nếu không, thì $2^{u + 2} > \frac{L}{v^2}$, nên $u > \frac{v - 2 \log v}{\log 2} - 2 \ge v$ với $v \ge 30$, vì $\frac{1}{\log 2} > 1.44$. Khi đó khối này không vượt quá $52 \exp(\frac{L\theta}{u}) \le 52 \, e^v = 52 \log t$. Tổng của $O(\log t)$ khối là $O(\log^2 t)$.

*Bước 2: các giả thiết của @thm:anzr-general-region.* Theo Bước 1, có một hằng số $C \ge 1$ sao cho $|\zeta(\sigma + it)| \le e^{\varphi(t)}$ với $\varphi(t) = 2v + C$, khi $t \ge t_0$ và $\sigma \ge 1 - \theta(t)$. Ta lấy $t_0 \ge t_1$ đủ lớn để $v \ge 30$ với $t \ge t_0$. Khi đó $\varphi$ tăng và $\varphi \ge 1$. Hàm $\theta = v^2 e^{-v}$ giảm khi $v \ge 2$, và $\theta \le \frac12$. Ta cũng có $\log\frac1\theta = v - 2 \log v \le \varphi$.

*Bước 3: miền.* Với $t \ge t_0 + 1$, không có không điểm nào thỏa mãn $\sigma \ge 1 - \frac{1}{5600} \cdot \frac{\theta(2t + 1)}{\varphi(2t + 1)}$. Đặt $v_1 = \log\log(2t + 1) \ge v \ge 1$. Khi đó $\varphi(2t + 1) \le (2 + C) v_1$ và $\log(2t + 1) \le 2L$, nên $\frac{\theta(2t + 1)}{\varphi(2t + 1)} \ge \frac{v_1}{(2 + C) \log(2t + 1)} \ge \frac{v}{2 (2 + C) L}$. Điều này chứng minh @eq:anex-littlewood với $t \ge t_0 + 1$ và một hằng số $c$. Với $3 \le t \le t_0 + 1$, chỉ có hữu hạn không điểm $\beta + i\gamma$, và $\beta < 1$ theo @thm:anzr-zeta. Một $c$ nhỏ hơn sẽ để chúng ở ngoài miền.
:::

Hằng số $c$ là hữu hiệu, nhưng nó rất nhỏ. Miền này rộng hơn miền của @thm:anzr-zeta theo thừa số $\log\log t$. Vinogradov và Korobov tìm ra một miền còn rộng hơn nữa (@sec:anzr-general).

## Hàm răng cưa

Đặt $\{x\} = x - \lfloor x \rfloor$ và $b(x) = \{x\} - \frac12$. Khi ta thay $\lfloor x \rfloor$ bằng $x - \frac12$, sai số là $b(x)$. Chuỗi Fourier của nó không hội tụ đều, nên ta dùng các đa thức lượng giác nằm dưới và nằm trên $b(x)$, như trong @fig:anex-sawtooth.

::: figure fig:anex-sawtooth {fig=t3-anex-sawtooth width=0.95}
Hàm $b(x)$ và các đa thức $A^-$ (nét đứt) và $A^+$ của @lem:anex-sawtooth, với bậc 5 và $K = 5$ ở bên trái, và với bậc 20 và $K = 10$ ở bên phải.
:::

::: lemma lem:anex-sawtooth (Hàm răng cưa)
Cho $K, D \ge 1$ là các số nguyên. Có các đa thức lượng giác thực $A^{\pm}(x) = \sum_{|k| \le D} c_k^{\pm} e(kx)$ với $A^-(x) \le b(x) \le A^+(x)$ với mọi $x$ và
$$ c_0^{\pm} = \pm \Big( \frac{1}{2K} + \frac{K}{\pi^2 D} \Big) , \qquad |c_k^{\pm}| \le \min\Big( \frac{1}{2\pi |k|} , \frac{K}{2\pi^2 k^2} \Big) \quad (k \neq 0) . $$ {#eq:anex-sawtooth}
Do đó với các số thực $x_1, \dots, x_M$
$$ \Big|\sum_{n = 1}^M b(x_n) \Big| \le \frac MK + \sum_{k = 1}^\infty \min\Big( \frac1k , \frac{K}{k^2} \Big) \Big|\sum_{n = 1}^M e(k x_n) \Big| . $$ {#eq:anex-sawtooth-sum}
:::

::: proof
Với $u \ge 0$, ta có $b(x) - b(x - u) = u - (\lfloor x \rfloor - \lfloor x - u \rfloor) \le u$. Lấy trung bình theo $0 \le u \le \frac1K$:
$$ b(x) \le \frac{1}{2K} + K \int_0^{1/K} b(x - u) \, du = \frac{1}{2K} + K \Big( \beta(x) - \beta(x - \tfrac1K) \Big) , \qquad \beta(x) = \frac{\{x\}^2 - \{x\}}{2} + \frac{1}{12} . $$
Hàm $\beta$ liên tục, với $\beta' = b$ ở giữa các số nguyên, và $\beta(x) = \sum_{k \neq 0} \frac{e(kx)}{4\pi^2 k^2}$ theo @lem:anzf-bernoulli-fourier. Vậy số hạng cuối là $\sum_{k \neq 0} c_k e(kx)$ với $c_k = \frac{K}{4\pi^2 k^2} (1 - e(-\frac kK))$. Biểu thức trong ngoặc có giá trị tuyệt đối không vượt quá 2 và không vượt quá $\frac{2\pi |k|}{K}$. Các số hạng với $|k| > D$ có tổng không vượt quá $\frac{K}{\pi^2} \sum_{k > D} \frac{1}{k^2} \le \frac{K}{\pi^2 D}$. Đưa số này vào số hạng tự do. Ta được $A^+$. Từ $b(x + u) \le b(x) + u$, ta được $A^-$ theo cùng cách đó.

Để có @eq:anex-sawtooth-sum, cộng các bất đẳng thức tại $x = x_n$, rồi cho $D \to \infty$. Các số $k$ và $-k$ cho các tổng liên hợp.
:::

::: lemma lem:anex-fractional-sum (Hàm răng cưa của một hàm trơn)
Cho $l \le m$ và $N \ge m - l + 1$ là các số nguyên, $\lambda > 0$ và $R \ge 1$. Cho $g$ khả vi hai lần trên $[l, m]$ với $\lambda \le g'' \le R\lambda$, hoặc với $\lambda \le -g'' \le R\lambda$. Khi đó
$$ \sum_{n = l}^m b(g(n)) = O_R(N \lambda^{1/3} + \lambda^{-1/2}) . $$ {#eq:anex-fractional-sum}
:::

::: proof
Với $\lambda \ge 1$, cận này là tầm thường. Cho $\lambda < 1$ và $K = \lceil \lambda^{-1/3} \rceil$. Theo @thm:anex-second-derivative, $\sum_n e(k g(n)) = O_R(N (k\lambda)^{1/2} + (k\lambda)^{-1/2})$. Thay vào @eq:anex-sawtooth-sum. Vì $\sum_{k \le K} k^{-1/2} + K \sum_{k > K} k^{-3/2} = O(K^{1/2})$ và $\sum k^{-3/2}$ hội tụ, ta được $O_R(\frac NK + N (K\lambda)^{1/2} + \lambda^{-1/2})$. Ở đây $\frac1K \le \lambda^{1/3}$ và $K\lambda \le 2\lambda^{2/3}$.
:::

## Bài toán ước số và bài toán đường tròn

::: theorem thm:anex-divisor (Voronoi, Sierpiński)
Cho $r_2(n)$ là số các cặp số nguyên $(u, v)$ với $u^2 + v^2 = n$. Với $x \ge 2$
$$ \sum_{n \le x} \tau(n) = x \log x + (2\gamma - 1) x + O(x^{1/3} \log x) , \qquad \sum_{0 \le n \le x} r_2(n) = \pi x + O(x^{1/3}) . $$ {#eq:anex-divisor}
:::

::: proof
*Bước 1: các ước số.* Đặt $w = \sqrt x$. Phương pháp hyperbol (@lem:ands-hyperbola) và $\lfloor y \rfloor = y - \frac12 - b(y)$ cho
$$ \sum_{n \le x} \tau(n) = 2 \sum_{n \le w} \Big\lfloor \frac xn \Big\rfloor - \lfloor w \rfloor^2 = 2x \sum_{n \le w} \frac1n - 2 \sum_{n \le w} b\Big( \frac xn \Big) - \lfloor w \rfloor - \lfloor w \rfloor^2 . $$
Theo @thm:anzf-euler-maclaurin, $\sum_{n \le w} \frac1n = \log w + \gamma - \frac{b(w)}{w} + O(w^{-2})$. Ta cũng có $\lfloor w \rfloor + \lfloor w \rfloor^2 = (\lfloor w \rfloor + \frac12)^2 - \frac14 = (w - b(w))^2 - \frac14$. Các số hạng $2w \, b(w)$ triệt tiêu nhau, và sai số trong bài toán ước số là $-2 \sum_{n \le w} b(\frac xn) + O(1)$. Các $n \le x^{1/3}$ cho nhiều nhất $x^{1/3}$ trong tổng cuối. Các $n$ khác nằm trong $O(\log x)$ khối từ $N$ tới $\min(2N, w)$. Ở đó, hàm $g(u) = \frac xu$ có $\frac{x}{4N^3} \le g''(u) \le \frac{2x}{N^3}$. Theo @lem:anex-fractional-sum với $\lambda = \frac{x}{4N^3}$ và $R = 8$, mỗi khối là $O(x^{1/3} + (N^3 / x)^{1/2})$. Số hạng thứ hai không vượt quá $x^{1/4}$ vì $N \le \sqrt x$.

*Bước 2: đường tròn.* Tổng này đếm các điểm của $\mathbb{Z}^2$ trong đĩa bán kính $w$. Có $1 + 4 \lfloor w \rfloor$ điểm trên các trục và $4Q$ điểm khác, trong đó $Q$ là số các điểm có $m, n \ge 1$. Đặt $v = \frac{w}{\sqrt2}$ và $g(u) = \sqrt{x - u^2}$. Một trong hai tọa độ không vượt quá $v$, nên
$$ Q = 2 \sum_{1 \le n \le v} \lfloor g(n) \rfloor - \lfloor v \rfloor^2 = 2 \sum_{1 \le n \le v} g(n) - 2 \sum_{1 \le n \le v} b(g(n)) - \lfloor v \rfloor - \lfloor v \rfloor^2 . $$
Trên $[0, v]$, đạo hàm $g'$ đơn điệu và có giá trị tuyệt đối không vượt quá 1. Phép lấy tổng từng phần cho
$$ \sum_{1 \le n \le v} g(n) = \int_0^v g(u) \, du - b(v) g(v) + b(0) g(0) + \int_0^v b(u) g'(u) \, du = \frac{\pi x}{8} + \frac{v^2}{2} - v \, b(v) - \frac w2 + O(1) . $$
Ở đây tích phân thứ nhất là diện tích của một hình quạt và một tam giác, và tích phân thứ hai là $O(1)$ nhờ tích phân từng phần. Như trong Bước 1, $\lfloor v \rfloor + \lfloor v \rfloor^2 = v^2 - 2v \, b(v) + O(1)$. Vậy $Q = \frac{\pi x}{4} - w - 2 \sum b(g(n)) + O(1)$, và số các điểm là $1 + 4 \lfloor w \rfloor + 4Q = \pi x - 8 \sum b(g(n)) + O(1)$. Vì $-g''(u) = x (x - u^2)^{-3/2}$ nằm giữa $\frac1w$ và $\frac{3}{w}$, @lem:anex-fractional-sum với $\lambda = \frac1w$ và $N \le w$ cho $O(w^{2/3} + w^{1/2}) = O(x^{1/3})$.
:::

Với $x = 10^{10}$, sai số trong bài toán ước số là 622.6 và sai số trong bài toán đường tròn là $-1078.9$, trong khi $x^{1/3} = 2154.4$ và $x^{1/4} = 316.2$. @fig:anex-divisor-error cho thấy các $x$ nhỏ hơn.

::: figure fig:anex-divisor-error {fig=t3-anex-divisor-error width=0.95}
Sai số $\Delta(x) = \sum_{n \le x} \tau(n) - x \log x - (2\gamma - 1) x$ với $x \le 10^5$, cùng các đường cong $\pm x^{1/3}$ (nét đứt) và $\pm x^{1/4}$. Các đỉnh cao nhất nằm ở những số có nhiều ước.
:::

Người ta chờ đợi cận $O_\varepsilon(x^{1/4 + \varepsilon})$ trong cả hai bài toán, và không thể có một số mũ nào nhỏ hơn $\frac14$. Huxley chứng minh số mũ $\frac{131}{416} = 0.3149$ với một lũy thừa của $\log x$ [@huxley2003].

::: check chk:anex-uses
1. Trong chứng minh của @thm:anex-zeta-half, với những $N$ nào thì cận của một khối vào khoảng $t^{1/6}$ theo cả hai tiêu chuẩn?
2. Cho $t = N^{5.5}$. Chứng minh của @lem:anex-dyadic-power dùng cấp $k$ nào, và bổ đề bớt được lũy thừa nào của $N$?
:::
