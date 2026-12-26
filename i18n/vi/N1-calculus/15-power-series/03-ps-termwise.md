---
title: Lấy đạo hàm và tích phân từng số hạng
source: content/N1-calculus/15-power-series/03-ps-termwise.md
source_hash: "406c3272"
translator: agent
reviewed_by: ""
---

Lấy đạo hàm chuỗi hình học theo từng số hạng:
$$ \frac{d}{dx} \bigl(1 + x + x^2 + x^3 + \cdots\bigr) \overset{?}{=} 1 + 2x + 3x^2 + \cdots . $$
Vế trái là đạo hàm của $1/(1 - x)$, bằng $1/(1 - x)^2$ theo @thm:derivative-rules. Vế phải là $\sum (n + 1) x^n$, có tổng $1/(1 - x)^2$ với $|x| < 1$ theo @ex:ser-cauchy-geometric. Quy tắc này sai với các chuỗi hàm tổng quát (Chương 14), nhưng với chuỗi lũy thừa thì nó đúng bên trong bán kính.

Ta gọi $\sum_{n=1}^\infty n c_n x^{n-1}$ là chuỗi đạo hàm của $\sum_{n=0}^\infty c_n x^n$; đó là chuỗi các đạo hàm của các số hạng. Chuỗi tích phân $\sum_{n=0}^\infty c_n x^{n+1}/(n + 1)$ là chuỗi các nguyên hàm của các số hạng mà triệt tiêu tại 0.

::: lemma lem:ps-derived-radius (Cùng một bán kính)
Một chuỗi lũy thừa, chuỗi đạo hàm của nó và chuỗi tích phân của nó có cùng bán kính hội tụ.
:::

::: proof
Với $x \ne 0$, chuỗi đạo hàm là $\frac1x \sum n c_n x^n$, và chuỗi tích phân là $x \sum c_n x^n/(n + 1)$. Vậy chỉ cần so sánh bán kính hội tụ của $\sum c_n x^n$, $\sum n c_n x^n$ và $\sum c_n x^n/(n + 1)$. Theo @thm:cauchy-hadamard, ta so sánh
$$ \rho = \limsup \sqrt[n]{|c_n|} , \qquad \limsup \sqrt[n]{n} \sqrt[n]{|c_n|} , \qquad \limsup \frac{\sqrt[n]{|c_n|}}{\sqrt[n]{n + 1}} . $$
Ở đây $\sqrt[n]{n} \to 1$ theo @prop:seq-nth-root-n, và $\sqrt[n]{n + 1} \to 1$, vì $\sqrt[n]{n} \le \sqrt[n]{n + 1} \le \sqrt[n]{2} \sqrt[n]{n}$ và $\sqrt[n]{2} \to 1$ theo @prop:seq-root-of-constant.

Còn lại phải chứng minh: nếu $u_n \ge 0$ và $v_n \to 1$ thì $\limsup u_n v_n = \limsup u_n = \rho$. Cho $0 < \varepsilon < 1$. Kể từ một chỉ số nào đó, $(1 - \varepsilon) u_n \le u_n v_n \le (1 + \varepsilon) u_n$, nên $(1 - \varepsilon)\rho \le \limsup u_n v_n \le (1 + \varepsilon)\rho$ khi $\rho < \infty$, và $\varepsilon$ là tùy ý. Khi $\rho = \infty$, bất đẳng thức bên trái cho thấy cả hai đều bằng $\infty$.
:::

::: lean lem:ps-derived-radius
:::

::: theorem thm:power-series-differentiable (Lấy đạo hàm từng số hạng)
Cho $f(x) = \sum_{n=0}^\infty c_n x^n$ có bán kính hội tụ $R > 0$. Khi đó $f$ khả vi trên $(-R, R)$, và
$$ f'(x) = \sum_{n=1}^\infty n c_n x^{n-1} \qquad\text{với } |x| < R , $$ {#eq:ps-derivative}
trong đó chuỗi đạo hàm có cùng bán kính $R$.
:::

