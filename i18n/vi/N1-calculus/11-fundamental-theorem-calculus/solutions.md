---
title: Lời giải
source: content/N1-calculus/11-fundamental-theorem-calculus/solutions.md
source_hash: "ae8ed12d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ftc-integral-function
1. Theo tính tuyến tính, $F(x) = 2 \int_0^x t \, dt + \int_0^x 1 \, dt = x^2 + x$.
2. Với $x \le 1$, $F(x) = x$. Với $x > 1$, $F(x) = 1 + 3(x - 1) = 3x - 2$. Chặn là $|f| \le 3$, và $B = 3$ là nhỏ nhất, vì $F$ có hệ số góc 3 trên $[1, 2]$.
3. Không. Hàm Dirichlet không khả tích trên $[0, x]$ với $x > 0$ (@prop:ri-dirichlet), nên $\int_0^x D$ không có nghĩa. Một hàm bị chặn không nhất thiết có hàm tích phân.
:::

::: answer chk:ftc-first
1. $F'(x) = (1 + x^2)^5$, theo @cor:ftc-continuous.
2. $G(x) = -\int_3^x \frac{dt}{1 + t^4}$, nên $G'(x) = -\frac{1}{1 + x^4}$.
3. $F(x) = |x| - 1$. Hàm này khả vi tại mỗi $x \ne 0$, với $F'(x) = -1$ khi $x < 0$ và $F'(x) = 1$ khi $x > 0$, là đạo hàm một phía tại $\pm 1$. Tại 0, đạo hàm bên trái là $-1$ và đạo hàm bên phải là $1$, nên $F'(0)$ không tồn tại. Hàm $f$ liên tục tại mỗi $x \ne 0$, như dạng thứ nhất đòi hỏi.
:::

::: answer chk:ftc-second
1. $\big[ x^3 - 2x^2 + x \big]_0^2 = 8 - 8 + 2 = 2$, và $\big[ 2 \sqrt x \big]_1^9 = 6 - 2 = 4$.
2. Các nguyên hàm trên $\mathbb{R}$ là $x^2 + C$, theo @prop:antiderivatives-differ-by-constant. Điều kiện $1 + C = 5$ cho $x^2 + 4$.
3. Hàm $x^{-1/3}$ không xác định tại 0 và không bị chặn gần 0, nên nó không khả tích trên $[-1, 1]$. Hàm $\tfrac32 x^{2/3}$ không khả vi tại 0, vì tỉ sai phân $\tfrac32 h^{-1/3}$ của nó không bị chặn. Chương 12 cho tích phân này một ý nghĩa như một tích phân suy rộng.
:::

::: answer chk:ftc-parts
1. Lấy $f(x) = x$ và $g(x) = -(1 - x)^4/4$. Khi đó $\int_0^1 x (1 - x)^3 \, dx = \big[ -\tfrac14 x (1 - x)^4 \big]_0^1 + \tfrac14 \int_0^1 (1 - x)^4 \, dx = \tfrac14 \cdot \tfrac15 = \tfrac{1}{20}$.
2. $I_4 = \tfrac89 \, I_3 = \tfrac89 \cdot \tfrac{16}{35} = \tfrac{128}{315}$.
3. Số hạng $[fg]_a^b = f(b) g(b) - f(a) g(a)$ bằng 0.
:::

::: answer chk:ftc-substitution
1. Với $g(x) = 1 + x^3$ và $f(u) = u^4/3$: $\int_1^2 \frac{u^4}{3} \, du = \frac{32 - 1}{15} = \frac{31}{15}$.
2. Với $c = 2$, $d = 1$: $\frac12 \int_1^3 u^5 \, du = \frac{729 - 1}{12} = \frac{182}{3}$.
3. Với $g(x) = -x$ trên $[-c, c]$, @thm:substitution cho $\int_{-c}^{c} f(-x) \cdot (-1) \, dx = \int_{c}^{-c} f(u) \, du = -\int_{-c}^{c} f$. Vế trái bằng $\int_{-c}^c f(x) \, dx$, vì $-f(-x) = f(x)$. Vậy tích phân bằng số đối của chính nó, nên nó bằng 0.
:::

