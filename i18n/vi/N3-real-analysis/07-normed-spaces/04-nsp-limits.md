---
title: Giới hạn, tích phân và đạo hàm
source: content/N3-real-analysis/07-normed-spaces/04-nsp-limits.md
source_hash: "f290a8e1"
translator: agent
reviewed_by: ""
---

N1 đã chứng minh rằng tích phân của các hàm liên tục chuyển qua giới hạn đều (@thm:uniform-limit-integral), và đạo hàm chuyển qua giới hạn khi các đạo hàm hội tụ đều (@thm:uniform-limit-derivative). Mục này phát biểu lại cả hai sự kiện bằng ngôn ngữ của các không gian định chuẩn, và mở rộng sự kiện thứ nhất cho các hàm khả tích Riemann. Mục này cũng chứng minh định lý Dini trên mỗi không gian mêtric compact.

## Tích phân

Giới hạn đều của các hàm khả tích là khả tích, và tích phân liên tục đối với chuẩn sup.

::: proposition prop:nsp-integral-limit (Tích phân của các giới hạn đều)
Cho $f_n$ khả tích Riemann trên $[a, b]$, và cho $f_n \to f$ đều trên $[a, b]$. Khi đó $f$ khả tích Riemann, và
$$ \left| \int_a^b f_n - \int_a^b f \right| \le (b - a) \, \lVert f_n - f \rVert_\infty . $$
:::

::: proof
Đặt $\delta_n = \lVert f_n - f \rVert_\infty$. Hàm $f$ bị chặn, vì $|f| \le |f_n| + \delta_n$. Cho $P$ là một phân hoạch của $[a, b]$. Trên mỗi khoảng của $P$, sup của $f$ không vượt quá sup của $f_n$ cộng $\delta_n$, và inf của $f$ không nhỏ hơn inf của $f_n$ trừ $\delta_n$. Độ dài các khoảng có tổng bằng $b - a$, nên
$$ U(f, P) - L(f, P) \le U(f_n, P) - L(f_n, P) + 2 (b - a) \delta_n . $$
Cho $\varepsilon > 0$. Chọn $n$ với $2(b - a)\delta_n < \varepsilon/2$, rồi dùng @thm:riemann-criterion để chọn $P$ với $U(f_n, P) - L(f_n, P) < \varepsilon/2$. Khi đó $U(f, P) - L(f, P) < \varepsilon$, và @thm:riemann-criterion chỉ ra rằng $f$ khả tích. Hiệu $f_n - f$ khả tích với các giá trị trong $[-\delta_n, \delta_n]$, nên theo @thm:integral-properties, tích phân của nó nằm trong $[-(b - a)\delta_n, (b - a)\delta_n]$.
:::

Vậy các hàm khả tích Riemann tạo thành một không gian con đóng $R[a, b]$ của không gian Banach $B([a, b])$, và $R[a, b]$ là một không gian Banach với chuẩn sup. Tích phân $I(f) = \int_a^b f$ là một ánh xạ tuyến tính trên nó với $|I(f)| \le (b - a) \lVert f \rVert_\infty$. Theo @prop:nsp-norm-metric, $|I(f) - I(g)| \le (b - a) \lVert f - g \rVert_\infty$, nên $I$ là một ánh xạ Lipschitz. @sec:nsp-operators nghiên cứu các ánh xạ tuyến tính có cận dạng này.

Với các giới hạn theo từng điểm, mọi điều trên đều không còn đúng. Đặt $f_n(x) = n^2 x (1 - x)^n$ trên $[0, 1]$. Tại mỗi $x$, các giá trị dần tới $0$, nhưng
$$ \int_0^1 f_n = \frac{n^2}{(n + 1)(n + 2)} \to 1 . $$
Các đồ thị là những cái bướu gần $0$. Đỉnh nằm tại $x = 1/(n + 1)$, với chiều cao $n \big( n/(n + 1) \big)^{n+1}$, tăng như $n/e$. Vậy $\lVert f_n \rVert_\infty \to \infty$, và sự hội tụ không đều.

## Đạo hàm

Sự hội tụ đều của $f_n$ không nói gì về các đạo hàm. Các hàm $\sin(nx)/n$ dần tới $0$ đều, trong khi các đạo hàm $\cos(nx)$ của chúng không hội tụ tại hầu hết các điểm. Chuẩn sup không nhìn thấy đạo hàm, còn chuẩn $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$ của @ex:nsp-normed-spaces thì có.

::: proposition prop:nsp-derivative-limit (Không gian $C^1[a, b]$ là đầy đủ)
Không gian $C^1[a, b]$ với chuẩn $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$ là một không gian Banach. Với chuẩn sup thay cho chuẩn này, nó không đầy đủ.
:::

