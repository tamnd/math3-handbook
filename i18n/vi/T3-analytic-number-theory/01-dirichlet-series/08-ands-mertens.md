---
title: "Các định lý Mertens"
source: content/T3-analytic-number-theory/01-dirichlet-series/08-ands-mertens.md
source_hash: "9da4309b"
translator: agent
reviewed_by: ""
---

Tích $\frac12 \cdot \frac23 \cdot \frac45 \cdot \frac67 = 0.2286$ là tỉ lệ các số nguyên không chia hết cho số nguyên tố nào không vượt quá 7. Tích này nhỏ đến đâu khi lấy mọi số nguyên tố không vượt quá $x$? Và tổng của $\frac1p$ tăng nhanh đến đâu?

| $x$ | $\sum_{p \le x} \frac{\log p}{p} - \log x$ | $\sum_{p \le x} \frac1p$ | $\sum_{p \le x} \frac1p - \log \log x$ | $e^\gamma \log x \prod_{p \le x} (1 - \frac1p)$ |
| --- | --- | --- | --- | --- |
| $10^2$ | $-1.23570$ | 1.80282 | 0.27564 | 0.98686 |
| $10^3$ | $-1.29824$ | 2.19808 | 0.26544 | 0.99613 |
| $10^4$ | $-1.31948$ | 2.48306 | 0.26273 | 0.99877 |
| $10^6$ | $-1.33193$ | 2.88733 | 0.26154 | 0.99996 |

Tổng của $\frac1p$ theo 78 498 số nguyên tố nhỏ hơn một triệu còn chưa tới 3, nhưng nó tăng như $\log \log x$. Các cột khác có vẻ có giới hạn.