::: answer chk:ftc-logarithm
1. $\ell(12) = \ell(2^2 \cdot 3) = 2 \ell(2) + \ell(3)$, và $\ell(\tfrac89) = 3 \ell(2) - 2 \ell(3)$.
2. Theo quy tắc dây chuyền, $\frac{2x}{x^2 + 1}$.
3. $\ell(4) = 2 \ell(2)$, và dòng $n = 1000$ cho $1.385794 < \ell(4) < 1.386794$, một khoảng có độ dài $0.001$.
:::

## Bài tập

::: solution exr:ftc-antiderivatives
1. $\big[ \tfrac{x^3}{3} + x \big]_{-1}^{2} = \tfrac{14}{3} - \big( -\tfrac43 \big) = 6$.
2. $\big[ \tfrac{(x - 2)^3}{3} \big]_0^4 = \tfrac83 + \tfrac83 = \tfrac{16}{3}$.
3. $\big[ \tfrac34 x^{4/3} \big]_1^8 = \tfrac34 (16 - 1) = \tfrac{45}{4}$.
4. $\big[ 2 \sqrt x + \tfrac{x^2}{2} \big]_1^4 = (4 + 8) - \big( 2 + \tfrac12 \big) = \tfrac{19}{2}$.
5. $\int_1^2 (1 - x^{-2}) \, dx = \big[ x + \tfrac1x \big]_1^2 = \tfrac52 - 2 = \tfrac12$.
6. $G(x) = x^3 - 2x + C$ với $1 - 2 + C = 4$, nên $G(x) = x^3 - 2x + 5$.
:::

::: solution exr:ftc-derivatives-of-integrals
1. $\sqrt{1 + x^4}$.
2. $-\frac{x^3}{1 + x^2}$.
3. $\frac{3x^2}{1 + x^6}$, theo quy tắc dây chuyền.
4. Đặt $F(u) = \int_0^u \sqrt{1 + t^2} \, dt$. Hàm đã cho là $F(x) - F(-x)$, có đạo hàm $\sqrt{1 + x^2} + \sqrt{1 + x^2} = 2 \sqrt{1 + x^2}$.
:::

::: solution exr:ftc-parts-practice
1. Với $g(x) = -(1 - x)^3/3$: $\int_0^1 x^2 (1 - x)^2 = \tfrac23 \int_0^1 x (1 - x)^3$, vì số hạng biên bằng 0. Theo @chk:ftc-parts, giá trị này là $\tfrac23 \cdot \tfrac1{20} = \tfrac1{30}$. Khai triển: $\int_0^1 (x^2 - 2x^3 + x^4) = \tfrac13 - \tfrac12 + \tfrac15 = \tfrac1{30}$.
2. Với $f(x) = x$ và $g(x) = -\tfrac23 (1 - x)^{3/2}$: $\big[ -\tfrac23 x (1 - x)^{3/2} \big]_0^1 + \tfrac23 \int_0^1 (1 - x)^{3/2} \, dx = \tfrac23 \cdot \tfrac25 = \tfrac{4}{15}$. Hàm $g$ có đạo hàm bên trái $\sqrt{1 - x} = 0$ tại 1, nên quy tắc áp dụng được trên $[0, 1]$.
3. Với $f(x) = x$ và $g(x) = (x - 1)^6/6$: $\big[ \tfrac{x (x - 1)^6}{6} \big]_1^2 - \int_1^2 \tfrac{(x - 1)^6}{6} \, dx = \tfrac13 - \tfrac1{42} = \tfrac{13}{42}$.
4. Lấy tích phân từng phần hai lần: $\int_a^b f g'' = [f g']_a^b - \int_a^b f' g'$ và $\int_a^b f' g' = [f' g]_a^b - \int_a^b f'' g$.
:::

::: solution exr:ftc-substitution-practice
1. $u = x^2 + 1$: $\frac12 \int_1^5 u^{-2} \, du = \frac12 \big( 1 - \frac15 \big) = \frac25$.
2. $u = 3x + 1$: $\frac13 \int_1^4 \sqrt u \, du = \frac13 \cdot \frac23 (8 - 1) = \frac{14}{9}$.
3. $u = 1 + \sqrt x$, với $u' = \frac{1}{2 \sqrt x}$: $2 \int_2^3 u^{-2} \, du = 2 \big( \frac12 - \frac13 \big) = \frac13$.
4. Hàm dưới dấu tích phân là hàm lẻ, nên tích phân bằng 0 theo @chk:ftc-substitution.
:::

