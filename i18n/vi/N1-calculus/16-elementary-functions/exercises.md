---
title: Bài tập
source: content/N1-calculus/16-elementary-functions/exercises.md
source_hash: "e13b6ca1"
translator: agent
reviewed_by: ""
---

::: exercise exr:elem-derivatives {level=1}
Tìm các đạo hàm, và cho biết mỗi công thức đúng trên tập nào.

1. $e^{\sin x}$.
2. $\ln(\cos x)$.
3. $2^x$ và $x^{\sqrt 2}$.
4. $\arctan(e^x)$.
5. $x \ln x - x$.
:::

::: exercise exr:elem-series-values {level=1}
1. Tính $\exp(0.1)$ từ các số hạng đến $x^3/3!$, và chặn sai số bằng phần đuôi của chuỗi.
2. Tính $\cos(0.5)$ từ các số hạng đến $x^4/4!$, và chặn sai số bằng số hạng tiếp theo, theo @thm:alternating-series-test.
3. Tính $\sinh(0.2)$ từ hai số hạng của chuỗi của nó.
:::

::: exercise exr:elem-log-rules {level=1}
1. Rút gọn $\ln 8 / \ln 2$ và $e^{3 \ln 2 - \ln 4}$.
2. Giải phương trình $3^x = 7 \cdot 2^x$.
3. Giải phương trình $\ln x + \ln(x - 1) = \ln 6$ với $x > 1$.
4. Số nào lớn hơn, $2^{100}$ hay $10^{30}$? Dùng $\log_{10} 2 = 0.30103$.
:::

::: exercise exr:elem-limits {level=1}
Tìm mỗi giới hạn, kèm một lý do lấy từ chương này.

1. $\dfrac{e^x - 1}{x}$ khi $x \to 0$.
2. $\dfrac{\ln(1 + x)}{x}$ khi $x \to 0$.
3. $x \ln x$ khi $x \to 0$ từ bên phải.
4. $n^{1/n}$ khi $n \to \infty$.
5. $\dfrac{x^{100}}{1.01^x}$ khi $x \to \infty$.
:::

::: exercise exr:elem-special-values {level=1}
Chỉ dùng các đẳng thức từ @sec:elem-sin-cos đến @sec:elem-irrational.

1. Tìm $\sin(\pi/3)$ và $\cos(\pi/3)$ từ $\sin(\pi/6) = 1/2$.
2. Tìm $\sin(3\pi/4)$, $\cos(-2\pi/3)$ và $\tan(5\pi/6)$.
3. Tìm $\arctan \sqrt 3$ và $\arctan(-1)$.
:::

::: exercise exr:elem-exp-inequalities {level=2}
1. @prop:elem-exp-positive cho $e^x \ge 1 + x$. Chứng minh rằng $e^x > 1 + x$ với mọi $x \ne 0$: áp dụng @prop:derivative-sign-monotone cho $e^x - 1 - x$ trên $[0, \infty)$ và trên $(-\infty, 0]$.
2. Suy ra $\ln(1 + x) < x$ và $\ln(1 + x) > x/(1 + x)$ với mọi $x > -1$ và $x \ne 0$.
3. Suy ra $(1 + 1/n)^n < e < (1 + 1/n)^{n+1}$ với $n \ge 1$.
:::

::: exercise exr:elem-double-angle {level=2}
1. Chứng minh $\cos 3x = 4 \cos^3 x - 3 \cos x$ và $\sin^2 x = (1 - \cos 2x)/2$.
2. Chứng minh $\tan 2x = 2 \tan x / (1 - \tan^2 x)$ tại những điểm mà cả hai vế đều xác định.
3. Tìm $\int_0^\pi \sin^2 x \, dx$ bằng phần 1.
:::

::: exercise exr:elem-arcsin {level=2}
1. Chứng minh rằng $\sin$ tăng ngặt trên $[-\pi/2, \pi/2]$, với ảnh $[-1, 1]$.
2. Gọi $\arcsin : [-1, 1] \to [-\pi/2, \pi/2]$ là hàm ngược của nó. Chứng minh rằng $\arcsin' y = 1/\sqrt{1 - y^2}$ với $-1 < y < 1$.
3. Giải thích vì sao công thức không đúng tại $y = \pm 1$.
:::

::: exercise exr:elem-exp-unique {level=2}
1. Cho $f$ khả vi trên $\mathbb{R}$ với $f' = f$ và $f(0) = 1$. Chứng minh rằng $f = \exp$. Hãy lấy đạo hàm của $f(x) e^{-x}$.
2. Cho $f' = c f$ với một hằng số $c$. Chứng minh rằng $f(x) = f(0) e^{cx}$.
3. Chứng minh theo cùng cách rằng một hàm có $f'' = -f$, $f(0) = 0$ và $f'(0) = 1$ chính là $\sin$. Hãy lấy đạo hàm của $(f - \sin)^2 + (f' - \cos)^2$.
:::

