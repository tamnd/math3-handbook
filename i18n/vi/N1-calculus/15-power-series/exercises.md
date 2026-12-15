---
title: Bài tập
source: content/N1-calculus/15-power-series/exercises.md
source_hash: "320f7e16"
translator: agent
reviewed_by: ""
---

::: exercise exr:ps-radii {level=1}
Tìm bán kính hội tụ của mỗi chuỗi.

1. $\sum_{n=1}^\infty \frac{x^n}{n \, 3^n}$.
2. $\sum_{n=1}^\infty \frac{n!}{n^n} x^n$. Dùng $(1 + 1/n)^n \to e$ (@def:euler-number).
3. $\sum_{n=0}^\infty \frac{x^{3n}}{8^n}$.
4. $\sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{(2n + 1)!}$.
:::

::: exercise exr:ps-interval-ends {level=1}
Tìm khoảng hội tụ, có xét cả hai đầu mút.

1. $\sum_{n=1}^\infty \frac{(x + 1)^n}{\sqrt n}$.
2. $\sum_{n=1}^\infty n x^n$.
3. $\sum_{n=1}^\infty \frac{x^n}{n^2 \, 4^n}$.
:::

::: exercise exr:ps-coefficients {level=1}
Dùng @eq:ps-coefficient và một chuỗi đã biết, không tính đạo hàm.