::: theorem thm:ands-mertens (Các định lý Mertens)
Với $x \ge 2$
$$ \sum_{n \le x} \frac{\Lambda(n)}{n} = \log x + O(1) , \qquad \sum_{p \le x} \frac{\log p}{p} = \log x + O(1) . $$ {#eq:ands-mertens-first}
Có một hằng số $B$ sao cho
$$ \sum_{p \le x} \frac1p = \log \log x + B + O\Big( \frac{1}{\log x} \Big) , $$ {#eq:ands-mertens-second}
và
$$ \prod_{p \le x} \Big( 1 - \frac1p \Big) = \frac{e^{-\gamma}}{\log x} \Big( 1 + O\Big( \frac{1}{\log x} \Big) \Big) . $$ {#eq:ands-mertens-third}
:::

Đây là **các định lý Mertens**, được chứng minh năm 1874. Mọi hằng số trong các số hạng sai số đều tính được. Ta tính $\log \lfloor x \rfloor !$ theo hai cách, rồi phép lấy tổng từng phần bỏ đi thừa số $\log p$. Hằng số $e^{-\gamma}$ cần tới $\zeta(s)$ gần $s = 1$.

::: proof
**Công thức thứ nhất.** Theo @ex:arf-mangoldt-inversion, $\log n = \sum_{d \mid n} \Lambda(d)$. Cộng theo $n \le x$. Số $d$ là ước của $\lfloor \frac xd \rfloor$ số trong các số $n$ này, nên
$$ \log \lfloor x \rfloor ! = \sum_{d \le x} \Lambda(d) \Big\lfloor \frac xd \Big\rfloor = x \sum_{d \le x} \frac{\Lambda(d)}{d} + O(\psi(x)) . $$ {#eq:ands-factorial-lambda}
Mỗi số nguyên tố $p \le x$ đóng góp $\log p$ vào $\psi(x)$ với mỗi lũy thừa $p^k \le x$, tổng cộng không quá $\log x$. Vậy $\psi(x) \le \pi(x) \log x \le 4x$ theo @ex:ands-theta-pi. Vế trái là $x \log x + O(x)$ theo @prop:ands-basic-sums. Chia cho $x$.

Hai tổng trong @eq:ands-mertens-first khác nhau ở các lũy thừa $p^k$ của số nguyên tố với $k \ge 2$. Chúng đóng góp không quá $\sum_p \frac{\log p}{p(p - 1)}$, và chuỗi này hội tụ.

**Tổng các nghịch đảo.** Đặt $L(x) = \sum_{p \le x} \frac{\log p}{p} = \log x + r(x)$, trong đó $\lvert r(x) \rvert \le C$ với $x \ge 2$. Dùng phép lấy tổng từng phần với $a_n = \frac{\log n}{n}$ tại các số nguyên tố và 0 tại các số khác, với $f(t) = \frac{1}{\log t}$ và $m = 2$:
$$ \sum_{p \le x} \frac1p = \frac{L(x)}{\log x} + \int_2^x \frac{L(t)}{t \log^2 t}\, dt = 1 + \frac{r(x)}{\log x} + \int_2^x \frac{dt}{t \log t} + \int_2^x \frac{r(t)}{t \log^2 t}\, dt . $$ {#eq:ands-mertens-parts}
Tích phân thứ nhất là $\log \log x - \log \log 2$. Tích phân thứ hai hội tụ khi $x \to \infty$, vì $\int \frac{dt}{t \log^2 t} = -\frac{1}{\log t}$, và phần sau $x$ có giá trị tuyệt đối không vượt quá $\frac{C}{\log x}$. Điều này chứng minh @eq:ands-mertens-second với $B = 1 - \log \log 2 + \int_2^\infty \frac{r(t)}{t \log^2 t}\, dt$.

**Tích.** Đặt $c = \sum_p \big( -\log(1 - \frac1p) - \frac1p \big)$. Số hạng của $p$ là $\sum_{k \ge 2} \frac{1}{k p^k}$, nằm giữa 0 và $\frac{1}{p^2}$. Vậy chuỗi hội tụ, và phần với $p > x$ là $O(\frac1x)$. Khi đó $\sum_{p \le x} \log(1 - \frac1p) = -\sum_{p \le x} \frac1p - c + O(\frac1x) = -\log \log x - B - c + O(\frac{1}{\log x})$. Theo @lem:ands-mertens-constant ta có $B + c = \gamma$. Lấy hàm mũ, ta được @eq:ands-mertens-third.
:::

::: lemma lem:ands-mertens-constant (Hằng số)
Hằng số $B$ của @eq:ands-mertens-second là
$$ B = \gamma + \sum_p \Big( \log \Big( 1 - \frac1p \Big) + \frac1p \Big) . $$ {#eq:ands-mertens-constant}
:::

Hằng số Euler đến từ các số nguyên, trong $H(x) = \log x + \gamma + O(\frac1x)$, còn $B$ đến từ các số nguyên tố. Để so sánh chúng, hãy chú ý rằng $P(e^u) = \sum_{p \le e^u} \frac1p$ có dáng điệu như $\log u + B$, còn $H(u)$ như $\log u + \gamma$. Ta lấy trung bình của cả hai hàm với trọng số $\delta e^{-\delta u}$.

::: proof
Cho $0 < \delta < 1$ và $P(x) = \sum_{p \le x} \frac1p$. Phép lấy tổng từng phần với $a_n = \frac1n$ tại các số nguyên tố và $f(t) = t^{-\delta}$, rồi phép đổi biến $t = e^u$, cho
$$ \sum_p \frac{1}{p^{1 + \delta}} = \delta \int_1^\infty \frac{P(t)}{t^{1 + \delta}}\, dt = \delta \int_0^\infty P(e^u)\, e^{-\delta u}\, du . $$ {#eq:ands-mean-p}
Số hạng biên $P(x) x^{-\delta}$ tiến tới 0 vì $P(x) \le H(x)$. Tương tự, với $a_n = \frac1n$ cho mọi $n$ và $f(u) = e^{-\delta u}$,
$$ -\log(1 - e^{-\delta}) = \sum_{n = 1}^\infty \frac{e^{-\delta n}}{n} = \delta \int_0^\infty H(u)\, e^{-\delta u}\, du , $$ {#eq:ands-mean-h}
với $H(u) = 0$ khi $u < 1$. Đặt $\rho(u) = P(e^u) - H(u) - (B - \gamma)$. Với $u \ge 1$ ta có $e^u \ge 2$, nên @eq:ands-mertens-second và @eq:ands-harmonic cho $\lvert \rho(u) \rvert \le \frac Cu$. Với $0 \le u \le 1$, hàm $\rho$ bị chặn, và ta có thể lấy cùng hằng số $C$ làm cận của nó. Ta có $\delta \int_0^\infty e^{-\delta u}\, du = 1$, nên hiệu của hai tích phân là
$$ \sum_p \frac{1}{p^{1 + \delta}} + \log(1 - e^{-\delta}) = B - \gamma + \delta \int_0^\infty \rho(u)\, e^{-\delta u}\, du . $$ {#eq:ands-compare-means}
Ta cắt tích phân cuối cùng tại $1$ và tại $\frac1\delta$. Số hạng cuối có giá trị tuyệt đối không vượt quá $C\delta \big( 1 + \int_1^{1/\delta} \frac{du}{u} + \delta \int_{1/\delta}^\infty e^{-\delta u}\, du \big) \le C \delta ( 2 + \log \frac1\delta )$, và đại lượng này tiến tới 0 khi $\delta \to 0$.

Theo @eq:ands-log-zeta, tổng ở vế trái là $\log \zeta(1 + \delta) - \sum_p \sum_{k \ge 2} \frac{1}{k p^{k(1 + \delta)}}$. Số hạng của $p$ trong tổng kép nằm giữa 0 và $\frac{1}{p^2}$ với mọi $\delta \ge 0$. Theo tiêu chuẩn Weierstrass (@prop:nsp-m-test), tổng này liên tục theo $\delta$, và nó tiến tới $c$, giá trị của nó tại $\delta = 0$. Cuối cùng, $\delta\, \zeta(1 + \delta) \to 1$ và $\frac{1 - e^{-\delta}}{\delta} \to 1$, nên lôgarit của hai số này tiến tới 0. Tổng của hai lôgarit là $\log \zeta(1 + \delta) + \log(1 - e^{-\delta})$. Vậy vế trái của @eq:ands-compare-means tiến tới $-c$, và vế phải tiến tới $B - \gamma$. Nghĩa là $B = \gamma - c$.
:::

@fig:ands-mertens cho thấy tổng của $\frac1p$ tới gần giới hạn của nó nhanh đến đâu.

::: figure fig:ands-mertens {fig=t3-ands-mertens width=0.85}
Hiệu $\sum_{p \le x} \frac1p - \log \log x$ với $2 \le x \le 10^6$, trên một trục lôgarit. Nó nhảy lên tại mỗi số nguyên tố và giảm giữa các số nguyên tố. Đường nét đứt là $B = 0.26149\ldots$
:::

Với $2 \le x \le 10^7$, tính toán của chúng tôi tìm được một sai số nằm giữa 0 và $\frac{0.53}{\log x}$. Chương 3 sẽ chứng tỏ rằng sai số nhỏ hơn nhiều khi $x$ lớn.

## Các giá trị nhỏ nhất của φ

Số $\frac{\varphi(n)}{n} = \prod_{p \mid n} (1 - \frac1p)$ nhỏ khi $n$ có nhiều ước nguyên tố nhỏ. Các ví dụ tốt nhất là các tích $N$ của những số nguyên tố đầu tiên. Hãy tính $\frac{\varphi(N)}{N} \log \log N$ cho chúng.

| $N$ | $\frac{\varphi(N)}{N}$ | $\frac{\varphi(N)}{N} \log \log N$ |
| --- | --- | --- |
| $2 \cdot 3 \cdot 5 = 30$ | 0.26667 | 0.32643 |
| $2 \cdot 3 \cdots 17 = 510\,510$ | 0.18053 | 0.46502 |
| $2 \cdot 3 \cdots 59$ | 0.13378 | 0.52067 |

::: proposition prop:ands-phi-minimal (Độ lớn nhỏ nhất của φ)
$$ \liminf_{n \to \infty} \frac{\varphi(n) \log \log n}{n} = e^{-\gamma} = 0.56145\ldots $$
:::

::: proof
Cho $n$ lớn. Có không quá $\frac{\log n}{\log \log n}$ số nguyên tố $p > \log n$ là ước của $n$, vì tích của chúng không vượt quá $n$. Tích của $1 - \frac1p$ theo các số này ít nhất là $(1 - \frac{1}{\log n})^{\log n/\log \log n}$, và biểu thức này tiến tới 1. Các số nguyên tố $p \le \log n$ là ước của $n$ là một phần của tất cả các số nguyên tố không vượt quá $\log n$. Vậy theo @eq:ands-mertens-third
$$ \frac{\varphi(n)}{n} \ge (1 + o(1)) \prod_{p \le \log n} \Big( 1 - \frac1p \Big) = (1 + o(1))\, \frac{e^{-\gamma}}{\log \log n} . $$
Điều này chứng tỏ rằng giới hạn dưới ít nhất là $e^{-\gamma}$.

Với chiều ngược lại, cho $N$ là tích của mọi số nguyên tố $p \le y$. Khi đó $\frac{\varphi(N)}{N} = \frac{e^{-\gamma}}{\log y} (1 + o(1))$ và $\log N = \theta(y)$. Ta có $\theta(y) \le \psi(y) \le 4y$. Các số nguyên tố lớn hơn $\sqrt y$ và @thm:cheb-bounds cho $\theta(y) \ge \big( \pi(y) - \sqrt y \big) \log \sqrt y \ge \frac y7$ với mọi $y$ đủ lớn. Vậy $\log \log N = \log y + O(1)$, và $\frac{\varphi(N) \log \log N}{N} \to e^{-\gamma}$ khi $y \to \infty$.
:::

::: pitfall pit:ands-phi
Đây là một giới hạn dưới, không phải một cận đúng với mỗi $n$. Bất đẳng thức $\varphi(n) \ge e^{-\gamma} \frac{n}{\log \log n}$ sai với mọi số trong bảng. Nó đúng khi thay $e^{-\gamma}$ bằng $e^{-\gamma} - \varepsilon$, với mỗi $\varepsilon > 0$ và mọi $n \ge n_0(\varepsilon)$.
:::

::: check chk:ands-mertens
1. Ước lượng tổng của $\frac1p$ theo mọi số nguyên tố $p \le 10^{100}$.
2. Tìm giới hạn của $\sum_{x < p \le x^2} \frac1p$ khi $x \to \infty$.
3. Tỉ lệ các số nguyên không có ước nguyên tố nào nằm giữa $10^3$ và $10^6$ là bao nhiêu? Dùng @eq:ands-mertens-third.
:::
