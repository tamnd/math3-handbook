---
title: Lời giải
source: content/T1-elementary-number-theory/05-arithmetic-functions/solutions.md
source_hash: "49d960ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:arf-functions
1. $30 = 2 \cdot 3 \cdot 5$ cho $\tau = 8$, $\sigma = 3 \cdot 4 \cdot 6 = 72$, $\mu = \lambda = -1$. $32 = 2^5$ cho $\tau = 6$, $\sigma = 63$, $\mu = 0$, $\lambda = -1$. $45 = 3^2 \cdot 5$ cho $\tau = 6$, $\sigma = 13 \cdot 6 = 78$, $\mu = 0$, $\lambda = -1$.
2. Với tích của $k$ số nguyên tố phân biệt, $\Omega(n) = k$, nên $\lambda(n) = (-1)^k = \mu(n)$. Và $\mu(n) \neq 0$ khi và chỉ khi $n$ không có ước chính phương.
3. Với $n = 1$ và với các số nguyên tố. Với $p^a$ mà $a \geq 2$, $\Lambda = \log p < \log n$; trong các trường hợp còn lại $\Lambda(n) = 0 < \log n$.
:::

::: answer chk:arf-multiplicative
1. $1000 = 2^3 \cdot 5^3$, nên $\tau(1000) = 4 \cdot 4 = 16$ và $\sigma(1000) = 15 \cdot 156 = 2340$. $\sigma_2(12) = (1 + 4 + 16)(1 + 9) = 210$.
2. Có, vì $\omega(mn) = \omega(m) + \omega(n)$ với $m$ và $n$ nguyên tố cùng nhau. Nó không nhân tính hoàn toàn: $f(4) = 2$ nhưng $f(2)^2 = 4$.
3. Tổng là hàm nhân tính theo @thm:arf-multiplicative-sum, và tại $p^a$ nó bằng $1 + 1 = 2$.
:::

::: answer chk:arf-perfect
1. $496 = 2^4 \cdot 31$ cho $\sigma = 31 \cdot 32 = 992 = 2 \cdot 496$. $8128 = 2^6 \cdot 127$ cho $\sigma = 127 \cdot 128 = 16256 = 2 \cdot 8128$.
2. $2^3 - 1 = 7$ và $2^5 - 1 = 31$ là ước của $2^{15} - 1$; 7 và $2^7 - 1 = 127$ là ước của $2^{21} - 1$.
3. Chứng minh cho thấy $m$ là số nguyên tố $2^k - 1$. Vậy $m = 3$, $k = 2$, và $n = 6$ là trường hợp duy nhất.
:::

::: answer chk:arf-convolution
1. $(\mathrm{id} * \mathrm{id})(n) = \sum_{d \mid n} d \cdot (n/d) = n \, \tau(n)$, nên giá trị tại 12 là $12 \cdot 6 = 72$.
2. $g(n) = -\sum_{d \mid n, d < n} g(d)$ cho $1, -1, -1, 0, -1, 1$, chính là các giá trị của $\mu$.
3. Lấy $f = \varepsilon$ và $g(n) = n + 1$. Khi đó $f * g = g$ không nhân tính.
:::

::: answer chk:arf-mobius
1. Tổng thứ nhất bằng 0, vì $60 > 1$. Tổng thứ hai là $(\mu * \mathrm{id})(60) = \varphi(60) = 16$ theo @prop:arf-phi-mobius.
2. $P_2(6) = 2^6 - 2^3 - 2^2 + 2 = 54$, nên có $54/6 = 9$ vòng cổ nguyên thủy. Viết dưới dạng phép quay nhỏ nhất, chúng là $000001$, $000011$, $000101$, $000111$, $001011$, $001101$, $001111$, $010111$ và $011111$.
3. $N_5(2) = (25 - 5)/2 = 10$ và $N_3(3) = (27 - 3)/3 = 8$.
:::

::: answer chk:arf-averages
1. Các giá trị của $\tau$ với $n = 1, \dots, 10$ là $1, 2, 2, 3, 2, 4, 2, 4, 3, 4$, có tổng $D(10) = 27$. Với $s = 3$: $2(10 + 5 + 3) - 9 = 27$.
2. $10 \log 10 = 23.03\ldots$, nên các cận là $13.03\ldots < 27 \leq 33.03\ldots$.
3. $\Phi(10) = 1 + 1 + 2 + 2 + 4 + 2 + 6 + 4 + 6 + 4 = 32$ và $C(10) = 63$. Vậy $C(10)/100 = 0.63$, so với $6/\pi^2 = 0.6079\ldots$.
:::

## Bài tập

