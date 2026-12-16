---
title: Lời giải
source: content/S20-sequences-and-series/05-geometric-sums/solutions.md
source_hash: "f03df7f0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gsm-formula
1. Số hạng cuối là $2 \cdot 5^7$, nên có 8 số hạng, và tổng là $2 \cdot \frac{5^8 - 1}{4} = 195\,312$.
2. $4 \cdot \frac{3^n - 1}{2} = 4372$ cho $3^n = 2187 = 3^7$, nên $n = 7$.
3. $S_n = 2\left(2^n - 1\right)$, nên theo @prop:gsm-sums-rule với $c = 2$ và $r = 2$, $a_1 = 2$ và công bội là 2.
:::

::: answer chk:gsm-factor
1. $x^4 - 1 = (x - 1)\left(x^3 + x^2 + x + 1\right)$. Ngoài ra $x^3 + x^2 + x + 1 = x^2(x + 1) + (x + 1)$, nên $x^4 - 1 = (x - 1)(x + 1)\left(x^2 + 1\right)$.
2. $15 = 3 \cdot 5$, nên theo @prop:gsm-not-prime, cả $2^3 - 1 = 7$ lẫn $2^5 - 1 = 31$ đều là ước của $2^{15} - 1 = 32\,767$.
3. $a = 2$, $r = -3$, $n = 6$: $2 \cdot \frac{1 - (-3)^6}{1 + 3} = \frac{2(1 - 729)}{4} = -364$.
4. Tám số hạng với $a = 3^5$ và $r = 3$: $243 \cdot \frac{3^8 - 1}{2} = 243 \cdot 3280 = 797\,040$.
:::

::: answer chk:gsm-savings
1. $n = 20$ quý: $250 \cdot \frac{1.01^{20} - 1}{0.01} \approx 5504.75$.
2. $P = \frac{30\,000 \cdot 0.04}{1.04^{10} - 1} \approx 2498.73$.
3. Với $g = i$, công bội $q$ bằng 1, và @thm:gsm-sum không có phân số. Mỗi số hạng trong $n$ số hạng bằng $D(1 + i)^{n-1}$, nên kế hoạch có $nD(1 + i)^{n-1}$.
:::

::: answer chk:gsm-loans
1. $5000 \cdot 1.03^{-4} \approx 4442.44$.
2. $300 \cdot \frac{1 - 1.005^{-60}}{0.005} \approx 15\,517.67$.
3. $P = \frac{9000 \cdot 0.01}{1 - 1.01^{-24}} \approx 423.66$. Hàng đầu tiên: tiền lãi 90,00; trả bớt nợ 333,66; nợ còn lại 8666,34.
4. $3547.93 \cdot 1.06^4 \approx 4479.18$, khớp với bảng nếu không kể sai số làm tròn.
:::

::: answer chk:gsm-how-long
1. $n = -\frac{\log(1 - \frac{50}{150})}{\log 1.01} \approx 40.7$, nên cần 41 khoản trả.
2. Tiền lãi của một tháng là 160, lớn hơn khoản trả. Theo @prop:gsm-how-many, khoản nợ không bao giờ giảm, và nó tăng lên.
3. Lời mời B có giá trị hiện tại $3600 \cdot \frac{1 - 1.04^{-3}}{0.04} \approx 9990.33$, nên lời mời B rẻ hơn một chút.
:::

## Bài tập

::: solution exr:gsm-sums
(a) Tám số hạng: $5 \cdot \frac{3^8 - 1}{2} = 16\,400$. (b) Bảy số hạng: $\frac{1 - 3^{-7}}{1 - \frac13} = \frac{3}{2} \cdot \frac{2186}{2187} = \frac{1093}{729}$. (c) $1024 = 2 \cdot 2^9$, nên có 10 số hạng với $r = -2$: $2 \cdot \frac{1 - (-2)^{10}}{3} = -682$.
:::

::: solution exr:gsm-count-terms
(a) $2916 = 4 \cdot 3^6$, nên có 7 số hạng, và tổng là $4 \cdot \frac{3^7 - 1}{2} = 4372$. (b) $31.25 = 1000 \cdot \left(\frac12\right)^5$, nên có 6 số hạng, và tổng là $2000\left(1 - \frac{1}{64}\right) = 1968.75$.
:::

::: solution exr:gsm-st-ives
$7 + 49 + 343 + 2401 = 7 \cdot \frac{7^4 - 1}{6} = 2800$. Số này là $2801 - 1$: số 2801 của cuộn giấy cói là cùng tổng đó với số hạng 1 ở đầu. Nếu tính cả người đàn ông thì tổng là 2801.
:::

::: solution exr:gsm-annuity-values
(a) $150 \cdot \frac{1.0035^{180} - 1}{0.0035} \approx 37\,523.42$. (b) $1.0035 \cdot 37\,523.42 \approx 37\,654.75$. Cô gửi vào $180 \cdot 150 = 27\,000$, nên 10 523,42 trong (a) là tiền lãi.
:::

