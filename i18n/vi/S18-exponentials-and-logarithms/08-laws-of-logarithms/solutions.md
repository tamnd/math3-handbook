---
title: Lời giải
source: content/S18-exponentials-and-logarithms/08-laws-of-logarithms/solutions.md
source_hash: "c3be3734"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:logl-product
1. $16 \cdot 32 = 512 = 2^9$, và $\log_2 16 + \log_2 32 = 4 + 5 = 9$.
2. $\log 12 = 2 \log 2 + \log 3 \approx 1.0791$ và $\log 0.5 = -\log 2 \approx -0.3010$.
3. $\log_5 (4 \cdot 6.25) = \log_5 25 = 2$.
4. Ở $10 \log 4 \approx 6.02$ cm. Vì $4 = 2 \cdot 2$, $\log 4 = 2 \log 2$.
:::

::: answer chk:logl-quotient-power
1. $\log_6 36 = 2$.
2. $\sqrt[3]{16} = 2^{4/3}$, nên được $\frac43$. Tiếp theo, $\log 10^{-4.5} = -4.5$.
3. $2 \ln x + \ln y - 3$.
4. $\log_2 \frac{216}{27} = \log_2 8 = 3$.
5. $50 \cdot 0.4771 \approx 23.86$, nên có 24 chữ số.
:::

::: answer chk:logl-change-base
1. $\log_7 100 = \frac{2}{\log 7} \approx 2.367$, và $7^{2.367} \approx 100.1$.
2. $\log_{27} 3 = \frac13$, vì $27^{1/3} = 3$. Tiếp theo, $\log_9 27 = \frac{\log_3 27}{\log_3 9} = \frac32$.
3. $\log_{25} x = \frac{\log_5 x}{\log_5 25} = \frac12 \log_5 x$.
4. $\frac{\ln 5}{\ln 2} \cdot \frac{\ln 8}{\ln 5} = \frac{\ln 8}{\ln 2} = \log_2 8 = 3$.
:::

::: answer chk:logl-pitfalls
1. Không. $\log 2 + \log 3 = \log 6 \approx 0.778$, và $\log 5 \approx 0.699$.
2. $(\log 0.01)^2 = (-2)^2 = 4$ và $\log(0.01^2) = \log 10^{-4} = -4$.
3. $\frac{\log 81}{\log 3} = 4 = \log_3 81$ theo công thức đổi cơ số, và $\log 27 \approx 1.431$.
4. Với mọi $x > 0$. Khi $x < 0$ vế phải không có giá trị.
:::

::: answer chk:logl-tables
1. $\log 2.93 \approx 0.4669$ và $\log 0.0293 \approx -2 + 0.4669 = -1.5331$.
2. $0.3424 + 0.3979 = 0.7403$. Đây là $\log 5.5$, vì $2.2 \cdot 2.5 = 5.5$. Chữ số thập phân cuối cùng lệch 1 so với $0.7404$, vì mỗi giá trị của bảng đã được làm tròn.
3. $3 \cdot 2.5 = 7.5$.
4. Vạch $x$ ở khoảng cách $k \log x$. Từ 1 đến 2 khoảng cách là $0.301\,k$, và từ 9 đến 10 là $0.046\,k$. Các độ dài bằng nhau trên thang là các tỉ số bằng nhau, không phải các hiệu bằng nhau.
:::

## Bài tập

::: solution exr:logl-evaluate
$\log_2 8 = 3$, $\log_6 36 = 2$, $\log 100 = 2$, $\log_3 27 = 3$ và $\log_5 125^{1/4} = \frac34$.
:::

::: solution exr:logl-from-two
$\log 6 \approx 0.7781$, $\log 1.5 \approx 0.1761$, $\log 0.25 \approx -0.6020$, $\log 72 = 3\log 2 + 2\log 3 \approx 1.8572$, $\log 5 = 1 - \log 2 \approx 0.6990$ và $\log \sqrt{12} \approx 0.5396$.
:::

::: solution exr:logl-expand
1. $2 + 3 \log x$
2. $\log_2 x - 2 - \log_2 y$
3. $2 + \frac12 \ln x$
4. $2 \log_3 x + \frac13 \log_3 y - 2 - 4 \log_3 z$
:::

::: solution exr:logl-combine
1. $\log \frac{x y^2}{z^3}$
2. $\log_3 \frac{\sqrt{x}}{9}$
3. $\ln \frac{ae}{b}$
4. $\log \frac{8 \cdot 5}{10} = \log 4$
:::

