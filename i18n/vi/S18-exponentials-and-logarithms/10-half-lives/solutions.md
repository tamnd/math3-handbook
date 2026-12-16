---
title: "Lời giải"
source: content/S18-exponentials-and-logarithms/10-half-lives/solutions.md
source_hash: "8deba7ff"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hlf-doubling-time
1. $T = \frac{\log 2}{\log 1.08} \approx 9.01$ năm.
2. Hệ số là 1,3 trong 6 năm, nên $T = \frac{6 \log 2}{\log 1.3} \approx 15.9$ năm.
3. $2^{12/3} = 16$, và $2^{1/3} \approx 1.26$.
4. $8 = 2^3$, nên ba lần nhân đôi: $Q(t + 3T) = 2^3 Q(t)$.
:::

::: answer chk:hlf-half-life
1. $H = \frac{\log 2}{\log \frac{1}{0.9}} \approx 6.58$ giờ.
2. $80 \left(\frac12\right)^{40/8.02} \approx 2.5$ mg.
3. Một ngày là 6 chu kỳ bán rã: $\frac{1}{64}$.
4. $2 - \frac{1}{2^{n-1}} > 1.99$ khi $2^{n-1} > 100$, nên từ $n = 8$.
:::

::: answer chk:hlf-rule-of-70
1. Quy tắc: 35, 10 và 5 năm. Chính xác: 35,0; 10,24 và 5,29 năm.
2. Khoảng $\frac{70}{1.2} \approx 58$ năm.
3. Quy tắc: 7 %. Chính xác: $2^{0.1} - 1 \approx 7.18$ %.
4. $1.98 < T < 2.67$. Giá trị chính xác là 2,31.
:::

::: answer chk:hlf-dating
1. $\frac14 = \left(\frac12\right)^2$, hai chu kỳ bán rã: 11 460 năm.
2. $5730 \log_2 1.25 \approx 1840$ năm.
3. $\left(\frac12\right)^{1000/5730} \approx 0.886$.
4. $5730 \log_2 \frac{0.62}{0.60} \approx 270$ năm.
:::

::: answer chk:hlf-semi-log
1. $\log 3 \approx 0.477$ và $\log 30 \approx 1.477$ bước.
2. Hệ số 16 trong 5 đơn vị là 4 lần nhân đôi, nên $T = 1.25$ và $Q(t) = 40 \cdot 2^{t/1.25}$.
3. $Q(t) = 1000 \cdot 10^{-0.15t} \approx 1000 \cdot 0.708^t$, và $H = \frac{0.301}{0.15} \approx 2.0$.
4. Với $t$ nhỏ đồ thị gần như nằm ngang gần $\log 101$, và với $t$ lớn nó tiến gần tới đường thẳng $t \log 2$.
:::

## Bài tập

::: solution exr:hlf-compute
1. 3,80 giờ. 2. 10,24 giờ. 3. 0,63 giờ. 4. Chu kỳ bán rã 13,5 giờ. 5. Chu kỳ bán rã 3 giờ. 6. Chu kỳ bán rã $\frac{\ln 2}{0.1} \approx 6.93$ giờ.
:::

::: solution exr:hlf-table
640, 320, 160, 80, 40 và 20 g. Khối lượng nhỏ hơn 1 g khi $640 \left(\frac12\right)^{t/3} < 1$, tức là $t > 3 \log_2 640 \approx 28.0$ ngày.
:::

::: solution exr:hlf-forms
$T = \frac{\log 2}{\log 1.26} \approx 3.00$, nên $Q(t) \approx 5 \cdot 2^{t/3}$. $H = \frac{\log 2}{\log 1.25} \approx 3.11$, nên $R(t) \approx 80 \left(\frac12\right)^{t/3.11}$.
:::

::: solution exr:hlf-mental
Quy tắc: 70, 20, 10 và 2 năm. Chính xác: 69,66; 20,15; 10,24 và 2,31 năm. Với 35 % sai số là 13 %.
:::

::: solution exr:hlf-carbon-quick
5730, 17 190 và 22 920 năm. 11 460 năm là hai chu kỳ bán rã, nên còn lại $\frac14$.
:::

::: solution exr:hlf-caffeine
1. $5 \log_2 100 \approx 33.2$ giờ sau 8:00, vào khoảng 17:13 ngày hôm sau.
2. Lúc 23:00 tách thứ nhất còn $100 \left(\frac12\right)^3 = 12.5$ mg và tách thứ hai còn $100 \left(\frac12\right)^2 = 25$ mg. Tổng cộng 37,5 mg.
:::