::: proof
Cho $(f_n)$ là một dãy Cauchy đối với $\lVert \cdot \rVert_{C^1}$. Cả $\lVert f_n - f_m \rVert_\infty$ và $\lVert f_n' - f_m' \rVert_\infty$ đều không vượt quá $\lVert f_n - f_m \rVert_{C^1}$. Vậy $(f_n)$ và $(f_n')$ là các dãy Cauchy của không gian Banach $C[a, b]$, với các giới hạn $f$ và $g$ nào đó. Theo @thm:uniform-limit-derivative, $f$ khả vi với $f' = g$, và $g$ liên tục. Vậy $f \in C^1[a, b]$, và
$$ \lVert f_n - f \rVert_{C^1} = \lVert f_n - f \rVert_\infty + \lVert f_n' - g \rVert_\infty \to 0 . $$
Với khẳng định thứ hai, đặt $f_n(x) = \sqrt{x^2 + 1/n}$ trên $[-1, 1]$. Mỗi $f_n$ nằm trong $C^1[-1, 1]$, và
$$ 0 \le f_n(x) - |x| = \frac{1/n}{\sqrt{x^2 + 1/n} + |x|} \le \frac{1}{\sqrt n} . $$
Vậy $f_n \to |x|$ trong $C[-1, 1]$, và $(f_n)$ là một dãy Cauchy đối với chuẩn sup. Giới hạn của nó không khả vi tại $0$. Nếu $(f_n)$ có một giới hạn $h$ trong $C^1[-1, 1]$ đối với chuẩn sup thì $h = |x|$, mâu thuẫn.
:::

## Định lý Dini

Một dãy đơn điệu các hàm liên tục có giới hạn liên tục thì hội tụ đều trên một tập compact. N1 đã chứng minh điều này trên $[a, b]$ bằng định lý Bolzano-Weierstrass (@prop:fs-dini). Với các phủ mở, chứng minh dùng được trên mỗi không gian mêtric compact, và nó trở nên ngắn hơn.

::: proposition prop:nsp-dini (Định lý Dini)
Cho $K$ là một không gian mêtric compact, và cho $f_n, f \colon K \to \mathbb{R}$ liên tục. Nếu $f_n(x) \le f_{n+1}(x)$ với mọi $n$ và $x$, và $f_n \to f$ theo từng điểm, thì $f_n \to f$ đều trên $K$. Điều tương tự đúng khi $f_n(x) \ge f_{n+1}(x)$ với mọi $n$ và $x$.
:::

::: proof
Đặt $g_n = f - f_n$. Mỗi $g_n$ liên tục, $g_n \ge g_{n+1} \ge 0$, và $g_n(x) \to 0$ với mỗi $x$. Cho $\varepsilon > 0$, và đặt $U_n = \{ x \in K : g_n(x) < \varepsilon \}$. Mỗi $U_n$ là mở, vì là nghịch ảnh của một tập mở qua một ánh xạ liên tục. Vì $g_{n+1} \le g_n$ nên $U_n \subseteq U_{n+1}$. Mỗi $x$ nằm trong một $U_n$ nào đó, vì $g_n(x) \to 0$. Vậy các tập $U_n$ tạo thành một phủ mở của $K$, và hữu hạn tập trong số chúng phủ $K$. Các tập này tăng dần, nên tập lớn nhất trong số đó, $U_N$, là toàn bộ $K$. Với $n \ge N$ và mọi $x$, điều này cho $0 \le g_n(x) \le g_N(x) < \varepsilon$. Với $f_n$ giảm, áp dụng điều này cho $-f_n$.
:::

::: lean prop:nsp-dini
:::

Chứng minh cần cả bốn giả thiết. Trên $[0, 1)$, một tập không compact, các hàm $x^n$ giảm tới giới hạn liên tục $0$, và sự hội tụ không đều. Trên $[0, 1]$, chúng giảm tới một giới hạn không liên tục. @exr:nsp-dini-fails yêu cầu tìm các ví dụ không có điều kiện đơn điệu.

::: example ex:nsp-dini-exp (Một dãy tăng)
Đặt $f_n(x) = (1 + x/n)^n$ trên $[0, 1]$. N1 chỉ ra rằng $f_n(x) \to e^x$ tại mỗi $x$. Dãy tăng theo $n$, theo bất đẳng thức giữa trung bình cộng và trung bình nhân, áp dụng cho $n + 1$ số $1, 1 + x/n, \dots, 1 + x/n$:
$$ \Big( 1 + \frac{x}{n} \Big)^n \le \Big( \frac{1 + n(1 + x/n)}{n + 1} \Big)^{n+1} = \Big( 1 + \frac{x}{n + 1} \Big)^{n+1} . $$
Theo định lý Dini, $f_n \to e^x$ đều trên $[0, 1]$. @fig:nsp-dini cho thấy $f_1$, $f_2$, $f_4$ và $f_8$. Sai số $e^x - f_n(x)$ tăng theo $x$, và giá trị lớn nhất $e - (1 + 1/n)^n$ của nó xấp xỉ $0.718$, $0.468$, $0.277$ và $0.152$ với các $n$ này.
:::

::: figure fig:nsp-dini {fig=n3-nsp-dini width=0.6}
Các hàm $(1 + x/n)^n$ với $n = 1, 2, 4, 8$ tăng tới $e^x$, đường cong đậm, trên $[0, 1]$. Tất cả đều liên tục, nên định lý Dini cho sự hội tụ đều. Khoảng cách lớn nhất nằm tại $x = 1$.
:::

## Một chuẩn sup được bảo đảm

Để kiểm tra một ước lượng đều trên máy tính, ta phải chặn $\lVert f \rVert_\infty$ với một $f$ cho trước trên $[a, b]$, chẳng hạn $f = f_n - f$. Các giá trị của $f$ tại hữu hạn điểm cho một cận dưới. Chúng không cho cận trên nào, vì $f$ có thể có một đỉnh cao và mảnh giữa hai điểm. Một hằng số Lipschitz $L$ của $f$ loại trừ những đỉnh như vậy. Cho $x < y$ là hai điểm kề nhau của một lưới với $|f(x)| = u$ và $|f(y)| = v$. Mỗi $t$ nằm giữa chúng có $|f(t)| \le u + L(t - x)$ và $|f(t)| \le v + L(y - t)$. Trung bình của hai cận cho
$$ |f(t)| \le \frac{u + v + L(y - x)}{2} \qquad (x \le t \le y) . $$

::: algorithm alg:nsp-certified-sup (Một cận được bảo đảm cho chuẩn sup)
1. cho $f$ trên $[a, b]$ với một hằng số Lipschitz $L$, và một số ô $n \ge 1$
2. đặt $h = (b - a)/n$ và $x_i = a + ih$ với $i = 0, \dots, n$
3. đặt $m = \max_i |f(x_i)|$
4. đặt $M = \max_{i < n} \big( |f(x_i)| + |f(x_{i+1})| + Lh \big)/2$
5. trả về $m$ và $M$, với $m \le \lVert f \rVert_\infty \le M$
:::

Trên mỗi ô, cận của bước 4 vượt giá trị lớn hơn trong hai giá trị nhiều nhất là $Lh/2$, nên $M - m \le Lh/2$. Chương trình Go đi qua lưới một lần.

```go file=examples/N3/supnorm/supnorm.go region=grid
for i := 1; i <= n; i++ {
    x := a + float64(i)*h
    if i == n {
        x = b
    }
    v := math.Abs(f(x))
    r.Evals++
    if v > r.Lower {
        r.Lower, r.Arg = v, x
    }
    if c := (prev + v + lip*h) / 2; c > r.Upper {
        r.Upper = c
    }
    prev = v
}
```

Để độ chênh giữa hai cận là $\tau$, cần khoảng $L(b - a)/(2\tau)$ giá trị. Gói này cũng có một phiên bản thích nghi, chỉ chia đôi một ô khi cận của ô đó còn vượt giá trị tốt nhất tìm được cho tới lúc đó nhiều hơn $\tau$. Với $x^{20}(1 - x)$ trên $[0, 1]$, với $L = 41$ và $\tau = 10^{-6}$, lưới cần $2.05 \times 10^7$ giá trị còn phiên bản thích nghi dùng $54441$. Các phép thử cũng tìm khoảng cách từ tổng riêng $s_n$ của @ex:nsp-cosine-series tới giới hạn của nó, và xác nhận rằng khoảng cách đó bằng phần dư $t_n$ của tiêu chuẩn M.

::: check chk:nsp-limits
1. Đặt $f_n(x) = x^n/n$ trên $[0, 1]$. $f_n$ có hội tụ trong $C[0, 1]$ không? Trong $C^1[0, 1]$ với $\lVert \cdot \rVert_{C^1}$ thì sao?
2. Đặt $f_n(x) = n x^n (1 - x)$ trên $[0, 1]$. Tìm giới hạn theo từng điểm và $\lVert f_n \rVert_\infty$. Sự hội tụ có đều không? Các tích phân có hội tụ tới tích phân của giới hạn không?
3. Chạy @alg:nsp-certified-sup bằng tay với $f(x) = x(1 - x)$ trên $[0, 1]$ với $L = 1$ và $n = 2$.
:::
