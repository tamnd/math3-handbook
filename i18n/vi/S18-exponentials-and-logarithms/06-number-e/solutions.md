---
title: "Lời giải"
source: content/S18-exponentials-and-logarithms/06-number-e/solutions.md
source_hash: "cbd2f25b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:enum-more-often
1. $a_3 = \frac{64}{27} \approx 2.370$.
2. Hệ số của một quý là $1.01$, nên số tiền là $5000 \cdot 1.01^4 \approx 5203.02$.
3. $\left(\frac34\right)^2 = 0.5625$ và $1 + 2 \cdot \left(-\frac14\right) = 0.5$. Vậy $0.5625 > 0.5$.
4. Lớn hơn: @prop:enum-rise với $n = 100$ cho $a_{99} < a_{100}$.
:::

::: answer chk:enum-limit
1. $b_4 = \frac{3125}{1024} \approx 3.052$. Vậy $e < 3.052$.
2. $2.594 < e < 2.853$, một khoảng có độ rộng $0.259$.
3. $a_{1000} \approx 2.7169$, và $e > a_{1000} > 2.7$.
4. $\frac3n \le 0.0001$ với $n \ge 30\,000$. Vậy $n = 30\,000$ là được.
:::

::: answer chk:enum-continuous
1. $2000 e^{0.12} \approx 2254.99$.
2. Hệ số của một năm là $e^{0.1} \approx 1.105\,17$, nên lãi suất là khoảng 10,517 %.
3. $\frac{0.5}{n} = \frac{1}{2n} = \frac1m$ và $n = \frac{m}{2}$, nên số tiền là $a_m^{0.5}$.
4. Hằng tháng: $1.005^{12} \approx 1.061\,68$. Liên tục: $e^{0.059} \approx 1.060\,78$. Lời mời 6 % cho nhiều hơn.
:::

::: answer chk:enum-natural-exp
1. $2^{0.5} < e^{0.5} < 3^{0.5}$, vì $2 < e < 3$ và $0.5 > 0$. Thứ tự đảo lại với $x = -1$: $3^{-1} < e^{-1} < 2^{-1}$.
2. $1.2 < e^{0.2} < \frac{1}{0.8} = 1.25$. Máy tính cho $1.2214$.
3. $\frac{e - 1}{1} \approx 1.718$, lớn hơn 1.
4. $y = 1 + x$. Tại $x = 1$ đường thẳng có độ cao 2, và $e > 2$.
:::

::: answer chk:enum-series
1. $5! = 120$, $6! = 720$ và $\frac{8!}{6!} = 7 \cdot 8 = 56$.
2. $a_4 = 1 + 1 + \frac12 \cdot \frac34 + \frac16 \cdot \frac34 \cdot \frac24 + \frac{1}{24} \cdot \frac34 \cdot \frac24 \cdot \frac14 = 2 + \frac38 + \frac{1}{16} + \frac{1}{256} = \frac{625}{256}$.
3. $s_5 = \frac{163}{60} \approx 2.716\,67$. Với $\frac{1}{5! \cdot 5} = \frac{1}{600}$, ta được $2.716\,66 < e \le \frac{1631}{600} \approx 2.718\,33$.
4. Với $k \ge 2$, số hạng bằng $\frac{1}{k!}$ nhân với các thừa số $1 - \frac{i}{n}$, và mỗi thừa số này nhỏ hơn 1.
:::

## Bài tập

::: solution exr:enum-table
$a_5 \approx 2.488$, $b_5 \approx 2.986$, $a_6 \approx 2.522$ và $b_6 \approx 2.942$. Vậy $2.522 < e < 2.942$, và khoảng với $n = 6$ là khoảng ngắn hơn.
:::

::: solution exr:enum-daily
$\left(1 + \frac{1}{365}\right)^{365} \approx 2.714\,57$, nhỏ hơn $e$ khoảng $0.0037$.
:::

::: solution exr:enum-three-banks
Hằng quý: $2500 \cdot 1.02^{12} \approx 3170.60$. Hằng tháng: $2500 \left(1 + \frac{0.08}{12}\right)^{36} \approx 3175.59$. Liên tục: $2500 e^{0.24} \approx 3178.12$.
:::

::: solution exr:enum-powers
$2^{1.5} \approx 2.828 < e^{1.5} \approx 4.482 < 3^{1.5} \approx 5.196$, nhưng $3^{-2} \approx 0.111 < e^{-2} \approx 0.135 < 2^{-2} = 0.25$. Với $0 < a < c$, @prop:rexp-base-order cho $a^x < c^x$ khi $x > 0$, và thứ tự ngược lại khi $x < 0$.
:::

