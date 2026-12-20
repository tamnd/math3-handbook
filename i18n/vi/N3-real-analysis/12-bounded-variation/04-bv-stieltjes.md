---
title: Tích phân Riemann-Stieltjes
source: content/N3-real-analysis/12-bounded-variation/04-bv-stieltjes.md
source_hash: "66e1c8a5"
translator: agent
reviewed_by: ""
---

Một tổng Riemann gán cho giá trị $f(t_i)$ trọng số là độ dài $x_i - x_{i-1}$ của mảnh chứa nó. Thomas Stieltjes gán cho nó trọng số là khối lượng $\alpha(x_i) - \alpha(x_{i-1})$ mà một phân bố khối lượng trên đường thẳng đặt vào mảnh đó, trong đó $\alpha(x)$ là khối lượng ở bên trái $x$. Cùng ý tưởng ấy bao gồm các tổng, các tích phân thông thường và các hỗn hợp của hai loại.

## Tổng và tích phân

::: definition def:bv-rs-sum (Tổng Riemann-Stieltjes)
Cho $f, \alpha \colon [a, b] \to \mathbb{R}$, và cho $P = \{x_0, \dots, x_m\}$ là một phân hoạch của $[a, b]$ với các điểm đánh dấu $t_i \in [x_{i-1}, x_i]$, như trong @def:riemann-sum. **Tổng Riemann-Stieltjes** của $f$ theo $\alpha$ là
$$ S(f, \alpha, P, t) = \sum_{i = 1}^{m} f(t_i) \, \big( \alpha(x_i) - \alpha(x_{i-1}) \big) . $$
Hàm $\alpha$ là **hàm tích phân theo**. Ta viết $\Delta \alpha_i = \alpha(x_i) - \alpha(x_{i-1})$.
:::

::: lean def:bv-rs-sum
:::

::: definition def:bv-rs-integral (Tích phân Riemann-Stieltjes)
Hàm $f$ khả tích Riemann-Stieltjes theo $\alpha$ trên $[a, b]$ khi có một số $I$ với tính chất sau: với mỗi $\varepsilon > 0$ có $\delta > 0$ sao cho
$$ |S(f, \alpha, P, t) - I| < \varepsilon $$
với mỗi phân hoạch $P$ có $\operatorname{mesh}(P) < \delta$ (@def:mesh) và mỗi cách chọn điểm đánh dấu. Số $I$ là **tích phân Riemann-Stieltjes** $\int_a^b f \, d\alpha$.
:::

::: lean def:bv-rs-integral
:::

Giới hạn là duy nhất, như với dãy số. Với $\alpha(x) = x$, các tổng là các tổng Riemann, và theo @thm:riemann-sums-converge, tích phân là tích phân Riemann của N1. Các tổng tuyến tính theo $f$ và theo $\alpha$. Vậy nếu $\int f \, d\alpha$ và $\int g \, d\alpha$ tồn tại, thì $\int (f + g) \, d\alpha$ tồn tại và bằng tổng của chúng, và điều tương tự đúng với các bội hằng số và với tổng của các hàm tích phân theo. Một hàm tích phân theo là hằng số cho tích phân bằng $0$.

Một số sách, trong đó có [@rudin1976, Chapter 6], cho các phân hoạch mịn dần bằng cách lấy phân hoạch mịn hơn thay vì bằng đường kính. Hai định nghĩa cho cùng một tích phân khi $f$ liên tục, đây là trường hợp chính của chương này. Chúng khác nhau khi $f$ và $\alpha$ cùng nhảy tại một điểm (@exr:bv-common-discontinuity).

## Hàm tích phân theo là hàm bậc thang

Nếu $\alpha$ là hằng số trên một khoảng, các mảnh nằm trong khoảng đó không đóng góp gì. Chỉ những nơi $\alpha$ thay đổi mới được tính. Với một hàm bậc thang $\alpha$, đó là các bước nhảy của nó, và tích phân trở thành một tổng hữu hạn (@fig:bv-rs-sum).

::: figure fig:bv-rs-sum {fig=n3-bv-rs-sum width=0.9}
Một tổng Riemann-Stieltjes của $f(x) = 1 + x^2/4$ với hàm tích phân theo $\alpha(x) = \lfloor x \rfloor$ trên $[0, 3.5]$, ứng với một phân hoạch có đường kính $0.25$ và điểm đánh dấu là trung điểm. (a) Đồ thị của $f$ và các điểm đánh dấu; chỉ ba mảnh kết thúc tại một bước nhảy của $\alpha$ có $\Delta\alpha_i \ne 0$. (b) Hàm tích phân theo, với các bước nhảy $1$ tại $1$, $2$ và $3$. Tổng là $f(0.875) + f(1.875) + f(2.875) = 6.14$, gần với tích phân $f(1) + f(2) + f(3) = 6.5$.
:::

