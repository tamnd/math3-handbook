---
title: Bài tập
source: content/N1-calculus/11-fundamental-theorem-calculus/exercises.md
source_hash: "c74b1946"
translator: agent
reviewed_by: ""
---

::: exercise exr:ftc-antiderivatives {level=1}
Tính các tích phân bằng nguyên hàm.

1. $\int_{-1}^{2} (x^2 + 1) \, dx$
2. $\int_0^4 (x - 2)^2 \, dx$
3. $\int_1^8 x^{1/3} \, dx$
4. $\int_1^4 \Big( \frac{1}{\sqrt x} + x \Big) \, dx$
5. $\int_1^2 \frac{x^2 - 1}{x^2} \, dx$
6. Tìm nguyên hàm $G$ của $3x^2 - 2$ trên $\mathbb{R}$ với $G(1) = 4$.
:::

::: exercise exr:ftc-derivatives-of-integrals {level=1}
Tìm đạo hàm của các hàm sau. Không tính các tích phân.

1. $\int_0^x \sqrt{1 + t^4} \, dt$
2. $\int_x^2 \frac{t^3}{1 + t^2} \, dt$
3. $\int_0^{x^3} \frac{dt}{1 + t^2}$
4. $\int_{-x}^{x} \sqrt{1 + t^2} \, dt$
:::

::: exercise exr:ftc-parts-practice {level=1}
1. Tính $\int_0^1 x^2 (1 - x)^2 \, dx$ bằng cách lấy tích phân từng phần hai lần, và kiểm tra kết quả bằng cách khai triển tích.
2. Tính $\int_0^1 x \sqrt{1 - x} \, dx$ bằng tích phân từng phần.
3. Tính $\int_1^2 x (x - 1)^5 \, dx$ bằng tích phân từng phần.
4. Cho $f$ và $g$ thuộc lớp $C^2$ trên một khoảng mở chứa $[a, b]$. Chứng minh rằng
$$ \int_a^b f g'' = \big[ f g' - f' g \big]_a^b + \int_a^b f'' g . $$
:::

::: exercise exr:ftc-substitution-practice {level=1}
Tính các tích phân bằng phép đổi biến.

1. $\int_0^2 \frac{x}{(x^2 + 1)^2} \, dx$
2. $\int_0^1 \sqrt{3x + 1} \, dx$
3. $\int_1^4 \frac{dx}{\sqrt{x} \, (1 + \sqrt{x})^2}$
4. $\int_{-2}^{2} x^3 (4 + x^2)^7 \, dx$
:::

::: exercise exr:ftc-variable-limits {level=2}
1. Cho $f$ liên tục trên $\mathbb{R}$ và $G(x) = \int_x^{x^2} f(t) \, dt$. Chứng minh rằng $G'(x) = 2x \, f(x^2) - f(x)$.
2. Kiểm tra công thức với $f(t) = t$ bằng cách tính $G$.
3. Đặt $H(x) = \int_x^{2x} \frac{dt}{1 + t^2}$ với $x > 0$. Tìm $H'$, chứng minh rằng $H$ đạt giá trị lớn nhất tại $x = 1/\sqrt2$, và chứng minh rằng $H(x) \le x/(1 + x^2)$.
:::

::: exercise exr:ftc-jumps {level=2}
Cho $f$ khả tích trên $[a, b]$, cho $a < c < b$, và giả sử các giới hạn một phía $f(c^-) = \lim_{t \to c^-} f(t)$ và $f(c^+) = \lim_{t \to c^+} f(t)$ tồn tại. Gọi $F$ là hàm tích phân của $f$.

1. Chứng minh rằng tại $c$, $F$ có đạo hàm bên phải bằng $f(c^+)$ và đạo hàm bên trái bằng $f(c^-)$.
2. Suy ra rằng $F$ khả vi tại $c$ khi và chỉ khi $f(c^-) = f(c^+)$. So sánh với @ex:ftc-one-point và @fig:ftc-chain.
:::

::: exercise exr:ftc-needs-integrable {level=2}
Đặt $G(x) = x^2 \sin(1/x^2)$ với $x \ne 0$ và $G(0) = 0$, với $\sin$ và $\cos$ như trong Chương 16.