::: solution exr:enum-factorials
$7! = 5040$ và $s_7 \approx 2.718\,254$. Với $\frac{1}{5040 \cdot 7} \approx 0.000\,028$, ta được $2.718\,253 < e < 2.718\,283$.
:::

::: solution exr:enum-present
$5000 e^{-0.18} \approx 4176.35$.
:::

::: solution exr:enum-offers
7 %; $e^{0.068} - 1 \approx 7.037$ %; $\left(1 + \frac{0.069}{12}\right)^{12} - 1 \approx 7.122$ %. Lời mời hằng tháng là tốt nhất.
:::

::: solution exr:enum-chord-bounds
$1.5 < e^{0.5} < 2$, $1.25 < e^{0.25} < 1.334$ và $1.1 < e^{0.1} < 1.112$. Máy tính cho $1.6487$, $1.2840$ và $1.1052$.
:::

::: solution exr:enum-any-rate
Thương bằng $\frac{(n + r)(n - 1)}{n(n - 1 + r)}$, và tử số nhỏ hơn mẫu số $r$ đơn vị. Đặt $x = -\frac{r}{n(n-1+r)}$. Khi đó $-1 < x < 0$, và bất đẳng thức Bernoulli chặt cho $(1 + x)^n > 1 + nx = \frac{n - 1}{n - 1 + r}$. Vậy
$$\frac{c_n}{c_{n-1}} = \left(1 + \frac{r}{n-1}\right)(1 + x)^n > \frac{n - 1 + r}{n - 1} \cdot \frac{n - 1}{n - 1 + r} = 1.$$
:::

::: solution exr:enum-ratio-one
(a) Cơ số lớn hơn 1, và $r \le k$; dùng @prop:rexp-order-real. (b) Bất đẳng thức Bernoulli cho $\left(1 - \frac{1}{m+1}\right)^k \ge 1 - \frac{k}{m+1} > 0$. Lấy nghịch đảo. (c) Cận bằng $1 + \frac{k}{m + 1 - k}$, và nó đến gần 1. Với $r = 0.05$, lấy $k = 1$: cận $1 + \frac1m$ nhỏ hơn $1.0001$ với $m > 10\,000$.
:::

::: solution exr:enum-left-chords
Lấy nghịch đảo trong $1 + h < e^h < \frac{1}{1-h}$: $1 - h < e^{-h} < \frac{1}{1+h}$. Vậy $1 - e^{-h}$ nằm giữa $1 - \frac{1}{1+h} = \frac{h}{1+h}$ và $h$. Chia cho $h$.
:::

::: solution exr:enum-minus
(a) $0.25$, $0.3487$ và $0.3660$. (b) $1 - \frac1n = \frac{n-1}{n} = \frac{1}{1 + \frac{1}{n-1}}$, và lũy thừa bậc $n$ cho $\frac{1}{b_{n-1}}$. Các số $b_{n-1}$ giảm về phía $e$, nên nghịch đảo của chúng tăng về phía $\frac1e$.
:::

::: solution exr:enum-e-squared
(a) $\left(1 + \frac1m\right)^{2m} = a_m^2$, và $0 < a_m < e$ cho $a_m^2 < e^2$. (b) $7.3743$ và $7.388\,995$; $e^2 \approx 7.389\,056$. Chuỗi gần hơn nhiều.
:::

::: solution exr:enum-doubling-time
$e^{0.65} \approx 1.916 < 2 < e^{0.7} \approx 2.014$, nên $e^{0.05t} = 2$ với một $t$ nằm giữa 13 và 14. Với $p$ %, thời gian $t = \frac{70}{p}$ cho hệ số $e^{0.7} \approx 2$.
:::

::: hint exr:enum-not-fraction
Gợi ý. Các số $q! \, e = p \cdot (q-1)!$ và $q! \, s_q$ là số tự nhiên. Hiệu của chúng lớn hơn 0 và nhiều nhất bằng $\frac1q < 1$.
:::

::: hint exr:enum-factorial-bounds
Gợi ý. (a) Trong tích, các thừa số $\frac{(k+1)^k}{k^k}$ triệt tiêu nhau theo chuỗi. (b) Mỗi $a_k$ nhỏ hơn $e$ và mỗi $b_k$ lớn hơn $e$, nên các tích nằm ở hai phía của $e^{n-1}$.
:::

::: hint exr:enum-pi
Gợi ý. $e^{\pi/e - 1} > \frac{\pi}{e}$. Nâng cả hai vế lên lũy thừa $e$.
:::
