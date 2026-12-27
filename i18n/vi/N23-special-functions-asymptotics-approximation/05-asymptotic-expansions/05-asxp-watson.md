---
title: "Bổ đề Watson"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/05-asxp-watson.md
source_hash: "cc4199a5"
translator: agent
reviewed_by: ""
---

## Bổ đề

Nhiều hàm được cho dưới dạng tích phân $\int_0^\infty e^{-zt} f(t) \, dt$ với một tham số lớn $z$. Thừa số $e^{-zt}$ làm cho hàm dưới dấu tích phân nhỏ, trừ những chỗ mà $t$ không lớn hơn $\frac{1}{|z|}$ nhiều. Vậy có lẽ chỉ dáng điệu của $f$ ở gần 0 là quan trọng. @fig:asxp-watson cho thấy điều này với $z = 1$, 5 và 20.

::: figure fig:asxp-watson {fig=n23-asxp-watson width=0.8}
Hàm $f(t) = (1 + t)^{-1/2}$ trên $[0, 2]$ (nét đậm), và các trọng số $e^{-xt}$ với $x = 1$, 5 và 20 (từ trên xuống dưới). Với $x$ lớn, trọng số tập trung ở gần $t = 0$, nơi $f$ gần với các số hạng đầu tiên $1 - \frac t2 + \frac{3t^2}{8}$ của chuỗi Taylor của nó (nét đứt).
:::