1. Chứng minh rằng $G$ khả vi trên $\mathbb{R}$ với $G'(0) = 0$, và tính $G'(x)$ với $x \ne 0$.
2. Chứng minh rằng $G'$ không bị chặn trên $[0, 1]$. Dùng các điểm $x_n = 1/\sqrt{2\pi n}$.
3. Giải thích vì sao @thm:ftc-second không áp dụng được cho $G$ trên $[0, 1]$, dù $G$ là một nguyên hàm của $G'$ ở đó.
4. Giải thích vì sao điều này không thể xảy ra với một hàm liên tục: nếu $f$ liên tục trên $[a, b]$ và $G$ là một nguyên hàm của $f$ trên $[a, b]$, thì $\int_a^b f = [G]_a^b$.
:::

::: exercise exr:ftc-beta {level=2}
Với các số nguyên $m, n \ge 0$, đặt $B(m, n) = \int_0^1 x^m (1 - x)^n \, dx$.

1. Chứng minh rằng $B(m, n) = \frac{n}{m + 1} B(m + 1, n - 1)$ với $n \ge 1$.
2. Suy ra rằng $B(m, n) = \frac{m! \, n!}{(m + n + 1)!}$.
3. Kiểm tra giá trị $\tfrac1{30}$ của @ex:ftc-parts-polynomial và giá trị $\tfrac1{20}$ của @chk:ftc-parts.
:::

::: exercise exr:ftc-wallis-integrals {level=2}
Đặt $I_n = \int_0^1 (1 - x^2)^n \, dx$ như trong @ex:ftc-parts-recursion.

1. Chứng minh bằng quy nạp rằng $I_n = \frac{2^{2n} (n!)^2}{(2n + 1)!}$.
2. Khai triển $(1 - x^2)^n$ bằng định lý nhị thức và suy ra đẳng thức
$$ \sum_{k=0}^{n} \binom{n}{k} \frac{(-1)^k}{2k + 1} = \frac{2^{2n} (n!)^2}{(2n + 1)!} . $$
3. Không dùng công thức, mà dùng tính chất thứ tự của @thm:integral-properties, chứng minh rằng $I_n$ giảm theo $n$ và $I_n \ge \frac{1}{n + 1}$. Dùng $1 - x^2 \ge 1 - x$ trên $[0, 1]$.
:::

::: exercise exr:ftc-functional-equation {level=2}
Tìm mọi hàm liên tục $f$ trên $[0, \infty)$ với $f(x) > 0$ khi $x > 0$ và
$$ f(x)^2 = 2 \int_0^x f(t) \, dt \qquad\text{với mọi } x \ge 0 . $$
Trước hết hãy chứng minh rằng $f$ khả vi trên $(0, \infty)$.
:::

::: exercise exr:ftc-log-rules {level=2}
Gọi $\ell$ là hàm của @eq:ftc-log.

1. Chứng minh rằng $\ell(x^r) = r \, \ell(x)$ với $x > 0$ và mọi số hữu tỉ $r$.
2. Chứng minh rằng $1 - \frac1x \le \ell(x) \le x - 1$ với $x > 0$, và dấu bằng chỉ xảy ra tại $x = 1$.
3. Chứng minh rằng $\ell(x)/x \to 0$ khi $x \to \infty$. Dùng $\ell(x) = 2 \, \ell(\sqrt x)$.
4. Chứng minh rằng $n \big( 1 - x^{-1/n} \big) \le \ell(x) \le n \big( x^{1/n} - 1 \big)$ với $x > 0$ và $n \ge 1$, và tính hai cận này với $x = 2$ và $n = 10$.
:::

::: exercise exr:ftc-log-two {level=2 compute=true}
1. Chạy chương trình của @sec:ftc-logarithm, hoặc tự viết một chương trình, và tạo lại bảng các tổng dưới và tổng trên của $\ell(2)$. Cần $n$ lớn đến đâu để độ chênh nhỏ hơn $10^{-6}$?
2. Chứng minh rằng tổng dưới với $n$ đoạn con thỏa mãn
$$ \frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n} = 1 - \frac12 + \frac13 - \frac14 + \dots - \frac{1}{2n} . $$
3. Suy ra rằng chuỗi điều hòa đan dấu $\sum_{k \ge 1} (-1)^{k+1}/k$ của Chương 4 có tổng bằng $\ell(2)$.
:::

::: exercise exr:ftc-mean-value-link {level=2}
1. Cho $f$ liên tục trên $[a, b]$. Áp dụng định lý giá trị trung bình (@thm:mean-value) cho hàm tích phân của $f$ để được một điểm $c$ trong khoảng mở $(a, b)$ với $\int_a^b f = f(c)(b - a)$. So sánh với @prop:mean-value-integral.
2. Cho $G$ khả vi trên $[a, b]$ với đạo hàm liên tục. Dùng @thm:ftc-second và @prop:mean-value-integral để chứng minh rằng $G(b) - G(a) = G'(c)(b - a)$ với một $c \in [a, b]$ nào đó.
:::