1. Cho $f(x) = \frac{1}{1 + x^2}$. Tìm $f'''(0)$ và $f^{(10)}(0)$.
2. Cho $g(x) = \frac{x^2}{1 - x}$. Tìm $g^{(5)}(0)$.
:::

::: exercise exr:ps-differentiate-geometric {level=1}
1. Lấy đạo hàm $\sum x^n = \frac{1}{1 - x}$ rồi nhân với $x$ để chứng minh rằng $\sum_{n=1}^\infty n x^n = \frac{x}{(1 - x)^2}$ với $|x| < 1$. Suy ra $\sum_{n=1}^\infty \frac{n}{2^n} = 2$.
2. Lặp lại bước đó để chứng minh $\sum_{n=1}^\infty n^2 x^n = \frac{x(1 + x)}{(1 - x)^3}$, và tìm $\sum_{n=1}^\infty \frac{n^2}{2^n}$.
:::

::: exercise exr:ps-artanh {level=2 compute=true}
1. Dùng @eq:ps-log-series tại $x$ và tại $-x$ để chứng minh rằng, với $|x| < 1$,
$$ L(x) - L(-x) = 2 \sum_{n=0}^\infty \frac{x^{2n+1}}{2n + 1} . $$
2. Với $L(x) = \ln(1 + x)$ theo Chương 16, đặt $x = \frac13$ để được $\ln 2 = 2 \sum_{n=0}^\infty \frac{1}{(2n + 1) \, 3^{2n+1}}$.
3. Chứng minh rằng phần đuôi kể từ số hạng $n = N$ không vượt quá $\frac98 \cdot \frac{2}{(2N + 1) \, 3^{2N+1}}$. Cần bao nhiêu số hạng để có $\ln 2$ với sai số dưới $10^{-10}$? Tính tổng bằng một chương trình, và so sánh với 20 số hạng của @ex:ps-ln2.
:::

::: exercise exr:ps-ratio-not-enough {level=2}
Cho $c_n = (2 + (-1)^n)^n$, tức là $c_n = 3^n$ khi $n$ chẵn và $c_n = 1$ khi $n$ lẻ.

1. Chứng minh rằng $c_{n+1}/c_n$ không có giới hạn, nên không áp dụng được @prop:ps-ratio-radius.
2. Tìm bán kính hội tụ của $\sum c_n x^n$ bằng @thm:cauchy-hadamard.
3. Xét sự hội tụ tại cả hai đầu mút.
:::

::: exercise exr:ps-cube-root {level=2 compute=true}
1. Kiểm tra rằng $2 = \bigl(\frac54\bigr)^3 \bigl(1 + \frac{3}{125}\bigr)$, nên $\sqrt[3]{2} = \frac54 \bigl(1 + \frac{3}{125}\bigr)^{1/3}$.
2. Viết năm hệ số đầu $\binom{1/3}{n}$, và chứng minh rằng kể từ $n = 1$, các số hạng của chuỗi tại $x = \frac{3}{125}$ đan dấu và giảm về giá trị tuyệt đối.
3. Tìm số số hạng ít nhất cho $\sqrt[3]{2}$ với sai số được chứng minh là dưới $10^{-11}$, và tính giá trị đó bằng phân số chính xác.
:::

::: exercise exr:ps-ode {level=2}
1. Tìm mọi chuỗi lũy thừa $y(x) = \sum c_n x^n$ với $R > 0$ thỏa mãn $y' = y$ và $y(0) = 1$. Dùng @cor:ps-uniqueness.
2. Làm tương tự với $y'' = -y$ khi $y(0) = 0$ và $y'(0) = 1$, và khi $y(0) = 1$ và $y'(0) = 0$. Chương 16 đặt tên cho ba tổng này là $\exp$, $\sin$ và $\cos$, và Chương 17 chứng minh rằng các phương trình này không có nghiệm nào khác.
:::

::: exercise exr:ps-machin {level=2 compute=true}
Chạy `Pi` của `examples/N1/machin`, hoặc chương trình của riêng bạn cho @alg:machin, với $n = 10$, $100$ và $1000$ chữ số.

1. Ghi lại $K_5$, $K_{239}$ và $E$. Chứng minh rằng $K_m \approx (n + g)/(2 \log_{10} m)$.
2. Giải thích vì sao $g = 10$ vẫn đủ với $n = 10^6$.
3. Nếu chỉ dùng chuỗi cho $\arctan 1$ thì cần bao nhiêu số hạng cho $n = 1000$ chữ số?
:::

::: exercise exr:ps-fibonacci {level=2}
Cho $F_1 = F_2 = 1$ và $F_{n+2} = F_{n+1} + F_n$, và đặt $\varphi = (1 + \sqrt 5)/2$.

1. Dùng $F_{n+1}/F_n \to \varphi$ (@exr:seq-golden-ratio) để tìm bán kính hội tụ của $\sum F_{n+1} x^n$.
2. Chứng minh rằng $1/\varphi = (\sqrt 5 - 1)/2$ là nghiệm của $1 - x - x^2$ gần 0 nhất, và giải thích vì sao chuỗi của @ex:ps-fibonacci không thể hội tụ tại điểm này.
:::

::: exercise exr:ps-binomial-end {level=3}
Cho $B(x) = \sum \binom{1/2}{n} x^n = \sqrt{1 + x}$ với $|x| < 1$.

1. Chứng minh rằng chuỗi hội tụ tại $x = 1$, và tổng của nó là $\sqrt 2$.
2. Chứng minh rằng tại $x = -1$, mọi số hạng sau số hạng đầu tiên đều âm. Chứng minh rằng chuỗi hội tụ tại đó và
$$ 1 - \frac12 - \frac18 - \frac{1}{16} - \frac{5}{128} - \cdots = 0 . $$
:::

::: exercise exr:ps-log2-direct {level=3}
Chứng minh $1 - \frac12 + \frac13 - \cdots = \ln 2$ mà không dùng @thm:abel, từ $\ln 2 = \int_0^1 \frac{dt}{1 + t}$ (Chương 11 và 16). Viết $\frac{1}{1 + t}$ thành một tổng hình học hữu hạn cộng với một phần dư, lấy tích phân, và chặn tích phân của phần dư bởi $\frac{1}{n + 1}$.
:::

::: exercise exr:ps-recenter {level=3}
Cho $f(x) = \sum c_n x^n$ có bán kính $R > 0$, và cho $|a| < R$. Chứng minh rằng $f$ giải tích tại $a$: với $|x - a| < R - |a|$,
$$ f(x) = \sum_{k=0}^\infty b_k (x - a)^k \qquad\text{với}\qquad b_k = \sum_{n=k}^\infty \binom{n}{k} c_n a^{n-k} . $$
Kết luận bằng @cor:ps-smooth rằng $b_k = f^{(k)}(a)/k!$.
:::

::: exercise exr:ps-harmonic-product {level=3}
Đặt $H_n = 1 + \frac12 + \dots + \frac1n$.

1. Chứng minh rằng $\sum H_n x^n$ có bán kính hội tụ 1. Dùng $1 \le H_n \le n$.
2. Dùng @ex:ps-product-examples và $\sum_{n \ge 1} x^n/n = -\ln(1 - x)$ (Chương 16) để tìm $\sum_{n=1}^\infty \frac{H_n}{2^n}$.
3. Lấy đạo hàm $\sum H_n x^n \cdot (1 - x)$ và dùng @cor:ps-uniqueness để kiểm tra kết quả của phần 2 theo một cách khác.
:::

::: exercise exr:ps-tauber {level=4 source=tauber1897}
Cho $f(x) = \sum c_n x^n$ hội tụ với $|x| < 1$, cho $f(x) \to s$ khi $x \to 1^-$, và cho $n c_n \to 0$. Chứng minh rằng $\sum c_n$ hội tụ với tổng $s$. Sau đó tìm một chuỗi hội tụ có $f(x) \to s$ và $n c_n \not\to 0$, để thấy điều kiện này là đủ nhưng không cần.
:::

## Cùng trao đổi

- Chuỗi $\sum (-1)^n x^{2n}$ dừng lại tại $|x| = 1$, nhưng tổng $1/(1 + x^2)$ của nó trơn trên $\mathbb{R}$. Cùng một bạn, hãy liệt kê các lý do có thể, và kiểm tra chúng trên $1/(4 + x^2)$, có chuỗi với bán kính 2.
- Dùng @fig:ps-abel, giải thích cho một người bạn vì sao $1 - \frac12 + \frac13 - \cdots = \ln 2$ cần định lý Abel, và vì sao $1 - 1 + 1 - \cdots$ không bằng $\frac12$ mặc dù các tổng $1/(1 + x)$ dần tới $\frac12$.
- Một dự án nhỏ: viết một chương trình tính $\pi$ bằng @alg:machin và bằng chuỗi Leibniz $1 - \frac13 + \frac15 - \cdots$. Vẽ số chữ số đúng theo số số hạng cho cả hai cách.