::: solution exr:ftc-variable-limits
1. Đặt $F(u) = \int_0^u f$, hàm này có $F' = f$ trên $\mathbb{R}$. Khi đó $G(x) = F(x^2) - F(x)$, và quy tắc dây chuyền cho $G'(x) = 2x f(x^2) - f(x)$.
2. $G(x) = \frac{x^4 - x^2}{2}$, nên $G'(x) = 2x^3 - x = 2x \cdot x^2 - x$.
3. $H'(x) = \frac{2}{1 + 4x^2} - \frac{1}{1 + x^2} = \frac{1 - 2x^2}{(1 + 4x^2)(1 + x^2)}$. Biểu thức này dương khi $x < 1/\sqrt2$ và âm khi $x > 1/\sqrt2$, nên $H$ tăng rồi giảm, và đạt giá trị lớn nhất tại $1/\sqrt2$ (@prop:derivative-sign-monotone). Trên $[x, 2x]$, hàm dưới dấu tích phân không vượt quá $\frac{1}{1 + x^2}$, và khoảng này có độ dài $x$.
:::

::: solution exr:ftc-jumps
1. Cho $\varepsilon > 0$, và lấy $\delta > 0$ với $|f(t) - f(c^+)| < \varepsilon$ khi $c < t < c + \delta$. Với $0 < h < \delta$, như trong @eq:ftc-quotient,
$$ \frac{F(c + h) - F(c)}{h} - f(c^+) = \frac1h \int_c^{c + h} \big( f(t) - f(c^+) \big) \, dt . $$
Giá trị của hàm dưới dấu tích phân tại $t = c$ không làm thay đổi tích phân (@exr:ri-change-one-point), nên vế phải có giá trị tuyệt đối không quá $\varepsilon$. Đạo hàm bên trái được xử lý bằng cùng lập luận với $h < 0$.
2. Một hàm khả vi tại một điểm trong khi và chỉ khi cả hai đạo hàm một phía tồn tại và bằng nhau. Trong @fig:ftc-chain, chúng là $1.5$ và $0.5$. Trong @ex:ftc-one-point, cả hai giới hạn một phía của $f$ tại 0 đều bằng 0, nên $F'(0) = 0$ dù $f(0) = 1$.
:::

::: solution exr:ftc-needs-integrable
1. $\big| G(h)/h \big| = |h \sin(1/h^2)| \le |h|$, nên $G'(0) = 0$. Với $x \ne 0$, $G'(x) = 2x \sin(1/x^2) - \frac2x \cos(1/x^2)$.
2. Tại $x_n = 1/\sqrt{2\pi n}$, $\sin(1/x_n^2) = 0$ và $\cos(1/x_n^2) = 1$, nên $G'(x_n) = -2 \sqrt{2\pi n}$, dãy này không bị chặn.
3. Một hàm không bị chặn thì không khả tích, nên giả thiết của @thm:ftc-second không thỏa mãn. Vế trái của @eq:ftc-second không có nghĩa.
4. Một hàm liên tục $f$ thì khả tích (@thm:continuous-integrable), nên @thm:ftc-second áp dụng được cho $G$.
:::

::: solution exr:ftc-beta
1. Lấy $f(x) = (1 - x)^n$ và $g(x) = \frac{x^{m+1}}{m + 1}$. Số hạng biên bằng 0 ở cả hai đầu, và $f'(x) = -n (1 - x)^{n-1}$.
2. Áp dụng phần 1 $n$ lần: $B(m, n) = \frac{n (n - 1) \cdots 1}{(m + 1)(m + 2) \cdots (m + n)} B(m + n, 0) = \frac{n! \, m!}{(m + n)!} \cdot \frac{1}{m + n + 1}$.
3. $B(1, 4) = \frac{1 \cdot 24}{720} = \frac1{30}$ và $B(1, 3) = \frac{6}{120} = \frac1{20}$.
:::