::: exercise exr:ftc-log-characterization {level=2}
Cho $h : (0, \infty) \to \mathbb{R}$ thỏa mãn $h(xy) = h(x) + h(y)$ với mọi $x, y > 0$, và cho $h$ khả vi tại 1.

1. Chứng minh rằng $h(1) = 0$.
2. Chứng minh rằng $h$ khả vi tại mỗi $x > 0$, với $h'(x) = h'(1)/x$. Viết $h(x + k) - h(x) = h(1 + k/x)$.
3. Suy ra rằng $h = h'(1) \, \ell$.
:::

::: exercise exr:ftc-riemann-lebesgue {level=3}
Dùng các hàm $\sin$ và $\cos$ của Chương 16, với $\cos' = -\sin$ và $|\sin|, |\cos| \le 1$.

1. Cho $s$ là một hàm bậc thang trên $[a, b]$ (@exr:ri-step-functions). Chứng minh rằng $\int_a^b s(x) \sin(\lambda x) \, dx \to 0$ khi $\lambda \to \infty$.
2. Cho $f$ khả tích trên $[a, b]$. Chứng minh rằng $\int_a^b f(x) \sin(\lambda x) \, dx \to 0$ khi $\lambda \to \infty$. Lấy một phân hoạch $P$ với $\int_a^b f - L(f, P) < \varepsilon$, và một hàm bậc thang $s \le f$ với $\int_a^b s = L(f, P)$.
:::

::: exercise exr:ftc-young {level=3}
Cho $f$ liên tục và tăng ngặt trên $[0, \infty)$, với $f(0) = 0$ và $f(x) \to \infty$ khi $x \to \infty$. Gọi $f^{-1}$ là hàm ngược của nó trên $[0, \infty)$.

1. Vẽ đồ thị của $f$, hình chữ nhật $[0, a] \times [0, b]$, và các miền có diện tích là $\int_0^a f$ và $\int_0^b f^{-1}$. Dựa vào hình vẽ, giải thích vì sao $ab \le \int_0^a f + \int_0^b f^{-1}$.
2. Giả sử thêm rằng $f$ khả vi với đạo hàm liên tục. Chứng minh rằng $\int_0^a f + \int_0^{f(a)} f^{-1} = a f(a)$ bằng phép đổi biến $y = f(x)$ và tích phân từng phần.
3. Chứng minh bất đẳng thức Young $ab \le \int_0^a f + \int_0^b f^{-1}$ với mọi $a, b \ge 0$ dưới giả thiết của phần 2, với dấu bằng chỉ khi $b = f(a)$.
4. Cho $p, q > 1$ với $\frac1p + \frac1q = 1$. Suy ra rằng $ab \le \frac{a^p}{p} + \frac{b^q}{q}$ với $a, b \ge 0$.
:::

::: exercise exr:ftc-taylor-integral {level=3}
Cho $f$ thuộc lớp $C^{n+1}$ trên một khoảng mở chứa $[a, x]$.

1. Chứng minh bằng quy nạp theo $n$, dùng tích phân từng phần, rằng
$$ f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (x - a)^k + \frac{1}{n!} \int_a^x (x - t)^n f^{(n+1)}(t) \, dt . $$
2. Giả sử $|f^{(n+1)}| \le M$ trên $[a, x]$. Chứng minh rằng số hạng cuối có giá trị tuyệt đối không quá $M (x - a)^{n+1}/(n+1)!$, và so sánh với phần dư của Chương 9.
:::

::: exercise exr:ftc-integral-inequality {level=3}
Cho $f$ khả vi trên $[0, 1]$ với đạo hàm liên tục, và cho $f(0) = 0$.

1. Dùng @thm:ftc-second và @exr:ri-cauchy-schwarz để chứng minh rằng $f(x)^2 \le x \int_0^1 f'^2$ với $x \in [0, 1]$.
2. Suy ra rằng $\int_0^1 f^2 \le \frac12 \int_0^1 f'^2$.
3. Tính cả hai vế với $f(x) = x$ và với $f(x) = x(2 - x)$.
:::