::: solution exr:gsm-present-values
$2000 \cdot \frac{1 - 1.04^{-8}}{0.04} \approx 13\,465.49$. Riêng khoản trả cuối cùng có giá trị hiện tại $2000 \cdot 1.04^{-8} \approx 1461.38$.
:::

::: solution exr:gsm-loan-payment
$P = \frac{15\,000 \cdot 0.006}{1 - 1.006^{-48}} \approx 360.59$. Tổng các khoản trả là $48 \cdot 360.59 = 17\,308.32$, nên tiền lãi khoảng 2308,32.
:::

::: solution exr:gsm-table
$P = \frac{6000 \cdot 0.08}{1 - 1.08^{-3}} \approx 2328.20$. Năm 1: tiền lãi 480,00; trả bớt nợ 1848,20; nợ còn lại 4151,80. Năm 2: tiền lãi 332,14; trả bớt nợ 1996,06; nợ còn lại 2155,74. Năm 3: tiền lãi 172,46; trả bớt nợ 2155,74; nợ còn lại 0,00. Các phần trả bớt nợ tăng theo thừa số 1,08.
:::

::: solution exr:gsm-factor-numbers
(a) $12 = 2 \cdot 6 = 3 \cdot 4 = 4 \cdot 3 = 6 \cdot 2$. Theo @prop:gsm-not-prime, $2^2 - 1 = 3$, $2^3 - 1 = 7$, $2^4 - 1 = 15$ và $2^6 - 1 = 63$ đều là ước của $2^{12} - 1$. (b) $2^{12} - 1 = 4095 = 63 \cdot 65 = 3^2 \cdot 5 \cdot 7 \cdot 13$.
:::

::: solution exr:gsm-find-ratio
$3\left(1 + r + r^2\right) = 39$ cho $r^2 + r - 12 = 0$, nên $(r - 3)(r + 4) = 0$. Với $r = 3$: $3 + 9 + 27$. Với $r = -4$: $3 - 12 + 48$.
:::

::: solution exr:gsm-from-sums
$S_n = 1 \cdot \left(4^n - 1\right)$, nên theo @prop:gsm-sums-rule với $c = 1$ và $r = 4$, $a_1 = 3$ và công bội là 4. Khi đó $a_6 = 3 \cdot 4^5 = 3072$. Kiểm tra: $S_2 - S_1 = 15 - 3 = 12 = 3 \cdot 4$.
:::

::: solution exr:gsm-divides
Theo @prop:gsm-difference, $x - y$ là ước của $x^n - y^n$. (a) $7 - 1 = 6$. (b) $11 - 4 = 7$. (c) Với $n$ lẻ, $5^n + 1 = 5^n - (-1)^n$, và $5 - (-1) = 6$ là ước của nó.
:::

::: solution exr:gsm-pension
(a) Giá trị hiện tại của lương hưu: $1500 \cdot \frac{1 - 1.003^{-240}}{0.003} \approx 256\,361.41$. (b) $P \cdot \frac{1.004^{420} - 1}{0.004} = 256\,361.41$ cho $P \approx 176.90$ mỗi tháng.
:::

::: solution exr:gsm-how-long-loan
Tiền lãi của tháng thứ nhất là 60. Với 400: $n = -\frac{\log 0.85}{\log 1.005} \approx 32.6$, nên cần 33 khoản trả. Với 250: $n = -\frac{\log 0.76}{\log 1.005} \approx 55.0$, nên cần 56 khoản trả. Lúc đầu, chỉ phần lớn hơn tiền lãi mới trả bớt nợ: 340 so với 190, gần gấp đôi.
:::

::: solution exr:gsm-phone
Các khoản trả có giá trị hiện tại $40 \cdot \frac{1 - 1.01^{-24}}{0.01} \approx 849.74$, nhỏ hơn 900, nên trả hằng tháng rẻ hơn. Tổng của chúng là 960, nhưng con số này bỏ qua tiền lãi mà số tiền sinh ra cho đến khi mỗi khoản trả đến hạn.
:::

::: hint exr:gsm-perfect
Gợi ý. Các ước của $N = 2^{n-1}p$ là $2^k$ và $2^k p$ với $k = 0, 1, \dots, n - 1$. Cộng tất cả chúng bằng @thm:gsm-sum, và chứng tỏ rằng tổng bằng $2N$.
:::

::: hint exr:gsm-weighted-sum
Gợi ý. Tính $T - xT$. Kết quả là một tổng của cấp số nhân trừ đi một số hạng. Đáp số là $T = \frac{1 - (n + 1)x^n + nx^{n+1}}{(1 - x)^2}$.
:::

::: hint exr:gsm-bound
Gợi ý. Mỗi khoản trả thêm vào cộng thêm một giá trị hiện tại dương. Trong @thm:gsm-present, số $(1 + i)^{-n}$ là số dương. Một quỹ $\frac{P}{i}$ chi trả tiền lãi $P$ mỗi kỳ và không bao giờ giảm đi.
:::
