---
title: "Công thức Lax-Oleinik"
source: content/N9-partial-differential-equations/10-conservation-laws/06-pcs-lax-oleinik.md
source_hash: "fe95aaf5"
translator: agent
reviewed_by: ""
---

Trong Chương 9, ta đã lấy đạo hàm phương trình $U_t + f(U_x) = 0$ và thấy rằng độ dốc $u = U_x$ thỏa mãn luật bảo toàn với thông lượng $f$, xem @eq:phj-slope. Ở đó nghiệm là trơn. Bây giờ ta làm tương tự cho nghiệm Hopf-Lax $U$, vốn có thể có các góc. Một góc của $U$ là một bước nhảy của $u$.

Cho $f \in C^2(\mathbb{R})$ lồi đều, $f'' \ge \theta > 0$. Khi đó $f$ lồi và siêu tuyến tính, nên @sec:phj-duality áp dụng được. Nó cho hàm $L(q) = \max_p (pq - f(p))$. Đạo hàm $f'$ là một song ánh của $\mathbb{R}$, và giá trị lớn nhất đạt tại $p = (f')^{-1}(q)$. Vậy $L(q) = pq - f(p)$ với $p$ này, và quy tắc dây chuyền cho
$$ L'(q) = (f')^{-1}(q) . $$ {#eq:pcs-l-prime}
Hàm $L'$ tăng ngặt và Lipschitz với hằng số $\frac1\theta$. Với $f(u) = \frac12 u^2$, ta có $L(q) = \frac12 q^2$ và $L'(q) = q$.

Cho $g$ đo được với $|g| \le B$. Tích phân của nó $G(x) = \int_0^x g(y) \, dy$ là Lipschitz với hằng số $B$. Cho
$$ U(x, t) = \min_{y \in \mathbb{R}} A(y; x, t) , \qquad A(y; x, t) = tL\Big( \frac{x - y}{t} \Big) + G(y) , $$ {#eq:pcs-action}
là nghiệm Hopf-Lax của $U_t + f(U_x) = 0$ với dữ kiện $G$ (@thm:phj-hopf-lax).

::: theorem thm:pcs-lax-oleinik (Công thức Lax-Oleinik) {lean="none: needs the Hopf-Lax formula and the Legendre transform, which Mathlib does not have"}
Cho $f \in C^2(\mathbb{R})$ với $f'' \ge \theta > 0$, và cho $g$ bị chặn và đo được.

1. Với mỗi $t > 0$, có một tập đếm được $N_t \subset \mathbb{R}$ sao cho với mỗi $x \notin N_t$, hàm $A(\cdot; x, t)$ có đúng một điểm cực tiểu $y(x, t)$. Hàm $y(\cdot, t)$ không giảm bên ngoài $N_t$.
2. Với $x \notin N_t$, đạo hàm $U_x(x, t)$ tồn tại, và
$$ u(x, t) = U_x(x, t) = (f')^{-1}\Big( \frac{x - y(x, t)}{t} \Big) . $$ {#eq:pcs-lax-oleinik}
3. Nếu $z > 0$ và $x, x + z \notin N_t$ thì
$$ u(x + z, t) - u(x, t) \le \frac{z}{\theta t} . $$ {#eq:pcs-one-sided}
4. Hàm $u$ là nghiệm entropy của @eq:pcs-law với dữ kiện $g$.
:::

Phương trình @eq:pcs-lax-oleinik là **công thức Lax-Oleinik**. Nó nói rằng giá trị tại $(x, t)$ đã đi theo một đường thẳng từ điểm $y(x, t)$ của dữ kiện, và điểm này được tìm bằng một bài toán cực tiểu. Tại một sóng xung kích có ít nhất hai điểm cực tiểu, và mọi dữ kiện nằm giữa điểm đầu tiên và điểm cuối cùng đã biến mất trong sóng xung kích. @fig:pcs-lax-oleinik minh họa điều này với dữ kiện $1$ trên $[0, 1]$.

::: figure fig:pcs-lax-oleinik {fig=n9-pcs-lax-oleinik width=0.95}
Hàm $A(y; x, t) = \frac{(x - y)^2}{2t} + G(y)$ với $f(u) = \frac12 u^2$, với $g = 1$ trên $[0, 1]$ và $g = 0$ ở những nơi khác, tại thời điểm $t = 4$. Từ trái sang phải: $x = 2.4$, $x = 2\sqrt2$ và $x = 3.2$. Điểm cực tiểu nhảy từ $y = 0$ sang $y = x$, và $u = \frac{x - y}{t}$ nhảy từ $\frac{x}{4}$ xuống $0$.
:::

::: proof
Các Bước 1 đến 3 chứng minh các phần 1 đến 3 từ tính lồi ngặt của $L$. Bước 4 chứng minh rằng $u$ là một nghiệm tích phân. Trong Bước 5, ta làm trơn $u$, và phần 3 kiểm soát sai số. Bước 6 xử lý dữ kiện.

Bước 1. Cố định $t > 0$. Các điểm cực tiểu tồn tại theo @thm:phj-hopf-lax. Cho $x < x'$, cho $y$ là một điểm cực tiểu ứng với $x$ và $y'$ là một điểm cực tiểu ứng với $x'$. Ta khẳng định rằng $y \le y'$. Giả sử $y' < y$. Các số $x - y'$ và $x' - y$ nằm ngặt giữa $x - y$ và $x' - y'$ và có cùng tổng. Vì $L$ lồi ngặt nên
$$ L\Big( \frac{x - y'}{t} \Big) + L\Big( \frac{x' - y}{t} \Big) < L\Big( \frac{x - y}{t} \Big) + L\Big( \frac{x' - y'}{t} \Big) . $$
Ta nhân với $t$ và cộng thêm $G(y) + G(y')$. Vậy $A(y'; x, t) + A(y; x', t) < A(y; x, t) + A(y'; x', t)$, mâu thuẫn với cách chọn $y$ và $y'$.

Cho $y_-(x)$ và $y_+(x)$ là điểm cực tiểu nhỏ nhất và lớn nhất ứng với $x$. Theo khẳng định trên, các khoảng mở $(y_-(x), y_+(x))$ ứng với các giá trị $x$ khác nhau thì rời nhau. Vậy có nhiều nhất đếm được khoảng khác rỗng. Các giá trị $x$ này tạo thành $N_t$, và phần 1 được chứng minh.

Bước 2. Cho $x \notin N_t$ và $y = y(x, t)$. Với $x' \ne x$, cho $y'$ là một điểm cực tiểu ứng với $x'$. Ta dùng $y$ cho $x'$, và $y'$ cho $x$:
$$ t \Big( L\Big( \frac{x' - y'}{t} \Big) - L\Big( \frac{x - y'}{t} \Big) \Big) \le U(x', t) - U(x, t) \le t \Big( L\Big( \frac{x' - y}{t} \Big) - L\Big( \frac{x - y}{t} \Big) \Big) . $$
Khi $x' \to x$, các điểm $y'$ vẫn bị chặn, và mỗi giới hạn của chúng là một điểm cực tiểu ứng với $x$, vì $A$ liên tục. Vậy $y' \to y$. Ta chia cho $x' - x$. Theo định lý giá trị trung bình, cả hai vế dần tới $L'\big( \frac{x - y}{t} \big)$, và đây chính là phần 2 theo @eq:pcs-l-prime.

Hàm $U(\cdot, t)$ có hằng số Lipschitz $B$, nên $|u| \le B$. Với các điểm $x \in N_t$, ta định nghĩa $u(x, t)$ là giới hạn trên của $n\big( U(x + \frac1n, t) - U(x, t) \big)$ khi $n \to \infty$, đại lượng này bằng $U_x$ tại những nơi đạo hàm này tồn tại. Khi đó $u$ đo được trên $\mathbb{R} \times (0, \infty)$, vì $U$ liên tục.

Bước 3. Cho $x < x + z$ với các điểm cực tiểu $y \le y'$. Vì $L'$ tăng và có hằng số Lipschitz $\frac1\theta$ nên
$$ u(x + z, t) - u(x, t) = L'\Big( \frac{x + z - y'}{t} \Big) - L'\Big( \frac{x - y}{t} \Big) \le L'\Big( \frac{x + z - y}{t} \Big) - L'\Big( \frac{x - y}{t} \Big) \le \frac{z}{\theta t} . $$

Bước 4. Hàm $U$ Lipschitz trên $\mathbb{R} \times [0, \infty)$, và tại hầu hết mọi điểm nó khả vi với $U_t = -f(U_x) = -f(u)$ (@thm:phj-hopf-lax, @prop:phj-rademacher). Cho $\psi \in C^2$ là một hàm thử trên $t > 0$. Trên mỗi đường thẳng, hàm Lipschitz $U$ là tích phân của đạo hàm của nó (@thm:ldiff-ftc). Vậy ta có thể lấy tích phân từng phần $u\psi_t + f(u)\psi_x = U_x\psi_t - U_t\psi_x$ như trong chứng minh của @prop:pcs-fan, và tích phân bằng $0$.

Bước 5. Cho $\zeta_\varepsilon$ là một hàm làm trơn trên mặt phẳng, bằng $0$ bên ngoài hình tròn bán kính $\varepsilon$. Với một hàm $w$ trên $t > 0$, đặt $w_\varepsilon = w * \zeta_\varepsilon$, hàm này xác định và trơn khi $t > \varepsilon$. Ta dùng Bước 4 với $\psi(y, s) = \zeta_\varepsilon(x - y, t - s)$. Các đạo hàm của nó theo $y$ và $s$ là đối của các đạo hàm theo $x$ và $t$, nên $(u_\varepsilon)_t + (f(u)_\varepsilon)_x = 0$, tức là
$$ (u_\varepsilon)_t + f(u_\varepsilon)_x = -(r_\varepsilon)_x , \qquad r_\varepsilon = f(u)_\varepsilon - f(u_\varepsilon) . $$
Bây giờ $r_\varepsilon \ge 0$ theo bất đẳng thức Jensen: ta có $f(w) \ge f(m) + f'(m)(w - m)$ với mọi $w$ và $m$. Ta đặt $m = u_\varepsilon(x, t)$ và lấy trung bình trên các giá trị $w$ của $u$ gần $(x, t)$ với trọng số $\zeta_\varepsilon$. Số hạng tuyến tính có trung bình bằng $0$.

Cho $\eta \in C^2(\mathbb{R})$ lồi và $q' = \eta'f'$, và cho $\psi \ge 0$ là một hàm thử có giá nằm trong miền $t \ge 2t_0 > 0$. Với $\varepsilon < t_0$, ta nhân phương trình với $\eta'(u_\varepsilon)\psi$ và lấy tích phân từng phần:
$$ \iint \big( \eta(u_\varepsilon)\psi_t + q(u_\varepsilon)\psi_x \big) = \iint (r_\varepsilon)_x \eta'(u_\varepsilon)\psi = -\iint r_\varepsilon \big( \eta''(u_\varepsilon)(u_\varepsilon)_x\psi + \eta'(u_\varepsilon)\psi_x \big) . $$ {#eq:pcs-error}
Chặn @eq:pcs-one-sided cũng đúng cho các giá trị trung bình, với các thời điểm $t - s \ge t_0$. Vậy $(u_\varepsilon)_x \le \frac{1}{\theta t_0}$ trên giá của $\psi$. Vì $r_\varepsilon$, $\eta''$ và $\psi$ đều $\ge 0$, vế phải ít nhất bằng $-C\iint_K r_\varepsilon$, trong đó $K$ là giá của $\psi$ và $C$ không phụ thuộc vào $\varepsilon$.

Trên $K$, ta có $u_\varepsilon \to u$ và $f(u)_\varepsilon \to f(u)$ trong $L^1$ (@prop:lsp-mollify, sau khi đặt $u = 0$ ở xa $K$), và $|f(u_\varepsilon) - f(u)| \le M|u_\varepsilon - u|$. Vậy $\iint_K r_\varepsilon \to 0$. Tương tự, $\eta(u_\varepsilon) \to \eta(u)$ và $q(u_\varepsilon) \to q(u)$ trong $L^1$ trên $K$. Do đó $\iint (\eta(u)\psi_t + q(u)\psi_x) \ge 0$. Ta dùng điều này cho $\eta_\delta$ và $q_\delta$ của @sec:pcs-entropy và cho $\delta \to 0$. Đây chính là @eq:pcs-entropy.

Bước 6. Cho $x$ là một điểm Lebesgue của $g$, đặt $c = g(x)$ và $q = f'(c)$. Với $t > 0$ sao cho $x \notin N_t$, đặt $p = \frac{x - y(x, t)}{t}$. Theo @thm:phj-hopf-lax, có một số $R$ không phụ thuộc vào $t$ với $|p| \le R$. Ta có thể lấy $R \ge |q|$. Điểm $y = x - tp$ tốt hơn điểm $x - tq$, nên
$$ t\big( L(p) - L(q) \big) \le G(x - tq) - G(x - tp) = \int_{x - tp}^{x - tq} g(y) \, dy \le ct(p - q) + \int_{x - Rt}^{x + Rt} |g(y) - c| \, dy . $$
Vì $x$ là một điểm Lebesgue nên tích phân cuối là $o(t)$ khi $t \to 0$. Vậy $L(p) - cp \le L(q) - cq + o(1)$. Hàm $L(p) - cp$ liên tục và lồi ngặt, và đạo hàm của nó bằng $0$ tại $p = q$ theo @eq:pcs-l-prime. Điểm cực tiểu duy nhất của nó là $q$, và do đó $p \to q$ khi $t \to 0$. Do đó $u(x, t) = L'(p) \to L'(q) = g(x)$.

Bây giờ cho $t_j \to 0$ là một dãy bất kỳ. Bên ngoài một tập có độ đo $0$, điểm $x$ là một điểm Lebesgue và không thuộc tập $N_{t_j}$ nào, nên $u(x, t_j) \to g(x)$. Theo định lý hội tụ bị trội, $\int_{-R}^R |u(x, t_j) - g(x)| \, dx \to 0$. Dãy được chọn tùy ý, nên giới hạn tồn tại khi $t \to 0$. Cùng với Bước 5, $u$ là một nghiệm entropy, và theo @cor:pcs-unique nó là nghiệm duy nhất.
:::

Chặn @eq:pcs-one-sided mạnh hơn điều kiện entropy. Nó nói rằng $u$ có thể giảm nhanh tùy ý, nhưng độ dốc đi lên của nó không vượt quá $\frac{1}{\theta t}$. Với quạt của phương trình Burgers, độ dốc đúng bằng $\frac1t$. Đây là tính nửa lõm của $U$ (@prop:phj-semiconcave). Chặn này không phụ thuộc vào dữ kiện, và @exr:pcs-oleinik1957 cho thấy nó có thể thay thế các bất đẳng thức @eq:pcs-entropy.

## Công thức dưới dạng một chương trình

Với phương trình Burgers, ta được $u(x, t) = \frac{x - y}{t}$, trong đó $y$ làm cực tiểu $\frac{(x - y)^2}{2t} + G(y)$. Ta tìm $y$ trên một lưới. Phần 1 của định lý giúp tiết kiệm công sức. Nếu đã biết $y$ cho điểm ở giữa trong các điểm $x$ thì các điểm bên trái nó chỉ cần phần lưới tới $y$. Các điểm bên phải chỉ cần phần còn lại.

::: algorithm alg:pcs-lax-oleinik (Nghiệm qua một bài toán cực tiểu)
1. đầu vào: các giá trị $G_j$ của $G$ tại các điểm lưới $y_j$, thời điểm $t$, và các điểm $x_0 < x_1 < \dots$
2. với điểm giữa $x$ của danh sách, tìm $y_j$ trong miền hiện tại có $\frac{(x - y_j)^2}{2t} + G_j$ nhỏ nhất
3. đặt $u(x, t) = \frac{x - y_j}{t}$
4. làm các bước 2 và 3 cho nửa trái của danh sách với miền tới $y_j$, và cho nửa phải với miền từ $y_j$ trở đi
:::

```go file=examples/N9/conservation/conservation.go region=search
var solve func(lo, hi, first, last int)
solve = func(lo, hi, first, last int) {
    if lo > hi {
        return
    }
    mid, best, at := (lo+hi)/2, math.Inf(1), first
    for j := first; j <= last; j++ {
        d := x[mid] - (y0 + float64(j)*h)
        if a := d*d/(2*t) + G[j]; a < best {
            best, at = a, j
        }
    }
    u[mid] = (x[mid] - (y0 + float64(at)*h)) / t
    solve(lo, mid-1, first, at)
    solve(mid+1, hi, at, last)
}
solve(0, len(x)-1, 0, len(G)-1)
```

Với $N$ điểm lưới và $N$ điểm $x$, mỗi tầng đệ quy cần nhiều nhất $3N$ bước, và có khoảng $\log_2 N$ tầng. Với dữ kiện $1$ trên $[0, 1]$ tại thời điểm $t = 4$, chương trình tìm được sóng xung kích tại $x = 2\sqrt2$ với sai số không quá hai ô. Ở xa sóng xung kích, sai số với $h = \frac{1}{100}$ là $0.00125 = \frac{h}{2t}$, vì giá trị $y$ tốt nhất có thể cách lưới nửa ô.

::: check chk:pcs-lax-oleinik
1. Tính $y(x, t)$ và $u$ với $f(u) = \frac12 u^2$ và $g(x) = x$. Giá trị $u_x$ lớn bao nhiêu?
2. Tìm $U$ và các điểm cực tiểu của nó với $g = 1$ khi $x < 0$ và $g = 0$ khi $x > 0$. Ở đâu có hai điểm cực tiểu?
3. Bước 5 dùng tính lồi của $f$ ở đâu, và dùng việc $u$ không tăng nhanh ở đâu?
:::