::: solution exr:ftc-wallis-integrals
1. Với $n = 0$, cả hai vế bằng 1. Thương của công thức với $n$ và với $n - 1$ là $\frac{4 n^2}{(2n)(2n + 1)} = \frac{2n}{2n + 1}$, đó chính là thừa số trong $(2n + 1) I_n = 2n I_{n-1}$.
2. $(1 - x^2)^n = \sum_{k=0}^{n} \binom{n}{k} (-1)^k x^{2k}$, và $\int_0^1 x^{2k} \, dx = \frac{1}{2k + 1}$.
3. Trên $[0, 1]$, $0 \le 1 - x^2 \le 1$, nên $(1 - x^2)^n \le (1 - x^2)^{n-1}$, và tính chất thứ tự cho $I_n \le I_{n-1}$. Ngoài ra $(1 - x^2)^n \ge (1 - x)^n$, và $\int_0^1 (1 - x)^n \, dx = \frac{1}{n + 1}$.
:::

::: solution exr:ftc-functional-equation
Đặt $F(x) = \int_0^x f$. Khi đó $F(0) = 0$, nên $f(0) = 0$. Với $x > 0$, $f > 0$ trên $(0, x]$, nên $F(x) > 0$ (@prop:ri-positive-integral). Khi đó $f = \sqrt{2F}$ trên $(0, \infty)$, và quy tắc dây chuyền cùng với $F' = f$ (@cor:ftc-continuous) cho thấy $f$ khả vi ở đó. Lấy đạo hàm $f^2 = 2F$: $2 f f' = 2 f$, nên $f' = 1$ trên $(0, \infty)$. Theo @prop:zero-derivative-constant, $f(x) - x$ là hằng trên $(0, \infty)$, và tính liên tục tại 0 cho hằng số đó bằng $f(0) = 0$. Vậy $f(x) = x$, và hàm này thỏa mãn phương trình.
:::

::: solution exr:ftc-log-rules
1. Đặt $r = p/q$ với $q \ge 1$. Theo @prop:ftc-log-properties, $q \, \ell(x^{p/q}) = \ell\big( (x^{p/q})^q \big) = \ell(x^p) = p \, \ell(x)$.
2. Với $x > 1$, $\frac1x \le \frac1t \le 1$ trên $[1, x]$, nên $\frac{x - 1}{x} \le \ell(x) \le x - 1$. Với $0 < x < 1$, $1 \le \frac1t \le \frac1x$ trên $[x, 1]$, nên $1 - x \le -\ell(x) \le \frac{1 - x}{x}$, đó cũng chính là cặp chặn trên. Các hàm $1 - 1/t$ và $1/t - 1/x$ liên tục, không đồng nhất bằng 0 và không đổi dấu trên khoảng, nên các bất đẳng thức là ngặt khi $x \ne 1$ (@prop:ri-positive-integral).
3. Với $x > 1$, $0 < \ell(x) = 2 \ell(\sqrt x) \le 2 (\sqrt x - 1) < 2 \sqrt x$, nên $0 < \ell(x)/x < 2/\sqrt x \to 0$.
4. Áp dụng phần 2 cho $x^{1/n}$ và dùng $\ell(x^{1/n}) = \ell(x)/n$. Với $x = 2$ và $n = 10$, hai cận là $0.669670$ và $0.717735$.
:::

::: solution exr:ftc-log-two
1. Độ chênh là $\frac{1}{2n}$, nên cần $n > 500000$.
2. Đặt $H_m = 1 + \frac12 + \dots + \frac1m$. Vế phải bằng $H_{2n} - 2 \big( \frac12 + \frac14 + \dots + \frac1{2n} \big) = H_{2n} - H_n$, đó chính là vế trái.
3. Gọi $S_m$ là các tổng riêng của chuỗi. Theo phần 2, $S_{2n}$ là tổng dưới, nên $S_{2n} \to \ell(2)$ theo @cor:ri-sequence-of-partitions. Ngoài ra $S_{2n+1} = S_{2n} + \frac{1}{2n + 1} \to \ell(2)$. Vậy $S_m \to \ell(2)$.
:::

