---
title: Các ứng dụng của tích phân
source: content/N3-real-analysis/12-bounded-variation/06-bv-uses.md
source_hash: "f073ae84"
translator: agent
reviewed_by: ""
---

Mục này dùng tích phân Riemann-Stieltjes theo ba cách. Nó viết giá trị trung bình của một đại lượng ngẫu nhiên thành một tích phân, dù phân phối của đại lượng đó là gì. Nó biến tổng thành tích phân bằng tích phân từng phần. Và nó chứng minh một định lý giá trị trung bình thứ hai, định lý này chặn các tích phân dao động.

## Giá trị trung bình của các đại lượng ngẫu nhiên

Trong xác suất, một đại lượng ngẫu nhiên $X$ có hàm phân phối $F(x) = \Pr(X \le x)$. Hàm $F$ tăng, liên tục bên phải, và nhảy một lượng $\Pr(X = x)$ tại mỗi $x$ có $\Pr(X = x) > 0$. Giả sử $X$ nhận giá trị trong $[a, b]$, và chọn $a' < a$, để $F(a') = 0$ và một bước nhảy tại $a$ nằm bên trong khoảng. Giá trị trung bình của một hàm $g(X)$ là
$$ \mathrm{E}\, g(X) = \int_{a'}^{b} g(x) \, dF(x) , $$ {#eq:bv-mean}
với $g$ liên tục. Tổng $\sum g(t_i) \Delta F_i$ gán cho một giá trị gần $t_i$ trọng số là xác suất $\Pr(x_{i-1} < X \le x_i)$ để $X$ rơi vào mảnh đó, và đây chính là ý nghĩa của giá trị trung bình.

Hai trường hợp trong các sách xác suất là hai trường hợp của @sec:bv-stieltjes. Nếu $X$ nhận các giá trị $y_1, \dots, y_k$ với các xác suất $q_1, \dots, q_k$, thì $F$ là một hàm bậc thang, và @prop:bv-step-integrator cho $\mathrm{E}\, g(X) = \sum_j g(y_j) q_j$. Nếu $F$ có đạo hàm liên tục $\rho$, tức mật độ của $X$, thì @prop:bv-smooth-integrator cho $\mathrm{E}\, g(X) = \int g(x) \rho(x) \, dx$. Một tích phân bao gồm cả hai trường hợp và các hỗn hợp của chúng.

::: example ex:bv-mixed-distribution (Một phân phối hỗn hợp)
Tung một đồng xu cân đối. Nếu ra mặt ngửa, đặt $X = 0$, và nếu ra mặt sấp, cho $X$ là một điểm của $[0, 1]$ được chọn ngẫu nhiên theo mật độ đều. Khi đó $F(x) = 0$ với $x < 0$, $F(x) = \frac12 (1 + x)$ với $0 \le x < 1$ và $F(x) = 1$ với $x \ge 1$ (@fig:bv-distribution). Trên $[-1, 1]$, hàm tích phân theo $F$ là tổng của hàm bậc thang $\frac12 \mathbb{1}_{[0, 1]}$ và hàm $\frac12 \max(0, x)$. Hàm thứ hai không trơn tại $0$, nên ta chia khoảng tại đó bằng @prop:bv-rs-additive. Với phần bậc thang, ta được
$$ \mathrm{E}\, X = \int_{-1}^{1} x \, dF = 0 \cdot \tfrac12 + \int_0^1 x \cdot \tfrac12 \, dx = \tfrac14 , \qquad \mathrm{E}\, X^2 = \int_0^1 x^2 \cdot \tfrac12 \, dx = \tfrac16 . $$
:::

::: figure fig:bv-distribution {fig=n3-bv-distribution width=0.7}
Hàm phân phối $F$ của @ex:bv-mixed-distribution. Nó nhảy một lượng $\frac12$ tại $0$, là xác suất ra mặt ngửa, rồi tăng với hệ số góc $\frac12$ tới $1$ tại $x = 1$. Chấm đặc cho thấy $F$ liên tục bên phải.
:::

Chương trình `stieltjes` của @alg:bv-rs-sum tính các tổng cho $\mathrm{E}\, X$ và $\mathrm{E}\, X^2$ với $30000$ mảnh bằng nhau trên $[-1, 2]$. Với điểm đánh dấu bên trái, ở giữa và bên phải, các tổng cách $\frac14$ và $\frac16$ không quá $10^{-4}$ (@exr:bv-compute).

## Lấy tổng từng phần

Phép lấy tổng từng phần của Abel là tích phân từng phần với một hàm tích phân theo là hàm bậc thang.

::: proposition prop:bv-abel-summation (Công thức lấy tổng của Abel)
Cho $a_1, a_2, \dots$ là các số thực, cho $A(x) = \sum_{n \le x} a_n$, và cho $f$ có đạo hàm liên tục trên $[1, N]$. Khi đó
$$ \sum_{n = 1}^{N} a_n f(n) = A(N) f(N) - \int_1^N A(x) f'(x) \, dx . $$ {#eq:bv-abel}
:::

::: proof
Hàm $A$ là một hàm bậc thang trên $[1, N]$ với bước nhảy $a_n$ tại mỗi số nguyên $n \ge 2$. Theo @prop:bv-step-integrator, $\int_1^N f \, dA = \sum_{n = 2}^{N} a_n f(n)$, vì quy ước $A(1^-) = A(1)$ bỏ đi bước nhảy tại $1$. Theo @thm:bv-parts và $A(1) = a_1$,
$$ \sum_{n = 2}^{N} a_n f(n) = A(N) f(N) - a_1 f(1) - \int_1^N A \, df . $$
Hàm bậc thang $A$ khả tích Riemann, nên @prop:bv-smooth-integrator cho $\int_1^N A \, df = \int_1^N A f' \, dx$. Cộng $a_1 f(1)$ vào hai vế.
:::

::: lean prop:bv-abel-summation
:::

::: example ex:bv-harmonic (Các số điều hòa)
Lấy $a_n = 1$ và $f(x) = 1/x$. Khi đó $A(x) = \lfloor x \rfloor$, và với $\{x\} = x - \lfloor x \rfloor$, công thức @eq:bv-abel cho
$$ H_N = \sum_{n = 1}^{N} \frac1n = 1 + \int_1^N \frac{\lfloor x \rfloor}{x^2} \, dx = 1 + \ln N - \int_1^N \frac{\{x\}}{x^2} \, dx . $$
Vì $0 \le \{x\}/x^2 \le 1/x^2$, tích phân cuối tăng tới một giới hạn khi $N \to \infty$, và phần đuôi sau $N$ nhiều nhất là $\int_N^\infty x^{-2} \, dx = 1/N$. Vậy
$$ 0 \le H_N - \ln N - \gamma \le \frac1N , \qquad \gamma = 1 - \int_1^\infty \frac{\{x\}}{x^2} \, dx . $$
Đây là hằng số Euler của @cor:euler-constant, giờ có thêm một công thức và một cận sai số. Các con số cho $H_{10} - \ln 10 = 0.6264$ và $\gamma = 0.5772$, và hiệu $0.0492$ nhỏ hơn $\frac1{10}$.
:::

## Định lý giá trị trung bình thứ hai

N1 đã chứng minh rằng $\int_a^b f g = f(\xi) \int_a^b g$ với $f$ liên tục và $g \ge 0$ (@prop:ri-weighted-mean-value). Định lý giá trị trung bình thứ hai bỏ điều kiện về dấu của $g$, và thay vào đó đòi $f$ đơn điệu.

::: proposition prop:bv-second-mean-value (Định lý giá trị trung bình thứ hai)
Cho $f$ đơn điệu trên $[a, b]$, và cho $g$ liên tục. Khi đó có $\xi \in [a, b]$ với
$$ \int_a^b f g \, dx = f(a) \int_a^\xi g \, dx + f(b) \int_\xi^b g \, dx . $$ {#eq:bv-second-mean-value}
:::

::: proof
Trước hết cho $f$ tăng, và đặt $G(x) = \int_a^x g$, hàm này có đạo hàm liên tục $g$ (@cor:ftc-continuous). Hàm $f$ khả tích theo @thm:monotone-integrable, nên @prop:bv-smooth-integrator và @thm:bv-parts cho
$$ \int_a^b f g \, dx = \int_a^b f \, dG = f(b) G(b) - \int_a^b G \, df . $$
Theo phần 3 của @prop:bv-rs-bound, có $\xi$ với $\int_a^b G \, df = G(\xi) (f(b) - f(a))$. Khi đó vế phải là $f(a) G(\xi) + f(b) (G(b) - G(\xi))$, chính là @eq:bv-second-mean-value. Với một $f$ giảm, áp dụng điều này cho $-f$ rồi nhân với $-1$.
:::

Chẳng hạn, cho $1 \le a < b$. Hàm $1/x$ giảm, và mỗi tích phân của $\sin$ trên một khoảng nằm trong $[-2, 2]$. Vậy
$$ \Big| \int_a^b \frac{\sin x}{x} \, dx \Big| = \Big| \frac1a \int_a^\xi \sin x \, dx + \frac1b \int_\xi^b \sin x \, dx \Big| \le \frac{2}{a} + \frac{2}{b} \le \frac{4}{a} . $$
Cận này dần tới $0$ khi $a \to \infty$, nên tích phân suy rộng $\int_1^\infty \sin(x)/x \, dx$ hội tụ theo tiêu chuẩn Cauchy, mặc dù $\int_1^\infty |\sin(x)|/x \, dx$ phân kỳ.

::: check chk:bv-uses
1. Một con xúc xắc hiện $1, \dots, 6$ với xác suất bằng nhau. Viết hàm phân phối $F$ của nó, và tính $\int_0^6 x \, dF$.
2. Dùng @eq:bv-abel với $a_n = (-1)^{n+1}$ để chứng minh rằng $\sum_{n = 1}^{N} (-1)^{n+1}/n$ sai khác $\int_1^N A(x)/x^2 \, dx$ nhiều nhất $1/N$, trong đó $A(x)$ bằng $1$ hoặc $0$.
3. Kiểm tra @eq:bv-second-mean-value với $f(x) = x$ và $g = 1$ trên $[0, 1]$, và tìm $\xi$.
:::
