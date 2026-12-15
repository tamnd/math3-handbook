---
title: Lời giải
source: content/N1-calculus/15-power-series/solutions.md
source_hash: "bccb2008"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ps-radius
1. Tỉ số các hệ số là $\frac{(n + 1)^2}{3 n^2} \to \tfrac13$, nên $R = 3$ theo @prop:ps-ratio-radius.
2. $R = 2$. Tại $x = 4$ chuỗi $\sum \frac1n$ phân kỳ, và tại $x = 0$ chuỗi $\sum \frac{(-1)^n}{n}$ hội tụ, nên khoảng hội tụ là $[0, 4)$.
3. Không, theo @lem:ps-domination.
:::

::: answer chk:ps-uniform
1. $\bigl|\frac{x^4}{1 - x}\bigr| \le \frac{0.2^4}{0.8} = 0.002$.
2. Trên $[-\tfrac12, \tfrac12]$, $|x^n/n| \le 2^{-n}$, và tiêu chuẩn M (@thm:weierstrass-m-test) cho sự hội tụ đều. Trên $[-1, 0]$ các số hạng đan dấu và giảm về độ lớn, nên theo @eq:ser-alternating-bound phần đuôi sau $n$ số hạng không vượt quá $1/(n + 1)$, và sự hội tụ là đều.
3. Nó chỉ cho sự hội tụ đều trên $[-r, r]$ với $r < 1$, và không khoảng nào như vậy chứa $-1$. Phần 2 cùng với @thm:uniform-limit-continuous cho tính liên tục.
:::

::: answer chk:ps-termwise
1. $\frac{2}{(1 - x)^3} = \sum_{n=0}^\infty (n + 2)(n + 1) x^n$ với $|x| < 1$.
2. Theo @eq:ps-coefficient, $f^{(5)}(0) = 5! \, c_5 = 120 \cdot 36 = 4320$.
3. $\frac{1}{1 - t^2} = \sum t^{2n}$ với $|t| < 1$, và @prop:ps-integrate cho $\sum_{n=0}^\infty \frac{x^{2n+1}}{2n + 1}$.
:::

::: answer chk:ps-taylor-series
1. $\frac{1}{2 - x} = \sum_{n=0}^\infty \frac{x^n}{2^{n+1}}$ với bán kính 2, theo @cor:ps-uniqueness.
2. Các đạo hàm tại 1 là $1, 3, 6, 6$, nên $x^3 = 1 + 3(x - 1) + 3(x - 1)^2 + (x - 1)^3$.
3. $f = 0$, theo @thm:taylor-series-converges với $M = 1$ và $K = 2$.
:::

::: answer chk:ps-binomial
1. $(1 + x)^{1/3} = 1 + \frac{x}{3} - \frac{x^2}{9} + \frac{5 x^3}{81} - \cdots$.
2. $(1 + u)^{-1/2} = 1 - \frac{u}{2} + \frac{3 u^2}{8} - \cdots$. Với $u = -x^2$ ta được $1 + \frac{x^2}{2} + \frac{3 x^4}{8} + \cdots$ với $|x| < 1$.
3. Điểm 9 nằm ngoài bán kính 1. Viết $\sqrt{10} = 3 \sqrt{1 + 1/9}$ và dùng chuỗi tại $x = \frac19$.
:::

::: answer chk:ps-abel
1. $\sum 1$ phân kỳ, và $\frac{1}{1 - x} \to \infty$.
2. Giới hạn là $\frac12$, và $\sum (-1)^n$ phân kỳ.
3. Vòng lặp chạy khi $2k + 1 \le 110/\log_{10} 5 \approx 157.4$, nên $K_5 = 79$ số hạng.
:::

::: answer chk:ps-product
1. Hệ số của $x^n$ là số các số chẵn $k \le n$, tức là $1, 1, 2, 2$ với $n = 0, 1, 2, 3$.
2. $e_n = e_{n-1} - e_{n-2}$ cho $1, 1, 0, -1$.
3. Bán kính ít nhất là 2 theo @prop:ps-product. Nó có thể lớn hơn: $\frac{1 - x/3}{1 - x/2}$ và $\frac{1 - x/2}{1 - x/3}$ có bán kính 2 và 3, và tích của chúng bằng 1.
:::

