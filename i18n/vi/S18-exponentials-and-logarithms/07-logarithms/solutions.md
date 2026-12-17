---
title: Lời giải
source: content/S18-exponentials-and-logarithms/07-logarithms/solutions.md
source_hash: "feec6c52"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:logd-question
1. Giữa 3 và 4, vì $3^3 = 27 < 50 < 81 = 3^4$.
2. $x = 3$, $x = -2$ và $x = \frac{1}{2}$.
3. $2^{2.3} \approx 4.92 < 5 < 5.10 \approx 2^{2.35}$, nên $x \approx 2.3$.
4. Mọi lũy thừa của $\frac{1}{3}$ đều dương, nên không lũy thừa nào bằng 0.
:::

::: answer chk:logd-definition
1. $2$, $-4$, $0$ và $\frac{1}{3}$.
2. $\log_6 216 = 3$, và $4^{1/2} = 2$.
3. $12$ và $-4$, theo @prop:logd-cancel.
4. $x = 5^{-1} = \frac{1}{5}$. Từ $x^4 = 16$ và $x > 0$, $x = 2$.
:::

::: answer chk:logd-common-natural
1. $5$, $-3$, $5$ và $0$.
2. $1000 \le 4321 < 10\,000$, nên $3 \le \log 4321 < 4$, và 4321 có 4 chữ số.
3. $\log 3^{50} = 50 \log 3 \approx 23.86$, nên $3^{50}$ có 24 chữ số.
4. Lớn hơn: $e < 10$, nên $\ln 10 > \ln e = 1 = \log 10$, vì $\ln$ đồng biến.
:::

::: answer chk:logd-graphs
1. Tập xác định là mọi $x > 0$, tập giá trị là mọi số thực, và điểm đó là $(5, 1)$.
2. $\log_3 10 > \log_3 9 = 2$, và $\log_{1/3} 10 < \log_{1/3} 9 = -2$.
3. Tập xác định là $x > -2$, và tiệm cận là $x = -2$.
4. Khi $x > 2^{20} = 1\,048\,576$.
:::

::: answer chk:logd-estimate
1. $2^5 > 5^2$, nên $\frac{5}{2} > \log_2 5$, một cận trên.
2. $10^2 > 3^4$, nên $\log 3 < \frac{2}{4} = 0.5$.
3. $8 = 2^3$, nên $\log_2 8 = 3$. Nếu $\log_2 3 = \frac{p}{q}$ thì $2^p = 3^q$, một số chẵn bằng một số lẻ.
4. Lớn hơn: $3^{12} = 531\,441 > 524\,288 = 2^{19}$. Chia cho $2^{12}$.
:::

## Bài tập

::: solution exr:logd-compute
$6$, $-3$, $7$, $\frac{1}{2}$, $\frac{3}{2}$ (vì $9^{3/2} = 27$) và $-4$ (vì $\left(\frac{1}{2}\right)^{-4} = 16$).
:::

::: solution exr:logd-forms
$\log_7 49 = 2$, $\log_2 \frac{1}{32} = -5$, $\log_{100} 10 = \frac{1}{2}$, $3^5 = 243$, $10^{-1} = 0.1$ và $e^0 = 1$.
:::

::: solution exr:logd-solve
$x = 3^5 = 243$. Từ $x^4 = 81$ và $x > 0$, $x = 3$. Từ $x + 1 = 8$, $x = 7$. Từ $2x = 6^0 = 1$, $x = \frac{1}{2}$. Cuối cùng, $x = \log_2 7 \approx 2.807$.
:::

::: solution exr:logd-search
$3^2 = 9 < 20 < 27 = 3^3$. Rồi $3^{2.7} \approx 19.42$ và $3^{2.8} \approx 21.67$, nên $2.7 < x < 2.8$. Rồi $3^{2.72} \approx 19.85$ và $3^{2.73} \approx 20.07$, nên $2.72 < x < 2.73$. Thương cho $2.7268\ldots$
:::

::: solution exr:logd-digits
$64 \log 2 \approx 19.27$, nên $2^{64}$ có 20 chữ số. $100 \log 5 \approx 69.90$, nên $5^{100}$ có 70 chữ số. $20 \log 7 \approx 16.90$, nên $7^{20}$ có 17 chữ số.
:::