::: solution exr:arf-compute
$210 = 2 \cdot 3 \cdot 5 \cdot 7$: $\tau = 16$, $\sigma = 3 \cdot 4 \cdot 6 \cdot 8 = 576$, $\varphi = 1 \cdot 2 \cdot 4 \cdot 6 = 48$, $\mu = 1$.

$1024 = 2^{10}$: $\tau = 11$, $\sigma = 2^{11} - 1 = 2047$, $\varphi = 512$, $\mu = 0$.

$2025 = 3^4 \cdot 5^2$: $\tau = 5 \cdot 3 = 15$, $\sigma = 121 \cdot 31 = 3751$, $\varphi = 54 \cdot 20 = 1080$, $\mu = 0$.
:::

::: solution exr:arf-sigma-odd
Vì $\sigma$ là hàm nhân tính, $\sigma(n)$ lẻ khi và chỉ khi mỗi thừa số $\sigma(p^a)$ đều lẻ. $\sigma(2^a) = 2^{a+1} - 1$ là số lẻ. Với $p$ lẻ, $\sigma(p^a)$ là tổng của $a + 1$ số hạng lẻ, nên lẻ khi và chỉ khi $a$ chẵn. Vậy $\sigma(n)$ lẻ khi và chỉ khi $n = 2^b m^2$ với $m$ lẻ: đó là số chính phương khi $b$ chẵn, và gấp đôi một số chính phương khi $b$ lẻ.
:::

::: solution exr:arf-convolution-12
Với $(\mu * \tau)(12)$, các số hạng $\mu(d) \tau(12/d)$ với $d = 1, 2, 3, 4, 6, 12$ là $6, -4, -3, 0, 2, 0$, có tổng bằng 1. Điều này khớp với $\mu * \tau = \mu * \mathbf{1} * \mathbf{1} = \mathbf{1}$. Với $(\varphi * \sigma)(12)$, các số hạng là $28, 12, 14, 8, 6, 4$, có tổng bằng 72. Thật vậy $\varphi * \sigma = \varphi * \mathbf{1} * \mathrm{id} = \mathrm{id} * \mathrm{id}$, chính là $n \tau(n)$, với giá trị 12 tại 4 và 6 tại 3.
:::

::: solution exr:arf-amicable
Vì $k \geq 2$, các số nguyên tố $p$ và $q$ đều lẻ và khác $r$, nên các công thức của @prop:arf-tau-sigma-formulas áp dụng được. Với $p + 1 = 3 \cdot 2^{k-1}$, $q + 1 = 3 \cdot 2^k$ và $r + 1 = 9 \cdot 2^{2k-1}$,
$$
\sigma(2^k p q) = (2^{k+1} - 1) \cdot 9 \cdot 2^{2k-1} = \sigma(2^k r) .
$$
Khai triển ra, $pq + r = 9 \cdot 2^{2k} - 9 \cdot 2^{k-1} = 9 \cdot 2^{k-1}(2^{k+1} - 1)$, nên $2^k p q + 2^k r$ chính là giá trị chung này của $\sigma$.

Với $k = 2$: $p = 5$, $q = 11$, $r = 71$, ta được cặp $(220, 284)$. Với $k = 4$: $p = 23$, $q = 47$, $r = 1151$, ta được cặp $(17296, 18416)$. Với $k = 3$: $p = 11$ và $q = 23$ là số nguyên tố, nhưng $r = 287 = 7 \cdot 41$ thì không.
:::

::: solution exr:arf-inverse-completely
Giả sử $f$ nhân tính hoàn toàn. Khi đó $f(d) f(n/d) = f(n)$, nên
$$
(f * \mu f)(n) = \sum_{d \mid n} f(d) \, \mu(n/d) f(n/d) = f(n) \sum_{d \mid n} \mu(n/d) = f(n) \, \varepsilon(n) = \varepsilon(n) .
$$
Ngược lại, nếu $f * \mu f = \varepsilon$ thì tại $p^a$ chỉ còn lại hai số hạng: $f(p^a) - f(p^{a-1}) f(p) = 0$. Bằng quy nạp ta có $f(p^a) = f(p)^a$, nên $f$ nhân tính hoàn toàn. Cuối cùng $\lambda^{-1} = \mu \lambda = \mu^2$, vì $\lambda = \mu$ tại những điểm mà $\mu \neq 0$.
:::

::: solution exr:arf-liouville-sum
Tổng này là $(\lambda * \mathbf{1})(n)$, một hàm nhân tính. Tại $p^a$ nó bằng $1 - 1 + 1 - \dots + (-1)^a$, tức là bằng 1 khi $a$ chẵn và bằng 0 khi $a$ lẻ. Vậy tích bằng 1 khi mọi số mũ trong $n$ đều chẵn, tức là khi $n$ là số chính phương, và bằng 0 trong trường hợp còn lại.
:::

