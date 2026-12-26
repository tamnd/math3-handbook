---
title: Biến phân toàn phần
source: content/N3-real-analysis/12-bounded-variation/01-bv-variation.md
source_hash: "2aca8ab9"
translator: agent
reviewed_by: ""
---

Một phân hoạch của $[a, b]$ cắt đồ thị của một hàm số thành các mảnh. Trên mỗi mảnh, ta ghi lại hàm số dịch chuyển bao xa từ đầu này sang đầu kia, và ta cộng các khoảng cách đó. Các phân hoạch mịn hơn thấy được nhiều chuyển động hơn, và cận trên đúng theo mọi phân hoạch đo toàn bộ quãng đường lên xuống của đồ thị.

## Biến phân của một hàm số

Như trong N1 (@def:ri-partition), một phân hoạch $P$ của $[a, b]$ là một tập hữu hạn các điểm $a = x_0 < x_1 < \dots < x_m = b$. Với một hàm số $f \colon [a, b] \to \mathbb{R}$, ta viết
$$ V(f, P) = \sum_{i = 1}^{m} |f(x_i) - f(x_{i-1})| . $$ {#eq:bv-variation-sum}

::: definition def:bv-variation (Biến phân toàn phần)
**Biến phân toàn phần của hàm số** $f \colon [a, b] \to \mathbb{R}$ là
$$ V_a^b(f) = \sup_P V(f, P) , $$
cận trên đúng lấy theo mọi phân hoạch $P$ của $[a, b]$. Nó là một số trong $[0, \infty]$.
:::

::: lean def:bv-variation
:::

Nếu ta thêm một điểm $y$ giữa $x_{i-1}$ và $x_i$, số hạng $|f(x_i) - f(x_{i-1})|$ trở thành $|f(y) - f(x_{i-1})| + |f(x_i) - f(y)|$, và theo bất đẳng thức tam giác, số này không nhỏ hơn số hạng cũ. Vậy một phân hoạch mịn hơn $Q$ của $P$ cho
$$ V(f, Q) \ge V(f, P) . $$ {#eq:bv-refinement}
Phân hoạch $\{a, b\}$ cho $V_a^b(f) \ge |f(b) - f(a)|$. Với hàm số của @fig:bv-opening, phân hoạch tại bốn điểm đổi chiều cho tổng $6.08$, và mỗi phân hoạch mịn hơn vẫn giữ giá trị này, vì $f$ đơn điệu giữa các điểm đổi chiều. Vậy $V_0^3(f) = 6.08$.

::: definition def:bv-bounded-variation (Biến phân bị chặn)
Một hàm số $f \colon [a, b] \to \mathbb{R}$ có **biến phân bị chặn** khi $V_a^b(f) < \infty$. Ta viết $BV[a, b]$ cho tập các hàm số này.
:::

::: lean def:bv-bounded-variation
:::

Một hàm có biến phân bị chặn thì bị chặn. Với $x \in [a, b]$, phân hoạch $\{a, x, b\}$ cho $|f(x) - f(a)| \le V_a^b(f)$, nên $|f(x)| \le |f(a)| + V_a^b(f)$. Bất đẳng thức tam giác cho $V(f + g, P) \le V(f, P) + V(g, P)$ và $V(cf, P) = |c| \, V(f, P)$. Vậy tổng và bội của các hàm có biến phân bị chặn có biến phân bị chặn, và $BV[a, b]$ là một không gian vectơ. Tích được xét trong @exr:bv-algebra.

## Hàm đơn điệu và hàm Lipschitz

Với một hàm tăng, các số hạng của @eq:bv-variation-sum là $f(x_i) - f(x_{i-1})$, và với mỗi phân hoạch, tổng rút gọn thành $f(b) - f(a)$. Vậy một hàm tăng có $V_a^b(f) = f(b) - f(a)$, và một hàm giảm có $V_a^b(f) = f(a) - f(b)$. Các hàm trơn cũng có biến phân bị chặn.

::: proposition prop:bv-lipschitz (Hàm Lipschitz và hàm trơn) {lean="none: thư viện này chỉ có phần 1, cận trên cho hàm Lipschitz, chưa có công thức tích phân của phần 2"}
1. Nếu $|f(x) - f(y)| \le L |x - y|$ với mọi $x, y \in [a, b]$, thì $V_a^b(f) \le L (b - a)$.
2. Nếu $f$ có đạo hàm liên tục trên $[a, b]$, thì
$$ V_a^b(f) = \int_a^b |f'(x)| \, dx . $$ {#eq:bv-variation-integral}
:::

::: proof
1. Với mỗi phân hoạch, $V(f, P) \le \sum L (x_i - x_{i-1}) = L (b - a)$.
2. Theo định lý cơ bản của giải tích (@thm:ftc-second), $|f(x_i) - f(x_{i-1})| = \big| \int_{x_{i-1}}^{x_i} f' \big| \le \int_{x_{i-1}}^{x_i} |f'|$. Cộng theo $i$, ta được $V(f, P) \le \int_a^b |f'|$. Với bất đẳng thức ngược lại, định lý giá trị trung bình (@thm:mean-value) cho một điểm $s_i \in (x_{i-1}, x_i)$ với $f(x_i) - f(x_{i-1}) = f'(s_i)(x_i - x_{i-1})$. Vậy $V(f, P) = \sum |f'(s_i)| (x_i - x_{i-1})$ không nhỏ hơn tổng dưới của $|f'|$ ứng với $P$. Cận trên đúng của các tổng dưới theo $P$ là $\int_a^b |f'|$, nên $V_a^b(f) \ge \int_a^b |f'|$.
:::

Chẳng hạn, $V_0^{2\pi}(\sin) = \int_0^{2\pi} |\cos x| \, dx = 4$. Hàm sin tăng thêm $1$, giảm bớt $2$ rồi tăng thêm $1$. Hàm số $x^2 \sin(1/x)$ với giá trị $0$ tại $0$ có đạo hàm $2x \sin(1/x) - \cos(1/x)$ khi $x \ne 0$ và $0$ tại $0$. Đạo hàm bị chặn bởi $3$ trên $[0, 1]$, nên định lý giá trị trung bình làm cho hàm số là Lipschitz với hằng số $3$, và nó có biến phân bị chặn trên $[0, 1]$. Thừa số $x^2$ đóng vai trò quyết định.

::: example ex:bv-xsin (Một hàm liên tục có biến phân không bị chặn)
Đặt $f(x) = x \sin(1/x)$ với $0 < x \le 1$, và $f(0) = 0$. Cận $|f(x)| \le x$ làm cho $f$ liên tục tại $0$, nên $f$ liên tục trên $[0, 1]$. Tại các điểm $x_k = 1/((k + \frac12)\pi)$, sin bằng $\pm 1$, và $f(x_k) = (-1)^k x_k$. Phân hoạch $0 < x_n < x_{n-1} < \dots < x_1 < 1$ cho
$$ V(f, P) \ge \sum_{k = 1}^{n - 1} |f(x_k) - f(x_{k+1})| = \sum_{k = 1}^{n - 1} (x_k + x_{k+1}) \ge \frac{1}{\pi} \sum_{k = 1}^{n - 1} \frac{1}{k + 1} . $$
Chuỗi điều hòa phân kỳ, nên $V_0^1(f) = \infty$. @fig:bv-xsin cho thấy các độ cao $x_k$, mỗi độ cao được cộng hai lần.
:::

::: figure fig:bv-xsin {fig=n3-bv-xsin width=0.85}
Hàm số $x \sin(1/x)$ trên $[0, 0.4]$, nằm giữa hai đường thẳng $y = \pm x$. Tại các điểm $x_k = 1/((k + \frac12)\pi)$, nó chạm vào hai đường thẳng. Mỗi bước từ $x_{k+1}$ đến $x_k$ làm giá trị thay đổi $x_k + x_{k+1}$, và các độ cao này giảm như $2/(\pi k)$, nên tổng của chúng phân kỳ.
:::

## Biến phân cộng tính theo khoảng

::: proposition prop:bv-additive (Tính cộng tính của biến phân)
Cho $a < c < b$. Khi đó $V_a^b(f) = V_a^c(f) + V_c^b(f)$, với các quy tắc thông thường cho $\infty$. Nói riêng, $f$ có biến phân bị chặn trên $[a, b]$ đúng khi nó có biến phân bị chặn trên $[a, c]$ và trên $[c, b]$.
:::

::: proof
Một phân hoạch $P_1$ của $[a, c]$ và một phân hoạch $P_2$ của $[c, b]$ cùng tạo thành một phân hoạch $P$ của $[a, b]$ với $V(f, P) = V(f, P_1) + V(f, P_2)$. Lấy cận trên đúng theo $P_1$ rồi theo $P_2$, ta được $V_a^b(f) \ge V_a^c(f) + V_c^b(f)$. Ngược lại, cho $P$ là một phân hoạch của $[a, b]$, và đặt $Q = P \cup \{c\}$. Theo @eq:bv-refinement, $V(f, P) \le V(f, Q)$, và $Q$ tách thành các phân hoạch của $[a, c]$ và $[c, b]$. Vậy $V(f, P) \le V_a^c(f) + V_c^b(f)$, và cận trên đúng cũng vậy.
:::

::: lean prop:bv-additive
:::

## Tính biến phân

Định nghĩa lấy cận trên đúng theo mọi phân hoạch, còn một chương trình chỉ thử được hữu hạn phân hoạch. Với các hàm liên tục, các phân hoạch đều là đủ.

::: proposition prop:bv-mesh-limit (Biến phân như một giới hạn)
Cho $f$ liên tục trên $[a, b]$. Khi đó $V(f, P) \to V_a^b(f)$ khi đường kính của $P$ dần tới $0$. Nói riêng, các tổng ứng với các phân hoạch đều có $n$ mảnh dần tới $V_a^b(f)$, dù giá trị này hữu hạn hay không.
:::

::: proof
Theo @thm:mcont-heine-cantor, hàm số $f$ liên tục đều. Gọi $\omega(\delta)$ là cận trên đúng của $|f(u) - f(v)|$ theo $|u - v| \le \delta$, khi đó $\omega(\delta) \to 0$ khi $\delta \to 0$. Lấy một số $s < V_a^b(f)$ và một phân hoạch $P_0$ với $V(f, P_0) > s$, có $k$ điểm nằm trong $(a, b)$. Cho $P$ có đường kính $\delta$. Khi ta thêm một điểm $y$ giữa $x_{i-1}$ và $x_i$, tổng tăng nhiều nhất $|f(y) - f(x_{i-1})| + |f(x_i) - f(y)| \le 2 \omega(\delta)$. Vậy $V(f, P) \ge V(f, P \cup P_0) - 2 k \, \omega(\delta) \ge V(f, P_0) - 2 k \, \omega(\delta)$, và số này lớn hơn $s$ khi $\delta$ nhỏ. Vì $V(f, P) \le V_a^b(f)$ với mỗi $P$, khẳng định được chứng minh.
:::

::: algorithm alg:bv-variation (Biến phân của một hàm được lấy mẫu)
1. cho $f$, $a < b$ và một số mảnh $n$
2. đặt $x_i = a + i (b - a)/n$ với $i = 0, \dots, n$
3. đặt $V = 0$
4. với $i = 1, \dots, n$
5. | đặt $V = V + |f(x_i) - f(x_{i-1})|$
6. trả về $V$
:::

Chương trình Go `stieltjes` làm theo thuật toán. Các bước 3 đến 5 là những dòng sau.

```go file=examples/N3/stieltjes/stieltjes.go region=variation
v := 0.0
prev := f(x[0])
for _, xi := range x[1:] {
    cur := f(xi)
    if cur > prev {
        v += cur - prev
    } else {
        v += prev - cur
    }
    prev = cur
}
```

Với hàm số của @fig:bv-opening, các tổng với $n = 16$, $256$ và $4096$ mảnh là $5.9968$, $6.0759$ và $6.0762$. Với $x \sin(1/x)$ trên $[0, 1]$, các tổng với $n = 2^8$, $2^{12}$, $2^{16}$ và $2^{20}$ mảnh là $2.32$, $3.21$, $4.06$ và $4.97$. Chúng tăng khoảng $0.88 = (\log 16)/\pi$ mỗi lần $n$ được nhân với $16$, tức là tăng như $(\log n)/\pi$, và @prop:bv-mesh-limit xác nhận rằng chúng không có giới hạn hữu hạn.

::: check chk:bv-variation
1. Tìm $V_{-1}^{2}(f)$ với $f(x) = x^2$.
2. Cho $f$ bằng $0$ trên $[0, 1)$ và bằng $1$ trên $[1, 2]$, và cho $g = f$ trừ tại một điểm: $g(1) = 3$. Tìm $V_0^2(f)$ và $V_0^2(g)$.
3. Chứng minh rằng $V_a^b(f) = 0$ đúng khi $f$ là hằng số.
:::