::: solution exr:logd-domain
$x > -4$, với tiệm cận $x = -4$. $x < 5$, với tiệm cận $x = 5$. $x > 3$, với tiệm cận $x = 3$.
:::

::: solution exr:logd-bounds
$3^2 = 9 < 10 = 10^1$, nên $\frac{2}{1} < \log_3 10$ theo @prop:logd-estimate. $3^{21} > 10^{10}$, nên $\frac{21}{10} > \log_3 10$.
:::

::: solution exr:logd-compare-logs
$25 < 27 = 3^3$, nên $\log_3 25 < 3$, và $10 > 8 = 2^3$, nên $\log_2 10 > 3$. Vậy $\log_3 25 < 3 < \log_2 10$. Tương tự, $2 < 3$ cho $\log_3 2 < 1 < \log_2 3$.
:::

::: solution exr:logd-irrational-log2
Vì $1 < 2 < 10$, $0 < \log 2 < 1$. Giả sử $\log 2 = \frac{p}{q}$ với $p, q \ge 1$ là các số tự nhiên. Theo @prop:logd-estimate, $10^p = 2^q$. Số 5 chia hết $10^p$. Nó không chia hết $2^q$, vì ước nguyên tố duy nhất của nó là 2. Điều này không thể xảy ra.
:::

::: solution exr:logd-irrational-more
Nếu $\log_2 5 = \frac{p}{q}$ thì $p \ge 1$ và $2^p = 5^q$, một số chẵn bằng một số lẻ. Nếu $\log_3 2 = \frac{p}{q}$ thì $0 < \frac{p}{q} < 1$ và $3^p = 2^q$, một số lẻ bằng một số chẵn. Nhưng $\log_4 8 = \frac{3}{2}$ là một phân số, vì $4^{3/2} = 8$.
:::

::: solution exr:logd-slope-three
$c = \ln 3 \approx 1.0986$ và $h = \frac{1}{10c} \approx 0.0910$. Hệ số góc nằm giữa $1.0986$ và $\frac{10}{9} \cdot 1.0986 \approx 1.2207$. Máy tính bỏ túi cho khoảng $1.1554$. Hệ số góc của $10^x$ tại $(0, 1)$ là $\ln 10 \approx 2.303$.
:::

::: solution exr:logd-inverse
Tập giá trị của $2^x$ là mọi số dương, nên tập giá trị của $f$ là mọi $y > -1$. Từ $y = 3 \cdot 2^x - 1$ ta được $2^x = \frac{y + 1}{3}$, nên $f^{-1}(y) = \log_2 \frac{y + 1}{3}$, với tập xác định $y > -1$. Khi đó $f\left(f^{-1}(y)\right) = 3 \cdot \frac{y + 1}{3} - 1 = y$.
:::

::: solution exr:logd-bacteria
Sau $t$ phút đám vi khuẩn đã tăng lên $2^{t/20}$ lần. Từ $2^{t/20} = 1000$ ta được $t = 20 \log_2 1000 \approx 199.3$. Vì $9 < \log_2 1000 < 10$, $180 < t < 200$.
:::

::: hint exr:logd-first-digit
Gợi ý. Đặt $a = 10^f$, nên $n = a \cdot 10^k$ với $1 \le a < 10$: đây là ký hiệu khoa học, và chữ số đầu tiên của $n$ là phần nguyên của $a$. Bây giờ $d \le a < d + 1$ khi và chỉ khi $\log d \le f < \log (d + 1)$. Với $2^{100}$, $f = 0.103 < 0.301 = \log 2$, nên chữ số đầu tiên là 1.
:::

::: hint exr:logd-not-power
Gợi ý. Từ $\log_2 n = \frac{p}{q}$ bạn được $2^p = n^q$. Viết $n = 2^a m$ với $m$ lẻ. Nếu $m > 1$ thì $m$ chia hết $2^p$, nhưng ước lẻ duy nhất của một lũy thừa của 2 là 1.
:::

::: hint exr:logd-slower
Gợi ý. Khi $x < 0$, $2^x > 0 > x$. Khi $x \ge 0$, gọi $n$ là phần nguyên của $x$, nên $n \le x < n + 1$. Theo @prop:dbl-bernoulli, $2^x \ge 2^n \ge 1 + n > x$. Rồi áp dụng hàm số đồng biến $\log_2$ cho $2^x > x$ khi $x > 0$.
:::