Nếu $f$ là một lũy thừa của $t$ thì ta biết tích phân. Với $\lambda > 0$ và $\operatorname{Re} z > 0$,
$$ \int_0^\infty e^{-zt} \, t^{\lambda - 1} \, dt = \Gamma(\lambda) \, z^{-\lambda} . $$ {#eq:asxp-laplace-power}
Với $z > 0$, phép thế $u = zt$ cho tích phân Euler. Cả hai vế đều chỉnh hình với $\operatorname{Re} z > 0$ (@lem:gmfn-parameter), nên theo @thm:cif-identity chúng trùng nhau trên miền này. Nếu $f$ có khai triển theo các lũy thừa của $t$ ở gần 0, ta có thể dùng công thức này cho từng số hạng.

::: theorem thm:asxp-watson (Bổ đề Watson) {lean="none: Mathlib có tích phân gamma nhưng không có khai triển nào cho tích phân Laplace"}
Cho $f \colon (0, \infty) \to \mathbb{C}$ khả tích địa phương, với $\int_0^\infty |f(t)| \, e^{-ct} \, dt < \infty$ đối với một $c \ge 0$ nào đó. Giả sử
$$ f(t) \sim \sum_{n=0}^{\infty} a_n t^{\lambda_n - 1} \qquad (t \to 0+) , $$ {#eq:asxp-watson-hypothesis}
trong đó $0 < \lambda_0 < \lambda_1 < \cdots$ và $\lambda_n \to \infty$. Khi đó với mỗi $\delta \in (0, \frac\pi2)$
$$ \int_0^\infty e^{-zt} f(t) \, dt \sim \sum_{n=0}^{\infty} a_n \Gamma(\lambda_n) \, z^{-\lambda_n} \qquad (z \to \infty) , $$ {#eq:asxp-watson}
đều với $|\operatorname{Arg} z| \le \frac\pi2 - \delta$.
:::

Đây là **bổ đề Watson**. Chứng minh có hai bước. Ở gần 0, sai số của khai triển @eq:asxp-watson-hypothesis không vượt quá một hằng số nhân với một lũy thừa của $t$, và tích phân của nó chính là sai số mà ta muốn có. Ở xa 0, thừa số $e^{-zt}$ nhỏ cỡ hàm mũ.

::: proof
Cố định $N \ge 0$ và đặt $r_N(t) = f(t) - \sum_{n<N} a_n t^{\lambda_n - 1}$. Theo @eq:asxp-laplace-power, sai số sau $N$ số hạng của @eq:asxp-watson là $\int_0^\infty e^{-zt} r_N(t) \, dt$. Theo giả thiết, có $K$ và $T > 0$ sao cho $|r_N(t)| \le K t^{\lambda_N - 1}$ với $0 < t \le T$. Đặt $c' = c + 1$. Khi đó
$$ C_N = \int_T^\infty |r_N(t)| \, e^{-c' t} \, dt < \infty , $$
vì điều này đúng với $f$ và với mỗi lũy thừa của $t$.

Đặt $\sigma = \sin \delta$. Với $|\operatorname{Arg} z| \le \frac\pi2 - \delta$, ta có $\operatorname{Re} z \ge \sigma |z|$. Nếu thêm vào đó $\sigma |z| \ge c'$ thì tích phân trên $(0, T)$ có môđun không vượt quá
$$ \int_0^T e^{-\sigma |z| t} K t^{\lambda_N - 1} \, dt \le K \, \Gamma(\lambda_N) \, (\sigma |z|)^{-\lambda_N} . $$
Với $t \ge T$, ta viết $e^{-\sigma |z| t} = e^{-(\sigma |z| - c') t} e^{-c' t} \le e^{-(\sigma |z| - c') T} e^{-c' t}$. Vậy tích phân trên $(T, \infty)$ có môđun không vượt quá $C_N e^{-(\sigma |z| - c') T}$. Cận này là $O(|z|^{-\lambda_N})$ khi $z \to \infty$. Các hằng số phụ thuộc vào $N$ và $\delta$, và không phụ thuộc vào $\operatorname{Arg} z$.
:::

Định lý có các giả thiết yếu. Hàm $f$ có thể có bước nhảy hoặc điểm kỳ dị khả tích ở ngoài một lân cận của 0, và hai hàm trùng nhau trên một khoảng nhỏ $(0, T)$ cho cùng một khai triển. Cái giá phải trả là kết quả có thể phân kỳ ngay cả khi chuỗi của $f$ hội tụ ở gần 0. Trong trường hợp thường gặp $\lambda_n = \lambda_0 + n$, thừa số mới $\Gamma(\lambda_n)$ tăng nhanh hơn mỗi lũy thừa $r^n$. Tích phân $S$ là ví dụ: với $x > 0$, phép thế $t = \frac sx$ trong @eq:asxp-integral cho
$$ x \, S(x) = \int_0^\infty e^{-s/x} \frac{1}{1 + s} \, ds , $$ {#eq:asxp-integral-laplace}
và chuỗi hình học $\sum (-1)^n s^n$ trở thành $\sum (-1)^n n! \, x^{n+1}$.

::: pitfall pit:asxp-exponent (Số mũ nhỏ hơn một đơn vị)
Một số hạng $a t^\mu$ của $f$ ứng với $\lambda = \mu + 1$. Vậy $\sqrt t$ cho $\Gamma(\frac32) z^{-3/2}$, và hằng số 1 cho $\Gamma(1) z^{-1}$. Nếu bạn quên phép dịch này thì một số hạng hằng cho $\Gamma(0)$, và đó là lời cảnh báo cho bạn.
:::

## Một cận cho sai số

::: proposition prop:asxp-watson-bound (Một cận sai số cho bổ đề Watson) {lean="none: Mathlib có tích phân gamma nhưng không có khai triển nào cho tích phân Laplace"}
Cho $f$, $c$, $a_n$ và $\lambda_n$ như trong @thm:asxp-watson, cho $N \ge 0$, và giả sử có một hằng số $K$ sao cho
$$ \Big| f(t) - \sum_{n=0}^{N-1} a_n t^{\lambda_n - 1} \Big| \le K \, t^{\lambda_N - 1} e^{ct} \qquad \text{với mọi } t > 0 . $$
Khi đó với $\operatorname{Re} z > c$
$$ \Big| \int_0^\infty e^{-zt} f(t) \, dt - \sum_{n=0}^{N-1} a_n \Gamma(\lambda_n) z^{-\lambda_n} \Big| \le \frac{K \, \Gamma(\lambda_N)}{(\operatorname{Re} z - c)^{\lambda_N}} . $$ {#eq:asxp-watson-bound}
:::

::: proof
Như trong chứng minh trước, vế trái là môđun của $\int_0^\infty e^{-zt} r_N(t) \, dt$. Môđun này không vượt quá $\int_0^\infty e^{-(\operatorname{Re} z - c) t} K t^{\lambda_N - 1} \, dt$, và @eq:asxp-laplace-power cho giá trị của tích phân này.
:::

::: example ex:asxp-watson (Một căn bậc hai)
Đặt $I(x) = \int_0^\infty e^{-xt} \frac{dt}{\sqrt{t (1 + t)}}$ với $x > 0$. Ở gần 0, chuỗi nhị thức cho $f(t) = \sum \binom{-1/2}{n} t^{n - 1/2}$, nên $\lambda_n = n + \frac12$. Ta có $\Gamma(n + \frac12) = \sqrt\pi \, (\frac12)_n$ với $(\frac12)_n = \frac12 \cdot \frac32 \cdots (n - \frac12)$, và $\binom{-1/2}{n} = (-1)^n \frac{(1/2)_n}{n!}$. Theo bổ đề Watson,
$$ I(x) \sim \sqrt{\frac\pi x} \sum_{n=0}^{\infty} \frac{(-1)^n}{n!} \Big( \frac12 \Big)_n^2 \, x^{-n} = \sqrt{\frac\pi x} \Big( 1 - \frac{1}{4x} + \frac{9}{32 x^2} - \frac{75}{128 x^3} + \frac{3675}{2048 x^4} - \cdots \Big) . $$ {#eq:asxp-sqrt-integral}

Khai triển này tốt đến mức nào? Đặt $g(t) = (1 + t)^{-1/2}$. Dấu của $g^{(N)}$ là $(-1)^N$, và $|g^{(N)}|$ giảm trên $[0, \infty)$. Vậy theo công thức Taylor với phần dư Lagrange, sai số của chuỗi nhị thức sau $N$ số hạng nằm giữa 0 và số hạng bị bỏ đầu tiên, với mọi $t > 0$. Tích phân giữ nguyên tính chất này. Do đó sai số của @eq:asxp-sqrt-integral sau $N$ số hạng nằm giữa 0 và số hạng bị bỏ đầu tiên, với mọi $x > 0$.

Tại $x = 10$, giá trị là $I(10) = 0.5478075643$, và $I(10) / \sqrt{\pi/10} = 0.9773566865$. Các tổng riêng của biểu thức trong ngoặc là $1$, $0.975$, $0.9778125$, $0.9772266$ và $0.9774060$. Sau bốn số hạng, sai số (tổng trừ giá trị) là $-1.3 \cdot 10^{-4}$, và số hạng bị bỏ đầu tiên là $1.79 \cdot 10^{-4}$.
:::

Với $z$ phức, cận @eq:asxp-watson-bound trở nên kém khi $\operatorname{Arg} z$ gần $\pm \frac\pi2$, vì khi đó $\operatorname{Re} z$ nhỏ. Mục tiếp theo khắc phục điều này nếu $f$ chỉnh hình.

Bổ đề Watson cũng giải thích một khai triển của @sec:eums-stirling. Hàm Binet là $\mu(z) = \int_0^\infty e^{-zt} f(t) \, dt$ với $f(t) = \frac1t \big( \frac{1}{e^t - 1} - \frac1t + \frac12 \big)$ (@prop:eums-binet). Theo hàm sinh của các số Bernoulli, $f(t) = \sum_{j \ge 1} \frac{B_{2j}}{(2j)!} t^{2j-2}$ ở gần 0. Ở đây $\lambda = 2j - 1$, và bổ đề cho các số hạng $\frac{B_{2j}}{(2j)!} \, (2j - 2)! \, z^{1 - 2j} = \frac{B_{2j}}{2j (2j - 1) z^{2j - 1}}$ của chuỗi Stirling. Công thức Euler-Maclaurin cho nhiều hơn, cụ thể là các cận tường minh.

::: check chk:asxp-watson
1. Tìm khai triển của $\int_0^\infty e^{-xt} \cos t \, dt$ từ bổ đề Watson, và so sánh với giá trị chính xác $\frac{x}{x^2 + 1}$.
2. Cho $f(t) = e^{\sqrt t}$. Các số $\lambda_n$ và $a_n$ là gì, và ba số hạng đầu tiên của khai triển của $\int_0^\infty e^{-xt + \sqrt t} \, dt$ là gì?
3. Cho $f(t) = \frac{1}{1 + t}$ với $t \le 5$ và $f(t) = 0$ với $t > 5$. Khai triển của $\int_0^\infty e^{-xt} f(t) \, dt$ khác khai triển ứng với $\frac{1}{1 + t}$ thế nào?
:::