## Bài tập

::: solution exr:ps-radii
1. Tỉ số các hệ số là $\frac{n}{3(n + 1)} \to \frac13$, nên $R = 3$.
2. $\frac{c_{n+1}}{c_n} = \frac{n^n}{(n + 1)^n} = \frac{1}{(1 + 1/n)^n} \to \frac1e$, nên $R = e$.
3. Chuỗi là chuỗi hình học $\sum (x^3/8)^n$. Nó hội tụ khi và chỉ khi $|x^3| < 8$, tức là $|x| < 2$, nên $R = 2$.
4. Với $x \ne 0$, tỉ số giá trị tuyệt đối của hai số hạng liên tiếp là $\frac{x^2}{(2n + 2)(2n + 3)} \to 0$, nên @thm:ratio-test cho $R = \infty$.
:::

::: solution exr:ps-interval-ends
1. $R = 1$ với tâm $-1$. Tại $x = 0$ chuỗi $\sum 1/\sqrt n$ phân kỳ theo @prop:p-series, và tại $x = -2$ chuỗi $\sum (-1)^n/\sqrt n$ hội tụ theo @thm:alternating-series-test. Khoảng hội tụ là $[-2, 0)$.
2. $R = 1$, và tại $x = \pm 1$ các số hạng $n (\pm 1)^n$ không dần tới 0. Khoảng hội tụ là $(-1, 1)$.
3. $R = 4$, và tại $x = \pm 4$ chuỗi là $\sum (\pm 1)^n/n^2$, hội tụ tuyệt đối. Khoảng hội tụ là $[-4, 4]$.
:::