::: solution exr:arf-tau-bound
Ghép mỗi ước $d < \sqrt{n}$ với $n/d > \sqrt{n}$. Có ít hơn $\sqrt{n}$ cặp như vậy, cộng thêm ước $\sqrt{n}$ khi $n$ là số chính phương, nên $\tau(n) < 2\sqrt{n}$.

$\tau(n)/n^{1/3}$ là tích của các $(a + 1)/p^{a/3}$ lấy trên các $p^a$ trong $n$. Với $p \geq 8$, $p^{a/3} \geq 2^a \geq a + 1$. Các thừa số lớn nhất với $p = 2, 3, 5, 7$ là $2$, $3/9^{1/3} < 1.45$, $2/5^{1/3} < 1.17$ và $2/7^{1/3} < 1.05$, có tích nhỏ hơn 4. Vậy $\tau(n) \leq 4n^{1/3} \leq \sqrt{n}$ với $n \geq 4^6 = 4096$. Phép tìm kiếm cho ra 52 giá trị của $n$ có $\tau(n) > \sqrt{n}$, lớn nhất là $1260$.
:::

::: solution exr:arf-even-perfect-digits
Theo @thm:arf-euclid-euler và @prop:arf-mersenne-prime-exponent, $n = 2^{p-1}(2^p - 1)$ với $p$ nguyên tố.

1. $p = 2$ cho 6. Chữ số tận cùng của $2^j$ lặp theo chu kỳ $2, 4, 8, 6$. Với $p \equiv 1 \pmod 4$, $n$ có tận cùng như $6 \cdot 1$; với $p \equiv 3 \pmod 4$, như $4 \cdot 7 = 28$.
2. $p = 3$ cho $28 \equiv 1$. Với $p \geq 5$, $p \equiv 1$ hoặc $5 \pmod 6$ và $2^6 \equiv 1 \pmod 9$. Vậy $n \equiv 1 \cdot 1$ hoặc $n \equiv 16 \cdot 31 \equiv 7 \cdot 4 \equiv 1 \pmod 9$.
:::

::: solution exr:arf-mu-floor
Số hạng $\lfloor x/n \rfloor$ đếm các $m \geq 1$ có $nm \leq x$. Nhóm các cặp $(n, m)$ theo $k = nm$, ta được
$$
\sum_{n \leq x} \mu(n) \Big\lfloor \frac{x}{n} \Big\rfloor = \sum_{k \leq x} \sum_{n \mid k} \mu(n) = \sum_{k \leq x} \varepsilon(k) = 1 .
$$
Cả hai tổng trong khẳng định cuối chỉ dùng $n \leq N = \lfloor x \rfloor$, nên ta lấy $x = N$. Viết $\lfloor N/n \rfloor = N/n - \theta_n$ với $0 \leq \theta_n < 1$ và $\theta_1 = 0$. Khi đó $N \sum_{n \leq N} \mu(n)/n = 1 + \sum_{n \leq N} \mu(n) \theta_n$, và tổng cuối có giá trị tuyệt đối nhỏ hơn $N - 1$ khi $N \geq 2$. Vậy $\big| \sum_{n \leq N} \mu(n)/n \big| \leq 1$, và với $N = 1$ tổng bằng 1.
:::

::: solution exr:arf-irreducible
1. $N_2(n)$ với $n \leq 6$ là $2, 1, 2, 3, 6, 9$. $N_3(2) = 3$: $x^2 + 1$, $x^2 + x + 2$ và $x^2 + 2x + 2$, các đa thức monic bậc hai không có nghiệm modulo 3.
2. Trong $n N_p(n) = \sum_{d \mid n} \mu(d) p^{n/d}$, số hạng $d = 1$ là $p^n$. Các số hạng còn lại có số mũ phân biệt $n/d \leq n/2$, nên tổng của chúng có giá trị tuyệt đối không quá
$$
\sum_{j=1}^{\lfloor n/2 \rfloor} p^j < \frac{p^{\lfloor n/2 \rfloor + 1}}{p - 1} \leq 2 p^{n/2} ,
$$
nhờ $p/(p - 1) \leq 2$. Vậy $n N_p(n) > p^n - 2p^{n/2} = p^{n/2}(p^{n/2} - 2)$, và đại lượng này không âm khi $n \geq 2$. Với $n = 1$, $N_p(1) = p$. Vậy $N_p(n) \geq 1$ với mọi $n$.
3. Cùng cận đó cho $|n N_p(n)/p^n - 1| < 2 p^{-n/2}$, và vế phải dần tới 0.
:::