::: solution exr:ftc-mean-value-link
1. Hàm tích phân $F$ liên tục trên $[a, b]$ và khả vi với $F' = f$ (@cor:ftc-continuous). Định lý giá trị trung bình cho $c \in (a, b)$ với $F(b) - F(a) = f(c)(b - a)$, và $F(b) - F(a) = \int_a^b f$.
2. Theo @thm:ftc-second, $G(b) - G(a) = \int_a^b G'$, và @prop:mean-value-integral cho $c \in [a, b]$ với $\int_a^b G' = G'(c)(b - a)$. Điều này chứng minh định lý giá trị trung bình cho các hàm có đạo hàm liên tục, với $c$ trong khoảng đóng.
:::

::: solution exr:ftc-log-characterization
1. $h(1) = h(1 \cdot 1) = 2 h(1)$.
2. Với $x > 0$ và $x + k > 0$, $h(x + k) = h\big( x (1 + k/x) \big) = h(x) + h(1 + k/x)$. Vậy
$$ \frac{h(x + k) - h(x)}{k} = \frac1x \cdot \frac{h(1 + k/x) - h(1)}{k/x} \to \frac{h'(1)}{x} $$
khi $k \to 0$.
3. Hàm $h - h'(1) \ell$ có đạo hàm bằng 0 trên $(0, \infty)$ và giá trị 0 tại 1. Theo @prop:zero-derivative-constant, hàm này bằng 0.
:::

::: solution exr:ftc-riemann-lebesgue
1. Trên một đoạn con $(x_{k-1}, x_k)$ mà ở đó $s = c_k$, $\big| \int_{x_{k-1}}^{x_k} c_k \sin(\lambda x) \, dx \big| = |c_k| \, \frac{|\cos(\lambda x_{k-1}) - \cos(\lambda x_k)|}{\lambda} \le \frac{2|c_k|}{\lambda}$. Các giá trị tại các điểm $x_k$ không làm thay đổi tích phân. Vậy $\big| \int_a^b s(x) \sin(\lambda x) \, dx \big| \le \frac{2}{\lambda} \sum_k |c_k| \to 0$.
2. Cho $\varepsilon > 0$. Theo @thm:riemann-criterion, có một phân hoạch $P$ với $\int_a^b f - L(f, P) < \varepsilon/2$. Đặt $s = m_k$ trên các đoạn con mở và cho $s(x_k)$ là giá trị nhỏ hơn trong hai giá trị trên hai đoạn con kề nhau. Khi đó $s \le f$ và $\int_a^b s = L(f, P)$ (@exr:ri-step-functions). Tích $f(x) \sin(\lambda x)$ khả tích theo @exr:ri-product. Theo @exr:ri-abs-integral,
$$ \Big| \int_a^b f(x) \sin(\lambda x) \, dx \Big| \le \int_a^b (f - s) + \Big| \int_a^b s(x) \sin(\lambda x) \, dx \Big| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} $$
với mọi $\lambda$ đủ lớn, theo phần 1.
:::

::: solution exr:ftc-young
1. Miền dưới đồ thị của $f$ trên $[0, a]$ có diện tích $\int_0^a f$. Miền bên trái đồ thị trên $[0, b]$ của trục đứng có diện tích $\int_0^b f^{-1}$, vì đồ thị của $f^{-1}$ là ảnh đối xứng của đồ thị $f$ qua đường thẳng $y = x$. Hai miền này cùng nhau phủ hình chữ nhật $[0, a] \times [0, b]$. Nếu $b = f(a)$ thì chúng lấp đầy hình chữ nhật một cách chính xác, còn nếu không thì một trong hai miền nhô ra ngoài hình chữ nhật.
2. Hàm ngược $f^{-1}$ liên tục (Chương 6). Theo @thm:substitution với $g = f$ trên $[0, a]$, rồi theo tích phân từng phần,
$$ \int_0^{f(a)} f^{-1}(y) \, dy = \int_0^a f^{-1}\big( f(x) \big) f'(x) \, dx = \int_0^a x f'(x) \, dx = a f(a) - \int_0^a f . $$
3. Cho $b > f(a)$. Với $y > f(a)$, $f^{-1}(y) > a$, nên $\int_{f(a)}^{b} f^{-1} > a (b - f(a))$ theo @prop:ri-positive-integral. Cùng với phần 2, $\int_0^a f + \int_0^b f^{-1} > a f(a) + a (b - f(a)) = ab$. Với $b < f(a)$, $f^{-1}(y) < a$ trên $(b, f(a))$, nên $\int_b^{f(a)} f^{-1} < a (f(a) - b)$, và $\int_0^a f + \int_0^b f^{-1} = a f(a) - \int_b^{f(a)} f^{-1} > ab$.
4. Nếu $p \ge 2$, lấy $f(x) = x^{p-1}$, hàm này có đạo hàm liên tục trên $[0, \infty)$. Hàm ngược của nó là $y^{1/(p-1)} = y^{q-1}$, vì $(p - 1)(q - 1) = 1$. Khi đó $\int_0^a f = a^p/p$ và $\int_0^b f^{-1} = b^q/q$. Nếu $1 < p < 2$ thì $q > 2$, và cùng lập luận với $f(y) = y^{q-1}$, khi đổi vai trò của $a$ và $b$, cho kết quả.
:::