::: solution exr:ps-coefficients
1. $f(x) = \sum (-1)^n x^{2n}$ với $|x| < 1$. Hệ số của $x^3$ bằng 0, nên $f'''(0) = 0$. Hệ số của $x^{10}$ là $(-1)^5 = -1$, nên $f^{(10)}(0) = -10! = -3628800$.
2. $g(x) = \sum_{n \ge 2} x^n$ với $|x| < 1$. Hệ số của $x^5$ là 1, nên $g^{(5)}(0) = 5! = 120$.
:::

::: solution exr:ps-differentiate-geometric
1. Theo @thm:power-series-differentiable, $\sum_{n \ge 1} n x^{n-1} = \frac{1}{(1 - x)^2}$. Nhân với $x$, và đặt $x = \frac12$.
2. Lấy đạo hàm $\sum n x^n = \frac{x}{(1 - x)^2}$:
$$ \sum_{n \ge 1} n^2 x^{n-1} = \frac{(1 - x)^2 + 2x(1 - x)}{(1 - x)^4} = \frac{1 + x}{(1 - x)^3} . $$
Nhân với $x$. Tại $x = \frac12$ tổng là $\frac{(1/2)(3/2)}{1/8} = 6$.
:::

::: solution exr:ps-artanh
1. $L(-x) = -\sum \frac{x^n}{n}$, nên $L(x) - L(-x) = \sum \frac{(-1)^{n+1} + 1}{n} x^n$, có hệ số bằng $\frac2n$ khi $n$ lẻ và bằng 0 khi $n$ chẵn.
2. $L(\frac13) - L(-\frac13) = \ln \frac43 - \ln \frac23 = \ln 2$.
3. Mỗi số hạng không vượt quá $\frac19$ số hạng trước nó, nên phần đuôi không vượt quá số hạng bị bỏ đầu tiên nhân với $1 + \frac19 + \frac{1}{81} + \dots = \frac98$. Chặn này là $1.02 \times 10^{-10}$ với $N = 9$ và $1.02 \times 10^{-11}$ với $N = 10$, nên 10 số hạng là đủ. Tổng của chúng là $0.6931471805498\ldots$, với sai số $1.01 \times 10^{-11}$. 20 số hạng của @ex:ps-ln2 chỉ cho $4.6 \times 10^{-8}$, vì chuỗi đó có tỉ số $\frac12$.
:::

::: solution exr:ps-ratio-not-enough
1. Với $n$ chẵn, $\frac{c_{n+1}}{c_n} = \frac{1}{3^n} \to 0$. Với $n$ lẻ, $\frac{c_{n+1}}{c_n} = 3^{n+1} \to \infty$. Vậy các tỉ số không có giới hạn.
2. $\sqrt[n]{c_n}$ bằng 3 khi $n$ chẵn và bằng 1 khi $n$ lẻ, nên $R = \frac13$.
3. Tại $x = \pm \frac13$ các số hạng với $n$ chẵn bằng 1, nên chuỗi phân kỳ tại cả hai đầu mút.
:::

::: solution exr:ps-cube-root
1. $\bigl(\frac54\bigr)^3 \cdot \frac{128}{125} = \frac{125}{64} \cdot \frac{128}{125} = 2$.
2. Các hệ số là $1, \frac13, -\frac19, \frac{5}{81}, -\frac{10}{243}$, và hai hệ số tiếp theo là $\frac{22}{729}$ và $-\frac{154}{6561}$. Vì $\binom{1/3}{n+1} = \binom{1/3}{n} \cdot \frac{1/3 - n}{n + 1}$, và thừa số này âm với giá trị tuyệt đối nhỏ hơn 1 khi $n \ge 1$, các số hạng đan dấu và giảm. Theo @thm:alternating-series-test, sai số không vượt quá số hạng bị bỏ đầu tiên.
3. Gọi $S_n$ là tổng các số hạng tới $x^n$. Sai số của $\frac54 S_n$ không vượt quá $\frac54 \bigl|\binom{1/3}{n+1}\bigr| x^{n+1}$. Giá trị này là $3.0 \times 10^{-10}$ với $n = 4$ và $5.6 \times 10^{-12}$ với $n = 5$. Vậy sáu số hạng là đủ, và
$$ \frac54 S_5 = \frac{23069843443}{18310546875} = 1.2599210499003\ldots , $$
với sai số thực là $5.5 \times 10^{-12}$.
:::

::: solution exr:ps-ode
1. Theo @thm:power-series-differentiable và @cor:ps-uniqueness, $y' = y$ có nghĩa là $(n + 1) c_{n+1} = c_n$. Với $c_0 = 1$ điều này cho $c_n = \frac{1}{n!}$, với $R = \infty$, và chuỗi này là một nghiệm.
2. $y'' = -y$ có nghĩa là $c_{n+2} = -\frac{c_n}{(n + 2)(n + 1)}$. Điều này cho $c_{2k+1} = \frac{(-1)^k}{(2k + 1)!}$ và $c_{2k} = 0$ trong trường hợp thứ nhất, và $c_{2k} = \frac{(-1)^k}{(2k)!}$ và $c_{2k+1} = 0$ trong trường hợp thứ hai, cả hai đều có $R = \infty$.
:::

::: solution exr:ps-machin
1. Hàm trả về $(K_5, K_{239}, E) = (14, 4, 260)$ với $n = 10$, $(79, 23, 1376)$ với $n = 100$ và $(722, 212, 12420)$ với $n = 1000$. Vòng lặp dừng khi $t = \lfloor S/m^{2k+1} \rfloor = 0$, tức là tại $k$ nhỏ nhất với $m^{2k+1} > S$, nên $2K_m + 1 \approx (n + g)/\log_{10} m$. Với $n = 1000$ và $g = 10$, điều này dự đoán $1010/1.398 \approx 722.5$ và $1010/4.757 \approx 212.3$.
2. $E = 16(K_5 + 1) + 4(K_{239} + 1)$ tăng như $12(n + g)$, khoảng $1.2 \times 10^7$ với $n = 10^6$, nên $E/10^g \approx 10^{-3}$. Bước 9 chỉ thất bại nếu $g$ chữ số sau chữ số thứ $n$ cách một bội của $10^g$ không quá $E$, điều này hiếm khi xảy ra. Khi đó `Pi` trả về `ErrUndecided`, và một $g$ lớn hơn sẽ quyết định được.
3. Các số hạng $b_k = \frac{1}{2k + 1}$ lồi, nên các phần đuôi $R_K = b_K - b_{K+1} + \cdots$ giảm, và $R_K + R_{K+1} = b_K$ cho $R_K \ge \frac{b_K}{2}$. Sai số của $K$ số hạng ít nhất là $\frac{2}{2K + 1}$, nên 1000 chữ số cần $K > 10^{1000}$.
:::

::: solution exr:ps-fibonacci
1. $\frac{F_{n+2}}{F_{n+1}} \to \varphi$, nên $R = \frac{1}{\varphi}$ theo @prop:ps-ratio-radius.
2. Các nghiệm của $1 - x - x^2$ là $\frac{-1 \pm \sqrt 5}{2}$, tức là $0.618\ldots$ và $-1.618\ldots$, và $\frac{\sqrt 5 - 1}{2} = \frac{2}{1 + \sqrt 5} = \frac{1}{\varphi}$. Theo @ex:ps-fibonacci, tổng là $\frac{1}{1 - x - x^2}$ với $|x| < \frac{1}{\varphi}$. Nếu chuỗi hội tụ tại $\frac{1}{\varphi}$ với tổng $s$ thì, vì các số hạng dương, $\frac{1}{1 - x - x^2} \le s$ với $0 < x < \frac{1}{\varphi}$. Nhưng $1 - x - x^2 \to 0^+$ khi $x \to \frac{1}{\varphi}$.
:::

::: hint exr:ps-binomial-end
1. Dùng $\binom{1/2}{n+1} = \binom{1/2}{n} \frac{1/2 - n}{n + 1}$ và $\bigl|\binom{1/2}{n}\bigr| \le \frac{1}{2n}$, rồi @thm:alternating-series-test và @thm:abel. 2. Với $0 < y < 1$, $\sum_{n=1}^N \bigl|\binom{1/2}{n}\bigr| y^n \le 1 - \sqrt{1 - y} \le 1$, nên các tổng riêng tại $x = -1$ giảm và luôn không nhỏ hơn 0. Sau đó dùng @thm:abel.
:::

::: hint exr:ps-log2-direct
$\frac{1}{1 + t} = \sum_{k=0}^{n-1} (-t)^k + \frac{(-t)^n}{1 + t}$. Lấy tích phân trên $[0, 1]$ được $\ln 2 = \sum_{k=0}^{n-1} \frac{(-1)^k}{k + 1} + (-1)^n \int_0^1 \frac{t^n}{1 + t} \, dt$, và $0 \le \int_0^1 \frac{t^n}{1 + t} \, dt \le \int_0^1 t^n \, dt = \frac{1}{n + 1}$.
:::

::: hint exr:ps-recenter
Khai triển $(a + h)^n$ theo định lý nhị thức. Chuỗi kép các giá trị tuyệt đối có tổng $\sum |c_n| (|a| + |h|)^n < \infty$, nên có thể lấy tổng theo thứ tự nào cũng được [@knopp1990]. Sau đó áp dụng @cor:ps-smooth cho $h \mapsto f(a + h)$.
:::

::: hint exr:ps-harmonic-product
1. So sánh với $\sum x^n$ và $\sum n x^n$. 2. Tổng là $\frac{\ln 2}{1/2} = 2 \ln 2 \approx 1.3863$. 3. Với $H_0 = 0$, các hệ số của $(1 - x) \sum H_n x^n$ là $H_n - H_{n-1} = \frac1n$. Vậy $(1 - x) \sum H_n x^n = \sum_{n \ge 1} \frac{x^n}{n}$, có đạo hàm là $\frac{1}{1 - x}$. So sánh với đạo hàm của $-\ln(1 - x)$ và dùng @prop:zero-derivative-constant.
:::

::: hint exr:ps-tauber
Đặt $s_N = \sum_{n \le N} c_n$. Khi đó $s_N - f(x) = \sum_{n \le N} c_n (1 - x^n) - \sum_{n > N} c_n x^n$. Dùng $1 - x^n \le n(1 - x)$ cho tổng thứ nhất và $|c_n| \le \varepsilon/n$ với $n$ lớn cho tổng thứ hai, và đặt $x = 1 - \frac1N$. Trung bình $\frac1N \sum_{n \le N} n |c_n|$ dần tới 0 vì $n c_n \to 0$. Với phần thứ hai, đặt $c_n = \frac1n$ khi $n$ là số chính phương và $c_n = 0$ trong các trường hợp còn lại.
:::