::: solution exr:hlf-two-doses
Trong 3 giờ hệ số là $\frac{45}{120} = 0.375$, nên $H = \frac{3 \log 2}{\log \frac{1}{0.375}} \approx 2.12$ giờ. Hệ số mỗi giờ là $b = 0.375^{1/3} \approx 0.721$, và liều thuốc là $\frac{120}{b} \approx 166$ mg.
:::

::: solution exr:hlf-factor-k
Theo @prop:hlf-base-two, $Q(t + s) = Q(t) \, 2^{s/T}$. Số này bằng $k \, Q(t)$ khi và chỉ khi $2^{s/T} = k$, tức là $s = T \log_2 k$. Với 6 %, $T \approx 11.90$ và $T \log_2 3 \approx 18.9$ năm.
:::

::: solution exr:hlf-transistors
Hệ số là $\frac{5.7 \cdot 10^{10}}{2300} \approx 2.48 \cdot 10^7$. Lôgarit cơ số 2 của nó khoảng 24,6, nên trong 50 năm có 24,6 lần nhân đôi, và $T \approx 2.0$ năm.
:::

::: solution exr:hlf-any-interval
Quy nạp: $A_1 = D$, và $A_{n+1} = q A_n + D = D(1 + q + \cdots + q^n)$. Nhân tổng $S = 1 + q + \cdots + q^{n-1}$ với $1 - q$: các số hạng triệt tiêu theo từng cặp, và $(1 - q) S = 1 - q^n$. Vì $q^n > 0$, $A_n < \frac{D}{1 - q}$. Ở đây $q = 2^{-4/3} \approx 0.397$, và mức này khoảng 166 mg.
:::

::: solution exr:hlf-continuous
$e^{0.02T} = 2$ cho $T = \frac{\ln 2}{0.02} \approx 34.66$ năm. Quy tắc 70 cho 35 năm, và quy tắc 69,3 là chính xác.
:::

::: solution exr:hlf-cloth
$5730 \log_2 \frac{1}{0.92} \approx 690$ năm. Với $0.92 \cdot 1.01$ và $\frac{0.92}{1.01}$, các tuổi là khoảng 610 và 770 năm.
:::

::: solution exr:hlf-fit
Các lôgarit là 3,08; 3,28; 3,49; 3,68; 3,90 và 4,10, gần như nằm trên một đường thẳng. Một đường xu hướng qua $(0, 3.08)$ và $(5, 4.10)$ có hệ số góc $0.204$. Vậy $b \approx 10^{0.204} \approx 1.60$, $N(t) \approx 1200 \cdot 1.60^t$, và $T \approx \frac{0.301}{0.204} \approx 1.48$ giờ.
:::

::: solution exr:hlf-half-from-slope
Từ 800 xuống 50 là hệ số $\frac{1}{16}$, bốn lần giảm một nửa trong 12 đơn vị, nên $H = 3$. Khi đó $Q(t) = a \left(\frac12\right)^{t/3}$ với $a = 800 \cdot 2^{2/3} \approx 1270$.
:::

::: hint exr:hlf-seventy-two
Gợi ý. Với $L = \frac{100 \ln 2}{p}$, hãy chứng tỏ rằng $L < \frac{72}{p} < L + \ln 2$ khi $\frac{72 - 69.31}{p} < 0.693$. Với câu hỏi thứ hai, so sánh $\frac{69.3}{p} + 0.35$ với $L$ và với $L + \ln 2$. Nó nằm giữa hai số đó với mọi $p > 0.05$.
:::

::: hint exr:hlf-uranium
Gợi ý. Đi ngược thời gian $t$ triệu năm nhân mỗi lượng với $2^{t/H}$. Vậy tỉ số được nhân với $2^{t/704 - t/4470}$. Giải $2^{t/704 - t/4470} = \frac{3}{0.72}$. Đáp số là khoảng 1700 triệu năm trước.
:::

::: hint exr:hlf-not-converse
Gợi ý. Nếu $n \le t < n + 1$, thì $n + 1 \le t + 1 < n + 2$. Một mô hình hàm mũ đồng biến, nhưng $Q$ không đổi trong mỗi giờ. Định lý nói rằng một mô hình có thời gian nhân đôi, chứ không nói rằng một hàm số có thời gian nhân đôi là một mô hình.
:::