::: proof
Cố định $x_0$ với $|x_0| < R$, và chọn $r$ với $|x_0| < r < R$. Đạo hàm của tổng riêng $s_N(x) = \sum_{n=0}^N c_n x^n$ là tổng riêng $s_N'$ của chuỗi đạo hàm. Chuỗi này có bán kính $R$ theo @lem:ps-derived-radius, nên theo @thm:ps-uniform, các $s_N'$ hội tụ đều trên $[-r, r]$ về tổng $g$ của nó. Ngoài ra $s_N(0) = c_0$ hội tụ. Vậy @thm:uniform-limit-derivative cho thấy $f = \lim s_N$ khả vi trên $[-r, r]$ với $f' = g$. Vì $x_0$ nằm bên trong $(-r, r)$, đây là đạo hàm của $f$ tại $x_0$.
:::

::: lean thm:power-series-differentiable
:::

Chuỗi đạo hàm lại là một chuỗi lũy thừa có bán kính $R$, nên định lý lại áp dụng được cho nó.

::: corollary cor:ps-smooth (Chuỗi lũy thừa là hàm trơn)
Cho $f(x) = \sum c_n x^n$ có bán kính $R > 0$. Khi đó $f$ có đạo hàm mọi cấp trên $(-R, R)$, nên nó thuộc lớp $C^k$ với mọi $k$ (@def:class-ck), và
$$ f^{(k)}(x) = \sum_{n=k}^\infty n(n - 1) \cdots (n - k + 1) \, c_n x^{n-k} . $$
Nói riêng $f^{(k)}(0) = k! \, c_k$, tức là
$$ c_k = \frac{f^{(k)}(0)}{k!} \qquad\text{với } k = 0, 1, 2, \dots $$ {#eq:ps-coefficient}
:::

::: proof
Quy nạp theo $k$ với @thm:power-series-differentiable. Mỗi $f^{(k)}$ khả vi, nên nó liên tục. Tại $x = 0$, chỉ có số hạng với $n = k$ là khác 0, và nó bằng $k!\, c_k$.
:::

::: lean cor:ps-smooth
:::

::: corollary cor:ps-uniqueness (Tính duy nhất của các hệ số)
Nếu $\sum a_n x^n$ và $\sum b_n x^n$ hội tụ và có cùng tổng trên một khoảng $(-\delta, \delta)$ với $\delta > 0$ thì $a_n = b_n$ với mọi $n$.
:::

::: proof
Tổng chung $f$ có $a_n = f^{(n)}(0)/n! = b_n$ theo @eq:ps-coefficient. Các đạo hàm tại 0 chỉ dùng các giá trị của $f$ ở gần 0.
:::

::: lean cor:ps-uniqueness
:::

Tính duy nhất có nghĩa là mọi cách tìm một chuỗi lũy thừa cho một hàm số đều cho cùng các hệ số. Tích phân từng số hạng suy ra từ đạo hàm từng số hạng.

::: proposition prop:ps-integrate (Tích phân từng số hạng)
Cho $f(x) = \sum c_n x^n$ có bán kính $R > 0$. Với $|x| < R$,
$$ \int_0^x f(t) \, dt = \sum_{n=0}^\infty \frac{c_n}{n + 1} x^{n+1} . $$
:::

::: proof
Gọi $F$ là tổng của chuỗi tích phân. Nó có bán kính $R$ theo @lem:ps-derived-radius, và chuỗi đạo hàm của nó là $\sum c_n x^n$, nên $F' = f$ trên $(-R, R)$ theo @thm:power-series-differentiable. Hàm $f$ liên tục, và @thm:ftc-second cho $\int_0^x f = F(x) - F(0) = F(x)$.
:::

::: lean prop:ps-integrate
:::

@thm:uniform-limit-integral cho một chứng minh thứ hai. Tích phân chuỗi hình học cho hai chuỗi mới.

::: example ex:ps-log-arctan (Hai chuỗi nhận được bằng tích phân)
1. Với $|t| < 1$, @prop:ser-geometric cho $\frac{1}{1 + t} = \sum_{n=0}^\infty (-1)^n t^n$. Lấy tích phân từ 0 đến $x$ bằng @prop:ps-integrate, và dời chỉ số:
$$ L(x) = \int_0^x \frac{dt}{1 + t} = \sum_{n=1}^\infty \frac{(-1)^{n+1}}{n} x^n = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots \qquad\text{với } |x| < 1 . $$ {#eq:ps-log-series}
Chương 16 chứng minh rằng $L(x) = \ln(1 + x)$.
2. Tương tự, $\frac{1}{1 + t^2} = \sum (-1)^n t^{2n}$ với $|t| < 1$ cho
$$ A(x) = \int_0^x \frac{dt}{1 + t^2} = \sum_{n=0}^\infty \frac{(-1)^n}{2n + 1} x^{2n+1} = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots \qquad\text{với } |x| < 1 . $$ {#eq:ps-arctan-series}
Chương 16 chứng minh rằng $A(x) = \arctan x$.
:::

@fig:ps-termwise vẽ chuỗi đạo hàm của chuỗi hình học.

::: figure fig:ps-termwise {fig=n1-termwise-derivative width=1}
Lấy đạo hàm từng số hạng của chuỗi hình học. (a) $f(x) = 1/(1 - x)$ và các tổng riêng $s_4$ và $s_8$ của nó. (b) $f'(x) = 1/(1 - x)^2$ và các đạo hàm $s_4'$ và $s_8'$, là các tổng riêng của chuỗi đạo hàm. Cả hai đều hội tụ trên $(-1, 1)$; các đạo hàm tiến lại gần chậm hơn ở gần các đầu mút.
:::

Chuỗi @eq:ps-log-series tại $x = -\frac12$ cho một chuỗi hội tụ nhanh tới $\ln 2$, vì $L(-\tfrac12) = \ln \tfrac12 = -\ln 2$:
$$ \ln 2 = \sum_{n=1}^\infty \frac{1}{n \, 2^n} = \frac12 + \frac18 + \frac{1}{24} + \cdots . $$

::: example ex:ps-ln2 (Mười số hạng cho ln 2)
Phần đuôi sau $N$ số hạng là
$$ \sum_{n > N} \frac{1}{n \, 2^n} \le \frac{1}{N + 1} \sum_{n > N} \frac{1}{2^n} = \frac{1}{(N + 1) \, 2^N} . $$
Với $N = 10$, tổng riêng là $0.693064856\dots$ và cận là $8.88 \times 10^{-5}$. Vì $\ln 2 = 0.693147180\dots$, sai số là $8.23 \times 10^{-5}$, gần với cận. Hai mươi số hạng cho sai số nhỏ hơn $4.6 \times 10^{-8}$.
:::

::: pitfall pit:ps-termwise-ends
Tại các đầu mút, một chuỗi và chuỗi đạo hàm của nó có thể khác nhau. Chuỗi $\sum x^n/n^2$ hội tụ trên $[-1, 1]$, nhưng chuỗi đạo hàm $\sum x^{n-1}/n$ của nó phân kỳ tại $x = 1$. Tích phân có thể thêm một đầu mút: $\sum (-1)^n x^n$ phân kỳ tại $x = 1$, nhưng @eq:ps-log-series hội tụ tại đó. Cũng cần chú ý chỉ số: chuỗi đạo hàm bắt đầu từ $n = 1$.
:::

::: check chk:ps-termwise
1. Lấy đạo hàm $\sum_{n=0}^\infty x^n$ hai lần để tìm một chuỗi lũy thừa cho $2/(1 - x)^3$.
2. Tìm $f^{(5)}(0)$ với $f(x) = \sum_{n=0}^\infty (n + 1)^2 x^n$.
3. Tìm một chuỗi lũy thừa cho $\int_0^x \frac{dt}{1 - t^2}$ trên $(-1, 1)$.
:::