::: exercise exr:elem-ln2-series {level=2 compute=true}
1. Đặt $L(t) = \ln \dfrac{1 + t}{1 - t}$ với $|t| < 1$. Chứng minh rằng $L'(t) = \dfrac{2}{1 - t^2}$, và dùng @thm:power-series-differentiable để suy ra $L(t) = 2\big(t + t^3/3 + t^5/5 + \cdots\big)$.
2. Với $t = 1/3$, chứng minh rằng $\ln 2 = 2 \sum_{k \ge 0} \dfrac{1}{(2k + 1)\, 3^{2k+1}}$. Chặn phần đuôi sau $n$ số hạng bằng một chuỗi hình học.
3. Viết chương trình tính các tổng riêng với $n = 1, 2, 3, 5, 10$, và so sánh chúng với $\ln 2 = 0.693147180559945$. Cần bao nhiêu số hạng để sai số nhỏ hơn $10^{-15}$?
4. Giá trị $t$ nào cho $\ln m$, và $|t|$ có thể lớn đến đâu khi $m \in [1/\sqrt2, \sqrt2)$, như trong hàm `Log` của @sec:elem-powers?
:::

::: exercise exr:elem-hyperbolic {level=2}
1. Chứng minh $\cosh 2x = \cosh^2 x + \sinh^2 x$ và $\sinh 2x = 2 \sinh x \cosh x$.
2. Đặt $\tanh x = \sinh x / \cosh x$. Chứng minh rằng $\tanh$ là một song ánh tăng ngặt từ $\mathbb{R}$ lên $(-1, 1)$, và hàm ngược của nó là $\operatorname{artanh} y = \tfrac12 \ln \dfrac{1 + y}{1 - y}$.
3. So sánh phần 2 với hàm $L$ của @exr:elem-ln2-series.
:::

::: exercise exr:elem-tan-addition {level=2}
1. Chứng minh $\tan(x + y) = \dfrac{\tan x + \tan y}{1 - \tan x \tan y}$ tại những điểm mà mọi số hạng đều xác định.
2. Suy ra $\arctan \tfrac12 + \arctan \tfrac13 = \pi/4$. Trước hết hãy kiểm tra rằng tổng nằm trong $(0, \pi/2)$.
3. Chứng minh công thức Machin $4 \arctan \tfrac15 - \arctan \tfrac1{239} = \pi/4$. Trước hết hãy tính $\tan(2 \arctan \tfrac15) = \tfrac5{12}$ và $\tan(4 \arctan \tfrac15) = \tfrac{120}{119}$.
:::

::: exercise exr:elem-addition-series {level=3}
Chứng minh công thức cộng $\sin(x + y) = \sin x \cos y + \cos x \sin y$ trực tiếp từ chuỗi, như @thm:exp-add đã làm với $\exp$. Viết vế phải thành tổng của hai tích Cauchy, gom các số hạng bậc $2n + 1$, và dùng định lý nhị thức.
:::

::: exercise exr:elem-log-integral-route {level=3}
Đi theo con đường còn lại của @rem:elem-two-routes. Định nghĩa $L(x) = \int_1^x dt/t$ với $x > 0$, và không dùng chuỗi.

1. Chứng minh rằng $L(xy) = L(x) + L(y)$. Cố định $y$ và lấy đạo hàm của $L(xy)$ theo $x$.
2. Chứng minh rằng $L$ tăng ngặt, $L(2^n) = n L(2)$, và ảnh của $L$ là $\mathbb{R}$.
3. Gọi $E$ là hàm ngược của $L$. Chứng minh rằng $E' = E$ và $E(0) = 1$, và suy ra từ @exr:elem-exp-unique rằng $E = \exp$.
:::

::: exercise exr:elem-functional-equation {level=3}
Cho $f : \mathbb{R} \to \mathbb{R}$ liên tục, không đồng nhất bằng 0, với $f(x + y) = f(x) f(y)$ với mọi $x$ và $y$.

1. Chứng minh rằng $f(x) > 0$ với mọi $x$ và $f(0) = 1$.
2. Đặt $a = f(1)$. Chứng minh rằng $f(r) = a^r$ với mỗi số hữu tỉ $r$.
3. Suy ra $f(x) = a^x$ với mọi số thực $x$.
4. Tìm mọi hàm liên tục $g : (0, \infty) \to \mathbb{R}$ thỏa mãn $g(xy) = g(x) + g(y)$.
:::