::: solution exr:logl-calculator
$\log_5 17 \approx 1.760$, $\log_{0.5} 10 \approx -3.322$ và $\log_{12} 1000 \approx 2.780$.
:::

::: solution exr:logl-swap
$1$, $\frac12$, $-4$ và $\frac{\log_2 8}{\log_2 \sqrt{2}} = \frac{3}{1/2} = 6$.
:::

::: solution exr:logl-true-false
1. Sai: với $x = 10$, $\log 20 \approx 1.301$ và $2 \log 10 = 2$.
2. Đúng, theo quy tắc thương và $\log 10 = 1$.
3. Sai: với $x = 10$, $\log 20 \ne 2$.
4. Đúng, theo quy tắc lũy thừa với $r = \frac12$.
5. Sai: với $x = 100$, $\log 10^6 = 6$ và $2^3 = 8$.
:::

::: solution exr:logl-count-digits
$40 \cdot 0.84510 \approx 33.80$, nên $7^{40}$ có 34 chữ số. $1000 \cdot 0.30103 \approx 301.03$, nên $2^{1000}$ có 302 chữ số.
:::

::: solution exr:logl-paper-rule
Các kết quả là 6; 7,5 và 3,2. Để chia 8 cho 2,5, hãy đặt số 2,5 của thang C trên số 8 của thang D, và đọc thang D dưới số 1 của thang C.
:::

::: solution exr:logl-chain
Đổi cả ba lôgarit sang cơ số $e$: $\frac{\ln b}{\ln a} \cdot \frac{\ln c}{\ln b} \cdot \frac{\ln a}{\ln c} = 1$.
:::

::: solution exr:logl-power-base
Theo công thức đổi sang cơ số $b$, $\log_{b^m} x = \frac{\log_b x}{\log_b b^m} = \frac{1}{m} \log_b x$. Vậy $\log_8 32 = \frac13 \log_2 32 = \frac53$ và $\log_{\sqrt{3}} 27 = 2 \log_3 27 = 6$.
:::

::: solution exr:logl-swap-powers
Lôgarit cơ số $b$ của vế trái là $\log_b c \cdot \log_b a$, theo quy tắc lũy thừa. Lôgarit của vế phải là $\log_b a \cdot \log_b c$. Hai lôgarit bằng nhau thì hai số bằng nhau. Kiểm tra: $4^{\log_2 8} = 4^3 = 64$ và $8^{\log_2 4} = 8^2 = 64$.
:::

::: solution exr:logl-quotient-again
$\log_b \frac{x}{y} = \log_b \left(x \cdot \frac1y\right) = \log_b x + \log_b \frac1y = \log_b x - \log_b y$.
:::

::: solution exr:logl-sum-true
Đẳng thức đúng khi $a + b = ab$, tức là khi $b(a - 1) = a$. Với $a \le 1$ không có $b$ dương nào. Với $a > 1$, $b = \frac{a}{a - 1} > 1$. Hai cặp: $a = b = 2$, và $a = 3$, $b = 1.5$.
:::

::: solution exr:logl-bounds
$2^{10} > 10^3$ cho $10 \log 2 > 3$, và $2^{13} < 10^4$ cho $13 \log 2 < 4$. Vì $\log_2 10 = \frac{1}{\log 2}$, ta được $3.25 < \log_2 10 < \frac{10}{3}$.
:::

::: hint exr:logl-not-fraction
Gợi ý. Vì $\log_2 3 > 0$, giả sử $\log_2 3 = \frac{p}{q}$ với $p, q \ge 1$. Khi đó $3^q = 2^p$, và một vế là số lẻ trong khi vế kia là số chẵn. Với $\log 2 = \frac{p}{q}$, bạn được $2^q = 10^p = 2^p 5^p$. Chia cho $2^p$.
:::

::: hint exr:logl-squares-scale
Gợi ý. Vạch $x^2$ của thang A ở khoảng cách $\frac{k}{2} \log x^2 = k \log x$. Với $\sqrt{20}$, hãy tìm 20 trên nửa bên phải của thang A, và đọc được khoảng 4,47 trên thang D. Nửa bên trái của thang A chạy từ 1 đến 10, và nửa bên phải từ 10 đến 100.
:::

::: hint exr:logl-product-base
Gợi ý. Theo @prop:logl-swap, $\frac{1}{\log_{ab} x} = \log_x (ab)$. Dùng quy tắc tích. Ví dụ cho $\frac16 + \frac13 = \frac12$, nên $\log_8 x = 2$ và $x = 64$.
:::
