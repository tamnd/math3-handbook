---
title: Tiêu chuẩn Lebesgue
source: content/N3-real-analysis/13-lebesgue/03-leb-criterion.md
source_hash: "bc93e8d3"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn Riemann đòi một phân hoạch có hiệu $U(f, P) - L(f, P)$ nhỏ (@thm:riemann-criterion). Hiệu này là tổng của các dao độ nhân với các độ dài. Những mảnh mà $f$ dao động ít thì đóng góp ít. Những mảnh mà $f$ dao động nhiều thì phải có tổng độ dài nhỏ. Tiêu chuẩn Lebesgue cho biết khi nào điều này làm được.

## Tiêu chuẩn

::: theorem thm:leb-criterion (Tiêu chuẩn Lebesgue)
Một hàm bị chặn $f \colon [a, b] \to \mathbb{R}$ khả tích Riemann khi và chỉ khi tập $D$ các điểm mà $f$ không liên tục có độ đo không.
:::

Với một phân hoạch $P$ có các điểm $a = x_0 < \dots < x_m = b$ và các mảnh $J_i = [x_{i-1}, x_i]$ có độ dài $\Delta x_i$, hiệu này là
$$ U(f, P) - L(f, P) = \sum_{i = 1}^{m} \operatorname{osc}(f, J_i) \, \Delta x_i . $$ {#eq:leb-gap}

::: proof
Trước hết giả sử $f$ khả tích. Theo @prop:leb-oscillation-closed và @prop:leb-countable-union, chỉ cần chứng minh rằng mỗi tập $D_{1/n}$ có độ đo không. Cố định $n$ và $\varepsilon > 0$, và chọn một phân hoạch $P$ với $U(f, P) - L(f, P) < \varepsilon / n$. Gọi một mảnh $J_i$ là xấu nếu phần trong $(x_{i-1}, x_i)$ của nó chứa một điểm $x$ của $D_{1/n}$. Khi đó $J_i$ chứa $J_\delta$ quanh $x$ với $\delta$ nhỏ, nên $\operatorname{osc}(f, J_i) \ge \omega_f(x) \ge 1/n$. Theo @eq:leb-gap,
$$ \frac1n \sum_{\text{xấu } i} \Delta x_i \le U(f, P) - L(f, P) < \frac{\varepsilon}{n} , $$
nên các mảnh xấu có tổng độ dài nhỏ hơn $\varepsilon$. Các điểm còn lại của $D_{1/n}$ nằm trong số $m + 1$ điểm $x_i$. Thay mỗi mảnh xấu bằng một khoảng mở chứa nó và có độ dài $\Delta x_i + \varepsilon / m$. Phủ mỗi $x_i$ bằng một khoảng mở có độ dài $\varepsilon / (m + 1)$. Các khoảng mở này phủ $D_{1/n}$, và tổng độ dài của chúng nhỏ hơn $3 \varepsilon$. Vậy $D_{1/n}$ có độ đo không.

Ngược lại, giả sử $D$ có độ đo không, và cho $|f| \le B$ trên $[a, b]$. Cho $\eta > 0$. Tập $D_\eta$ là một tập con của $D$, nên nó có độ đo không, và nó đóng và bị chặn, nên compact. Phủ nó bằng các khoảng mở có tổng độ dài nhỏ hơn $\eta$, và giữ lại hữu hạn khoảng vẫn còn phủ nó. Hợp $G$ của chúng là hợp của hữu hạn khoảng mở rời nhau, có tổng độ dài nhỏ hơn $\eta$. Tập $K = [a, b] \setminus G$ là hợp của hữu hạn khoảng đóng, và $\omega_f(x) < \eta$ tại mỗi $x \in K$.

Với mỗi $x \in K$, chọn $\delta_x > 0$ với $\operatorname{osc}(f, J_{\delta_x}) < \eta$. Các khoảng mở $(x - \delta_x, x + \delta_x)$ phủ tập compact $K$. Cho $\delta$ là một số Lebesgue của phủ này (@thm:cpt-lebesgue-number). Chọn một phân hoạch $P$ chứa các đầu mút của các khoảng của $G$ nằm trong $[a, b]$, và cắt $K$ thành các mảnh có độ dài nhỏ hơn $\delta$. Mỗi mảnh của $P$ nằm trong bao đóng của $G$ hoặc nằm trong $K$.

Các mảnh nằm trong bao đóng của $G$ có tổng độ dài nhiều nhất $\eta$, và $\operatorname{osc}(f, J_i) \le 2 B$ trên mỗi mảnh. Một mảnh $J_i$ nằm trong $K$ có đường kính nhỏ hơn $\delta$, nên nó nằm trong một khoảng $(x - \delta_x, x + \delta_x)$ nào đó, và $\operatorname{osc}(f, J_i) \le \eta$. Theo @eq:leb-gap,
$$ U(f, P) - L(f, P) \le 2 B \eta + \eta (b - a) . $$
Số này nhỏ hơn mọi $\varepsilon > 0$ cho trước khi $\eta$ nhỏ. Vậy $f$ khả tích theo tiêu chuẩn Riemann.
:::

@fig:leb-criterion-proof minh họa phân hoạch trong nửa sau của chứng minh.

::: figure fig:leb-criterion-proof {fig=n3-leb-criterion-proof width=0.85}
Phân hoạch trong chứng minh của @thm:leb-criterion cho một hàm số có hai bước nhảy. Hai khoảng ngắn quanh các bước nhảy có tổng độ dài nhỏ, và trên đó dao độ lớn. Ở những chỗ khác, các mảnh ngắn, và dải giữa cận dưới đúng và cận trên đúng trên mỗi mảnh thì mỏng. Hiệu $U(f, P) - L(f, P)$ là tổng diện tích của các dải.
:::

## Các ô xấu

Chứng minh gợi ý một phép thử. Cắt $[a, b]$ thành $n$ ô có độ dài $h = (b - a)/n$, và cộng độ dài của các ô mà trên đó dao độ ít nhất là $\varepsilon$.

::: algorithm alg:leb-bad-intervals (Các ô xấu của một phân hoạch)
1. cho $a < b$, $n$, $\varepsilon > 0$ và các dao độ $\operatorname{osc}(f, J_i)$ của $f$ trên các ô $J_i$
2. đặt $h = (b - a)/n$ và $\beta = 0$
3. với $i = 1, \dots, n$
4. | nếu $\operatorname{osc}(f, J_i) \ge \varepsilon$, đặt $\beta = \beta + h$
5. trả về $\beta$
:::

Chương trình `oscillation` làm theo thuật toán, với các ô được đánh số từ $0$. Các bước 2 đến 5 là những dòng sau.

```go file=examples/N3/oscillation/oscillation.go region=bad
h := (b - a) / float64(n)
bad := 0.0
for i := 0; i < n; i++ {
    if osc(i) >= eps {
        bad += h
    }
}
return bad
```

::: proposition prop:leb-bad-length (Các ô xấu và tính khả tích)
Cho $f$ bị chặn trên $[a, b]$, và cho $\beta_n(\varepsilon)$ là đầu ra của @alg:leb-bad-intervals. Khi đó $f$ khả tích khi và chỉ khi $\beta_n(\varepsilon) \to 0$ khi $n \to \infty$, với mọi $\varepsilon > 0$.
:::

::: proof
Cho $P_n$ là phân hoạch thành $n$ ô, và cho $|f| \le B$. Theo @eq:leb-gap, các ô xấu cho $\varepsilon \beta_n(\varepsilon) \le U(f, P_n) - L(f, P_n)$, và tất cả các ô cùng nhau cho $U(f, P_n) - L(f, P_n) \le 2 B \beta_n(\varepsilon) + \varepsilon (b - a)$. Nếu $f$ khả tích, hiệu này dần tới $0$ khi đường kính dần tới $0$, vì tổng trên và tổng dưới là cận trên đúng và cận dưới đúng của các tổng Riemann của $P_n$ (@thm:riemann-sums-converge). Vậy $\beta_n(\varepsilon) \to 0$. Ngược lại, bất đẳng thức thứ hai và tiêu chuẩn Riemann cho tính khả tích.
:::

Chương trình tính chính xác dao độ của hàm Thomae trên một ô: nó bằng $1/q$ với $q$ nhỏ nhất sao cho ô đó chứa một phân số $p/q$. Với $\varepsilon = 0.1$, nó cho $\beta_n = 0.44$, $0.048$ và $0.0048$ với $n = 100$, $1000$ và $10\,000$. Các ô xấu là những ô chứa một trong $33$ phân số của $[0, 1]$ có $q \le 10$, nên $\beta_n$ giảm như $1/n$. Mục tiếp theo giải thích vì sao một hàm như vậy khả tích.

::: check chk:leb-criterion
1. Dùng @thm:leb-criterion để chứng minh rằng hàm chỉ tiêu của $\{1, \frac12, \frac13, \dots\}$ khả tích trên $[0, 1]$.
2. Dùng nó để chứng minh rằng hàm chỉ tiêu của tập Cantor khả tích trên $[0, 1]$. Tích phân của nó bằng bao nhiêu?
3. Trong nửa đầu của chứng minh, vì sao các điểm $x_i$ của phân hoạch cần một phủ riêng?
:::