::: proposition prop:bv-step-integrator (Hàm tích phân theo là hàm bậc thang)
Cho $a = c_0 < c_1 < \dots < c_k = b$, và cho $\alpha$ là hằng số trên mỗi khoảng mở $(c_{j-1}, c_j)$. Cho $f$ bị chặn trên $[a, b]$ và liên tục tại mỗi $c_j$. Khi đó
$$ \int_a^b f \, d\alpha = \sum_{j = 0}^{k} f(c_j) \, \big( \alpha(c_j^+) - \alpha(c_j^-) \big) , $$ {#eq:bv-step-integrator}
với các quy ước $\alpha(a^-) = \alpha(a)$ và $\alpha(b^+) = \alpha(b)$.
:::

::: proof
Viết $J_j = \alpha(c_j^+) - \alpha(c_j^-)$ và $V = \sum_j \big( |\alpha(c_j) - \alpha(c_j^-)| + |\alpha(c_j^+) - \alpha(c_j)| \big)$. Cho $\varepsilon > 0$, và chọn $\delta > 0$ nhỏ hơn một nửa của mỗi khe $c_j - c_{j-1}$, sao cho $|f(t) - f(c_j)| < \varepsilon$ khi $|t - c_j| < 2\delta$, với mỗi $j$. Cho $P$ có đường kính nhỏ hơn $\delta$. Một mảnh $[x_{i-1}, x_i]$ không chứa $c_j$ nào nằm trong một khoảng $(c_{j-1}, c_j)$ nào đó, nên $\Delta \alpha_i = 0$. Mỗi mảnh còn lại chứa đúng một $c_j$, vì các khe lớn hơn $2\delta$. Các mảnh chứa $c_j$ là một hoặc hai mảnh kề nhau, và hợp của chúng là một khoảng $[u, w]$ với $u < c_j < w$, trừ trường hợp $u = a$ với $c_0$ và $w = b$ với $c_k$. Vì $\alpha$ là hằng số trên $(c_{j-1}, c_j)$ và trên $(c_j, c_{j+1})$, tổng các $\Delta \alpha_i$ của chúng là $\alpha(w) - \alpha(u) = J_j$. Các điểm đánh dấu của chúng cách $c_j$ không quá $\delta$. Vậy
$$ \Big| S(f, \alpha, P, t) - \sum_{j} f(c_j) J_j \Big| \le \sum_j \sum_{[x_{i-1}, x_i] \ni c_j} |f(t_i) - f(c_j)| \, |\Delta \alpha_i| \le \varepsilon V . $$
Ở đây tổng $\sum |\Delta \alpha_i|$ theo các mảnh tại $c_j$ nhiều nhất bằng số hạng của $V$ ứng với $c_j$, vì các mảnh này chỉ làm $\alpha$ thay đổi tại $c_j$.
:::

Chẳng hạn, $\lfloor x \rfloor$ nhảy một lượng $1$ tại mỗi số nguyên, nên với mỗi hàm liên tục $f$
$$ \int_0^N f(x) \, d\lfloor x \rfloor = \sum_{n = 1}^{N} f(n) . $$ {#eq:bv-floor-sum}
Một tổng là một tích phân Riemann-Stieltjes, và @sec:bv-uses dùng điều này để biến tổng thành tích phân.

## Hàm tích phân theo là hàm trơn

::: proposition prop:bv-smooth-integrator (Hàm tích phân theo là hàm trơn)
Cho $\alpha$ có đạo hàm liên tục trên $[a, b]$, và cho $f$ khả tích Riemann trên $[a, b]$. Khi đó $\int_a^b f \, d\alpha$ tồn tại, và
$$ \int_a^b f \, d\alpha = \int_a^b f(x) \, \alpha'(x) \, dx . $$ {#eq:bv-smooth-integrator}
:::

::: proof
Cho $|f| \le B$. Theo định lý giá trị trung bình, $\Delta \alpha_i = \alpha'(s_i) \Delta x_i$ với một $s_i \in (x_{i-1}, x_i)$ nào đó. Vậy
$$ \Big| S(f, \alpha, P, t) - \sum_{i} f(t_i) \alpha'(t_i) \Delta x_i \Big| \le B \sum_i |\alpha'(s_i) - \alpha'(t_i)| \, \Delta x_i \le B \, \omega(\operatorname{mesh}(P)) (b - a) , $$
trong đó $\omega(\delta)$ là cận trên đúng của $|\alpha'(u) - \alpha'(v)|$ theo $|u - v| \le \delta$. Nó dần tới $0$ cùng với $\delta$, vì $\alpha'$ liên tục đều. Tích $f \alpha'$ khả tích (@exr:ri-product), và tổng thứ hai là tổng Riemann của nó, tổng này dần tới $\int_a^b f \alpha'$ theo @thm:riemann-sums-converge.
:::

Chẳng hạn, $\int_0^1 x \, d(x^2) = \int_0^1 2 x^2 \, dx = \frac23$. Một hàm tích phân theo là tổng của một hàm bậc thang và một hàm trơn cho tổng của hai kết quả, nhờ tính tuyến tính theo $\alpha$.

## Tổng trên và tổng dưới

Với một hàm tích phân theo là hàm tăng, các trọng số $\Delta \alpha_i$ không âm, và phương pháp Darboux của N1 dùng được. Cho $f$ bị chặn, và cho $M_i$ và $m_i$ là cận trên đúng và cận dưới đúng của $f$ trên $[x_{i-1}, x_i]$. Tổng trên và tổng dưới là
$$ U(f, \alpha, P) = \sum_i M_i \, \Delta \alpha_i , \qquad L(f, \alpha, P) = \sum_i m_i \, \Delta \alpha_i . $$
Với mỗi cách chọn điểm đánh dấu, $L(f, \alpha, P) \le S(f, \alpha, P, t) \le U(f, \alpha, P)$.

::: lemma lem:bv-darboux (Làm mịn phân hoạch với một hàm tích phân theo là hàm tăng)
Cho $\alpha$ tăng, và cho $Q$ là một phân hoạch mịn hơn $P$. Khi đó
$$ L(f, \alpha, P) \le L(f, \alpha, Q) \le U(f, \alpha, Q) \le U(f, \alpha, P) . $$
Vậy $L(f, \alpha, P_1) \le U(f, \alpha, P_2)$ với hai phân hoạch bất kỳ $P_1$ và $P_2$.
:::

::: proof
Chứng minh của @lem:ri-refinement áp dụng được, với $\Delta x_i$ thay bằng $\Delta \alpha_i \ge 0$. Nếu một điểm $y$ chia đôi $[x_{i-1}, x_i]$, thì $M_i \Delta \alpha_i = M_i (\alpha(y) - \alpha(x_{i-1})) + M_i (\alpha(x_i) - \alpha(y))$, và các cận trên đúng trên hai nửa nhiều nhất là $M_i$. Với khẳng định cuối, so sánh cả hai tổng với các tổng của $P_1 \cup P_2$.
:::

::: proposition prop:bv-darboux-criterion (Một tiêu chuẩn tồn tại)
Cho $\alpha$ tăng và $f$ bị chặn trên $[a, b]$. Nếu $U(f, \alpha, P) - L(f, \alpha, P) \to 0$ khi $\operatorname{mesh}(P) \to 0$, thì $\int_a^b f \, d\alpha$ tồn tại, và
$$ |S(f, \alpha, P, t) - \textstyle\int_a^b f \, d\alpha| \le U(f, \alpha, P) - L(f, \alpha, P) $$
với mỗi phân hoạch có đánh dấu.
:::

::: proof
Theo @lem:bv-darboux, cận trên đúng $I$ của các tổng dưới nhiều nhất bằng mỗi tổng trên. Vậy $I$ và $S(f, \alpha, P, t)$ đều nằm trong $[L(f, \alpha, P), U(f, \alpha, P)]$, và khoảng cách giữa chúng nhiều nhất bằng độ dài của đoạn này, độ dài này dần tới $0$ cùng với đường kính.
:::

## Tính các tổng

::: algorithm alg:bv-rs-sum (Một tổng Riemann-Stieltjes)
1. cho $f$, $\alpha$, một phân hoạch $x_0 < \dots < x_m$ và các điểm đánh dấu $t_1, \dots, t_m$
2. đặt $S = 0$ và $A = \alpha(x_0)$
3. với $i = 1, \dots, m$
4. | đặt $A' = \alpha(x_i)$
5. | đặt $S = S + f(t_i)(A' - A)$ và $A = A'$
6. trả về $S$
:::

Chương trình `stieltjes` làm theo thuật toán, kèm một phép kiểm tra rằng mỗi điểm đánh dấu nằm trong mảnh của nó. Các bước 2 đến 5 là những dòng sau.

```go file=examples/N3/stieltjes/stieltjes.go region=rs-sum
s := 0.0
prev := alpha(x[0])
for i, ti := range t {
    if ti < x[i] || ti > x[i+1] {
        return 0, ErrTags
    }
    cur := alpha(x[i+1])
    s += f(ti) * (cur - prev)
    prev = cur
}
```

Với $f(x) = x^2$ và $\alpha(x) = \lfloor x \rfloor$ trên $[0, 3]$, @eq:bv-floor-sum cho $1 + 4 + 9 = 14$. Chương trình, với $n$ mảnh bằng nhau và điểm đánh dấu là trung điểm, cho $13.94$ khi $n = 300$ và $13.994$ khi $n = 3000$. Các điểm đánh dấu lệch khỏi mỗi bước nhảy nửa mảnh có độ dài $h = 3/n$, nên sai số khoảng $(1 + 2 + 3) h = 18/n$.

::: check chk:bv-stieltjes
1. Tính $\int_0^2 x \, d\alpha$ với $\alpha = 0$ trên $[0, 1)$ và $\alpha = 1$ trên $[1, 2]$.
2. Tính $\int_0^{\pi/2} \cos x \, d(\sin x)$.
3. Cho $\alpha$ tăng. Chứng minh rằng $\int_a^b 1 \, d\alpha = \alpha(b) - \alpha(a)$.
:::