::: exercise exr:ftc-volterra {level=4 source=oconnor2013v}
Năm 1881, Vito Volterra, khi đó là sinh viên ở Pisa, đã dựng một hàm $V$ trên $[0, 1]$ khả vi, có đạo hàm $V'$ bị chặn mà không khả tích. Hãy làm theo các bước sau.

1. Dựng một tập Cantor béo $C$. Từ $[0, 1]$, bỏ đi khoảng mở ở giữa có độ dài $\tfrac14$. Từ mỗi khoảng đóng trong hai khoảng đóng còn lại, bỏ đi khoảng mở ở giữa có độ dài $\tfrac1{16}$. Ở bước $k$, bỏ đi $2^{k-1}$ khoảng mở có độ dài $4^{-k}$. Chứng minh rằng tổng độ dài các khoảng bị bỏ đi là $\tfrac12$, và $C$ không chứa khoảng nào.
2. Đặt $k(x) = x^2 \sin(1/x)$ với $x > 0$ và $k(0) = 0$. Trên một khoảng bị bỏ đi $(\alpha, \beta)$, gọi $\gamma$ là điểm lớn nhất trong $(\alpha, \tfrac{\alpha + \beta}{2}]$ với $k'(\gamma - \alpha) = 0$. Định nghĩa $V(x) = k(x - \alpha)$ trên $(\alpha, \gamma]$, $V(x) = k(\gamma - \alpha)$ trên $[\gamma, \alpha + \beta - \gamma]$, và $V(x) = k(\beta - x)$ trên $[\alpha + \beta - \gamma, \beta)$. Đặt $V = 0$ trên $C$. Chứng minh rằng $V$ khả vi trên mỗi khoảng bị bỏ đi, với $|V'| \le 3$.
3. Chứng minh rằng $V'(c) = 0$ tại mỗi $c \in C$. Dùng $|V(x)| \le (x - c)^2$, bất đẳng thức này đúng vì khoảng cách từ $x$ đến đầu mút gần nhất của khoảng bị bỏ đi chứa nó không vượt quá $|x - c|$.
4. Chứng minh rằng gần mỗi điểm của $C$ có những điểm tại đó $V'$ gần 1 và những điểm tại đó $V'$ gần $-1$. Suy ra rằng $M_k - m_k \ge 1$ trên mỗi đoạn con của một phân hoạch có một điểm của $C$ nằm bên trong nó.
5. Các đoạn con không chứa điểm nào của $C$ nằm trong các khoảng bị bỏ đi, nên tổng độ dài của chúng không quá $\tfrac12$. Suy ra rằng $U(V', P) - L(V', P)$ ít nhất xấp xỉ $\tfrac12$ với mọi phân hoạch $P$, nên $V'$ không khả tích. So sánh với @rem:ri-lebesgue.
:::

## Cùng trao đổi

- Dạng thứ nhất nói rằng phép lấy đạo hàm đảo ngược phép lấy tích phân, và dạng thứ hai nói rằng phép lấy tích phân đảo ngược phép lấy đạo hàm. Hãy thảo luận với một bạn học xem mỗi phát biểu cần giả thiết nào, và vì sao hai phát biểu không phải là cùng một định lý.
- Dựa vào @fig:ftc-strip, hãy giải thích cho một người bạn vì sao đạo hàm của diện tích dưới một đồ thị là chiều cao của đồ thị. Sau đó dựa vào @fig:ftc-chain, hãy giải thích điều gì hỏng tại một bước nhảy.
- Trong chứng minh của @thm:ftc-second, định lý giá trị trung bình chọn một điểm đánh dấu trong mỗi đoạn con. Hãy thảo luận vì sao điều này cho một đẳng thức chính xác chứ không phải một xấp xỉ, và chứng minh dùng giả thiết $G'$ khả tích ở đâu.
- Ở trường phổ thông, $\int \frac{dx}{x} = \ln|x| + C$. Dựa vào @pit:ftc-not-an-interval, hãy thảo luận xem công thức này che giấu điều gì, và vì sao @eq:ftc-log bắt đầu tích phân tại 1.
- Một dự án nhỏ: viết một chương trình tính các tổng dưới và tổng trên của $1/t$ trên $[1, x]$ với nhiều giá trị $x$, và vẽ trung điểm của các khoảng kẹp theo $x$. Sau đó cho chương trình kiểm tra quy tắc $\ell(ab) = \ell(a) + \ell(b)$ trên một lưới giá trị. Độ chênh phải nhỏ đến đâu để phép kiểm tra đúng đến sáu chữ số?