::: solution exr:ftc-taylor-integral
1. Với $n = 0$, công thức là $f(x) = f(a) + \int_a^x f'$, chính là @thm:ftc-second. Ở bước từ $n - 1$ đến $n$, lấy tích phân từng phần phần dư $\frac{1}{(n-1)!} \int_a^x (x - t)^{n-1} f^{(n)}(t) \, dt$, với nguyên hàm $-\frac{(x - t)^n}{n!}$ của $\frac{(x - t)^{n-1}}{(n-1)!}$ theo $t$. Số hạng biên là $\frac{f^{(n)}(a)}{n!} (x - a)^n$, và tích phân mới là phần dư ứng với $n$.
2. Với $x > a$, $\big| \frac{1}{n!} \int_a^x (x - t)^n f^{(n+1)}(t) \, dt \big| \le \frac{M}{n!} \int_a^x (x - t)^n \, dt = \frac{M (x - a)^{n+1}}{(n + 1)!}$. Trường hợp $x < a$ tương tự, với quy ước về hướng. Đây là chặn mà phần dư dạng Lagrange của Chương 9 cho.
:::

::: solution exr:ftc-integral-inequality
1. $f(x) = \int_0^x f'$, và bất đẳng thức Cauchy-Schwarz với $g = 1$ trên $[0, x]$ cho $f(x)^2 \le x \int_0^x f'^2 \le x \int_0^1 f'^2$.
2. Lấy tích phân bất đẳng thức của phần 1 trên $[0, 1]$: $\int_0^1 f^2 \le \int_0^1 x \, dx \cdot \int_0^1 f'^2 = \frac12 \int_0^1 f'^2$.
3. Với $f(x) = x$: $\frac13 \le \frac12 \cdot 1$. Với $f(x) = 2x - x^2$: $\int_0^1 f^2 = \frac{8}{15}$ và $\int_0^1 f'^2 = \int_0^1 4(1 - x)^2 = \frac43$, nên $\frac{8}{15} \le \frac23$.
:::

::: hint exr:ftc-volterra
1. Tổng độ dài là $\sum_{k \ge 1} 2^{k-1} 4^{-k} = \frac14 \sum_{k \ge 0} 2^{-k} = \frac12$. Sau bước $k$, mỗi khoảng còn lại có độ dài nhỏ hơn $2^{-k}$, nên không có khoảng nào tồn tại qua mọi bước.
2. Trên một khoảng bị bỏ đi có độ dài không quá $\frac14$, $|k'(x)| = |2x \sin(1/x) - \cos(1/x)| \le 2 \cdot \frac18 + 1 < 3$. Tại $\gamma$, đạo hàm của $k(x - \alpha)$ bằng 0, khớp với phần hằng.
3. $|V(x) - V(c)|/|x - c| \le |x - c|$.
4. Một đoạn con có một điểm của $C$ nằm bên trong thì chứa bên trong nó một đầu mút của một khoảng bị bỏ đi, chẳng hạn $\alpha$, và $k'(x - \alpha) = 2(x - \alpha) \sin \frac{1}{x - \alpha} - \cos \frac{1}{x - \alpha}$ nhận các giá trị gần $-1$ và $1$ tại các điểm gần $\alpha$.
5. $U - L \ge 1 \cdot \big( 1 - \frac12 \big)$.
:::