::: exercise exr:elem-e-bounds {level=3}
1. Từ @exr:elem-exp-inequalities, chứng minh rằng $0 < e - (1 + 1/n)^n < e/n$.
2. Chứng minh khẳng định mạnh hơn $n\big(e - (1 + 1/n)^n\big) \to e/2$. Dùng $\ln(1 + x) = x - x^2/2 + R(x)$ với $|R(x)| \le |x|^3$ khi $|x| \le \tfrac12$.
3. So sánh: cần bao nhiêu số hạng của $\sum 1/k!$, và cần $n$ lớn đến đâu trong $(1 + 1/n)^n$, để sai số đối với $e$ nhỏ hơn $10^{-6}$?
:::

::: exercise exr:elem-pi-three {level=3}
Đặt $s_n = n \sin(\pi/n)$ và $t_n = n \tan(\pi/n)$ với $n \ge 3$.

1. Chứng minh $t_{2n} = \dfrac{2 s_n t_n}{s_n + t_n}$ và $s_{2n} = \sqrt{s_n t_{2n}}$. Dùng $\tan(x/2) = \sin x / (1 + \cos x)$.
2. Bắt đầu từ $s_6 = 3$ và $t_6 = 2\sqrt3$, tính $s_{12}, t_{12}, s_{24}, t_{24}$ bằng hai quy tắc này. So sánh với bảng của @sec:elem-irrational.
3. Chứng minh rằng $t_{2n} - s_{2n} < (t_n - s_n)/2$, để phương pháp hội tụ.
:::

::: exercise exr:elem-float-cos-tan {level=3 compute=true}
1. Viết một hàm `Cos` theo kiểu của hàm `Sin` ở @sec:elem-pi, với cùng phép rút gọn và cùng chuỗi, và kiểm thử nó với `math.Cos` trên $[-10^5, 10^5]$. Trường hợp nào của lệnh `switch` thay đổi?
2. Trong `float64`, số gần $\pi/2$ nhất là `math.Pi/2` $= 1.5707963267948966$, và nó khác $\pi/2$ khoảng $6.12 \times 10^{-17}$. Hãy dự đoán $\tan$ của số này bằng $\tan(\pi/2 - h) = 1/\tan h \approx 1/h$, và so sánh với `math.Tan(math.Pi/2)`.
3. Giải thích vì sao `math.Cos(math.Pi/2)` khác 0, và tìm giá trị của nó từ phần 2.
:::

::: exercise exr:elem-pi-squared {level=4 source=aigner2018}
Chứng minh rằng $\pi^2$ là số vô tỉ. Giả sử $\pi^2 = a/b$, lấy $f(x) = x^n (1 - x)^n / n!$, và khảo sát
$$ G(x) = b^n \big(\pi^{2n} f(x) - \pi^{2n-2} f''(x) + \pi^{2n-4} f^{(4)}(x) - \cdots + (-1)^n f^{(2n)}(x)\big) . $$
Chứng minh rằng $G(0)$ và $G(1)$ là số nguyên, rằng $\big(G'(x) \sin \pi x - \pi G(x) \cos \pi x\big)' = \pi^2 a^n f(x) \sin \pi x$, và rằng $\pi a^n \int_0^1 f(x) \sin \pi x \, dx$ là một số nguyên nằm ngặt giữa 0 và 1 khi $n$ lớn.
:::

## Cùng trao đổi

- Ở phổ thông, $\sin$ được định nghĩa bằng tam giác, còn chương này định nghĩa nó bằng một chuỗi. Hãy cùng một người bạn thảo luận xem mỗi định nghĩa làm cho những sự kiện nào trở nên dễ, và mỗi định nghĩa phải vất vả với những sự kiện nào. Định nghĩa bằng tam giác dùng một khái niệm nào mà ta chưa định nghĩa?
- Ở đây số $\pi$ là hai lần không điểm đầu tiên của một chuỗi. Hãy thảo luận vì sao đây là cùng một số với tỉ số giữa độ dài của một đường tròn và đường kính của nó, và còn thiếu gì để chứng minh điều đó.
- Hãy giải thích cho một người bạn, bằng @fig:elem-exp-partial-sums, vì sao chuỗi của $\exp$ hội tụ với mỗi $x$, và vì sao máy tính vẫn rút gọn $x$ thành một số $r$ nhỏ trước khi cộng chuỗi.
- Một dự án nhỏ: viết một chương trình tính $\pi$ bằng chuỗi Leibniz, bằng các đa giác của Archimedes như trong @exr:elem-pi-three, và bằng công thức Machin. Với mỗi phương pháp, in ra số chữ số đúng sau 10, 100 và 1000 bước, và vẽ ba đường cong trên cùng một đồ thị.