::: solution exr:arf-odd-perfect
1. $\sigma(p^a)/p^a = (p^{a+1} - 1)/(p^a (p - 1)) < p/(p - 1)$, và $\sigma(n)/n$ là hàm nhân tính.
2. $p/(p - 1)$ giảm theo $p$. Với nhiều nhất hai số nguyên tố lẻ, $\sigma(n)/n < \frac{3}{2} \cdot \frac{5}{4} = \frac{15}{8} < 2$.
3. Nếu $p \geq 5$, tích không vượt quá $\frac{5}{4} \cdot \frac{7}{6} \cdot \frac{11}{10} = \frac{385}{240} < 2$. Vậy $p = 3$. Nếu $q \geq 7$, tích không vượt quá $\frac{3}{2} \cdot \frac{7}{6} \cdot \frac{11}{10} = \frac{231}{120} < 2$. Vậy $q = 5$. Khi đó $\frac{15}{8} \cdot \frac{r}{r - 1} > 2$ cho $15r > 16r - 16$, nên $r < 16$, và $r$ bằng 7, 11 hoặc 13.
:::

::: solution exr:arf-lambert
Ta làm việc với chuỗi lũy thừa hình thức. Mọi hệ số dưới đây đều là tổng hữu hạn, vì $x^{mn}$ có bậc ít nhất là $m$ và ít nhất là $n$.

1. $F(x) = \sum_m \sum_n a_n x^{mn}$. Hệ số của $x^N$ gom các cặp có $mn = N$, nên nó bằng $\sum_{n \mid N} a_n = (a * \mathbf{1})(N)$.
2. $\sum_m \mu(m) F(x^m) = \sum_m \mu(m) \sum_k b_k x^{mk}$, và hệ số của $x^N$ là $\sum_{m \mid N} \mu(m) b_{N/m} = (\mu * b)(N) = a_N$ theo @thm:arf-mobius-inversion.
3. Với $a = \mathbf{1}$, $f(x) = x/(1 - x)$, nên $F(x) = \sum_m x^m/(1 - x^m)$ và $b = \mathbf{1} * \mathbf{1} = \tau$. Tương tự, hệ số của $x^N$ trong $\sum_m \varphi(m) x^m/(1 - x^m)$ là $(\varphi * \mathbf{1})(N) = N$, và $\sum_N N x^N = x/(1 - x)^2$.
4. Lấy $a = \varepsilon$, khi đó $f(x) = x$ và $F(x) = \sum_m x^m = x/(1 - x)$. Phần 2 cho $x = \sum_m \mu(m) x^m/(1 - x^m)$.
:::

::: solution exr:arf-dirichlet-divisor
1. Viết $\lfloor x/d \rfloor = x/d - \theta_d$ với $0 \leq \theta_d < 1$. Khi đó $\sum_{d \leq s} \lfloor x/d \rfloor = x H(s) - \sum_{d \leq s} \theta_d$, và @prop:arf-hyperbola cho $D(x) = 2x H(s) - s^2 + E_1$ với $|E_1| \leq 2s$.
2. $\log s = \frac{1}{2} \log x + \log(1 - u)$ với $u = t/\sqrt{x} \leq 1/2$ khi $x \geq 4$. Khi đó $\log(1 - u) = -u + \eta$ với $|\eta| \leq u^2$, nên $2x \log s = x \log x - 2t\sqrt{x} + E_2$ với $|E_2| = 2x|\eta| \leq 2t^2$. Cận cho $\eta$ suy ra từ chuỗi: $|\log(1 - u) + u| \leq \frac{u^2}{2}(1 + u + u^2 + \dots) \leq u^2$.
3. Với $H(s) = \log s + \gamma + \delta(s)$ và $s^2 = x - 2t\sqrt{x} + t^2$,
$$
D(x) = x \log x + (2\gamma - 1) x + E_2 + 2x \delta(s) - t^2 + E_1 .
$$
Các số hạng $\pm 2t\sqrt{x}$ triệt tiêu nhau. Bây giờ $|E_2| + t^2 < 3$, $|E_1| \leq 2\sqrt{x}$, và $|2x\delta(s)| \leq 2x/s \leq 4\sqrt{x}$, vì $s \geq \sqrt{x} - 1 \geq \sqrt{x}/2$ khi $x \geq 4$. Vì $3 \leq 1.5\sqrt{x}$, sai số không quá $7.5\sqrt{x}$, nên $C = 8$ thỏa mãn.
:::

::: solution exr:arf-abundant-compute
Điền vào một mảng các giá trị $\sigma(n)$ bằng @alg:arf-sieve, hoặc bằng cách cộng mỗi $d$ vào các bội của nó, rồi giữ lại các $n$ có $\sigma(n) > 2n$. Số các số dồi dào nhỏ hơn $10^k$ với $k = 2, \dots, 5$ là $21$, $245$, $2487$ và $24794$, nên tỉ lệ ổn định gần $0.248$. Các số dồi dào lẻ bắt đầu bằng 945, 1575, 2205.
:::
