---
title: "Tính toán với một nguyên lý rời rạc"
source: content/N11-elliptic-equations/05-maximum-principles/09-emx-computing.md
source_hash: "bc48f12c"
translator: agent
reviewed_by: ""
---

## Dấu trong một ma trận

Trên máy tính, toán tử trở thành một ma trận. Mỗi hàng so sánh giá trị tại một điểm với các giá trị tại các điểm kề nó. Vậy một nguyên lý cực đại phụ thuộc vào các dấu trong hàng.

Cho $I$ là tập hữu hạn các điểm lưới bên trong và $J$ là tập hữu hạn các điểm biên. Với một hàm lưới $W \colon I \cup J \to \mathbb{R}$ đặt $(L_h W)_i = \sum_{j \in I \cup J} m_{ij} W_j$ với $i \in I$. Một *xích* từ $i \in I$ tới $J$ là một dãy $i = i_0, i_1, \dots, i_r$ với $i_0, \dots, i_{r-1} \in I$, $i_r \in J$ và $m_{i_s i_{s+1}} \ne 0$ trong mỗi bước.

::: proposition prop:emx-discrete (Nguyên lý cực đại rời rạc)
Giả sử $m_{ij} \le 0$ với $j \ne i$, $\sum_j m_{ij} \ge 0$ với mỗi $i \in I$, và có một xích từ mỗi $i \in I$ tới $J$.

1. Nếu $L_h W \le 0$ trên $I$, thì $\max_{I} W \le \max_J W_+$.
2. Với mọi $f \colon I \to \mathbb{R}$ và $g \colon J \to \mathbb{R}$ có đúng một $W$ với $L_h W = f$ trên $I$ và $W = g$ trên $J$. Nếu $f \ge 0$ và $g \ge 0$, thì $W \ge 0$.
:::

::: proof
*Phần 1.* Cho $M$ là giá trị lớn nhất của $W$ trên $I \cup J$. Nếu $M \le 0$, hoặc nếu $W = M$ tại một điểm của $J$, thì chứng minh đã xong. Nếu không, $W_i = M > 0$ với một số $i \in I$. Với $\sigma_i = \sum_j m_{ij} \ge 0$ ta có
$$ 0 \ge (L_h W)_i = \sigma_i M + \sum_{j \ne i} |m_{ij}| \, (M - W_j) \ge 0 . $$ {#eq:emx-discrete-contact}
Vậy mỗi số hạng bằng $0$, và $W_j = M$ với mọi $j$ mà $m_{ij} \ne 0$. Vậy $W = M$ tại mọi điểm của một xích xuất phát từ $i$, kể cả điểm cuối, là điểm thuộc $J$.

*Phần 2.* Nếu $f = 0$ và $g = 0$, thì phần 1 áp dụng cho $W$ và $-W$ cho ta $W = 0$. Vậy hệ tuyến tính vuông cho các giá trị trên $I$ có đúng một nghiệm với mọi dữ liệu. Nếu $f \ge 0$ và $g \ge 0$, dùng phần 1 cho $-W$.
:::

Như trong @prop:plp-five-point, khi đó một hàm so sánh trên lưới cho một cận sai số cấp $h^2$ tại mỗi điểm.

## Một dòng trôi mạnh

Với $-u'' + bu' + cu$ mà $c \ge 0$, lấy sai phân trung tâm $\frac{1}{2h} ( W_{i+1} - W_{i-1} )$ cho $u'$. Các hệ số ở hai bên đường chéo là
$$ m_{i, i-1} = -\frac{1}{h^2} \Big( 1 + \frac{b h}{2} \Big) , \qquad m_{i, i+1} = -\frac{1}{h^2} \Big( 1 - \frac{b h}{2} \Big) . $$ {#eq:emx-scheme}
Cả hai đều không dương khi và chỉ khi $|b| h \le 2$. Với $|b| h < 2$ cả hai đều âm, nên có một xích từ mỗi điểm. Với một bước lớn hơn, một trong hai hệ số dương, và @prop:emx-discrete không áp dụng được. Một sai phân một phía sửa được điều này. Với $b > 0$ lấy $\frac1h ( W_i - W_{i-1} )$, và với $b < 0$ lấy $\frac1h ( W_{i+1} - W_i )$. Đây là sai phân *ngược gió*: nó nhìn về phía mà từ đó dòng trôi đi tới. Khi đó các hệ số là $-\frac{1}{h^2} (1 + b_+ h)$ và $-\frac{1}{h^2} (1 + b_- h)$, có dấu đúng với mỗi $h$. Cái giá phải trả là một sai số cấp $h$ thay cho $h^2$.

::: algorithm alg:emx-scheme (Một lược đồ có các dấu đúng)
Đầu vào: số khoảng $n$, các hàm $b$ và $c$, và một lựa chọn. Đầu ra: ba đường chéo của ma trận cho $-u'' + bu' + cu$ trên $(0, 1)$ với $h = \frac1n$. Sai phân cho $u'$ là sai phân trung tâm ở nơi $|b| h \le 2$, và ở nơi khác nó là sai phân ngược gió nếu ta muốn vậy.
:::

```go file=examples/N11/maximum/maximum.go region=scheme
// Tri is a tridiagonal matrix. Row i holds the coefficients of W[i-1], W[i]
// and W[i+1] for the grid points i = 1, ..., n-1. W[0] and W[n] are boundary
// values.
type Tri struct{ Lo, Di, Up []float64 }

// Scheme discretizes -u_xx + b u' + c u on (0, 1) with the step h = 1/n. The
// difference for u' is centered where |b|h <= 2 or upwind is false. Elsewhere
// it is one-sided, against the drift.
func Scheme(n int, b, c func(x float64) float64, upwind bool) Tri {
    h := 1 / float64(n)
    m := Tri{make([]float64, n), make([]float64, n), make([]float64, n)}
    for i := 1; i < n; i++ {
        x := float64(i) * h
        p := b(x) * h
        lo, up := 1+p/2, 1-p/2
        if upwind && math.Abs(p) > 2 {
            lo, up = 1+math.Max(p, 0), 1+math.Max(-p, 0)
        }
        m.Lo[i], m.Up[i] = -lo/(h*h), -up/(h*h)
        m.Di[i] = (lo+up)/(h*h) + c(x)
    }
    return m
}
```

::: example ex:emx-drift (Bước lưới quyết định)
Cho $-u'' + 40 u' = 0$ trên $(0, 1)$ với $u(0) = 0$ và $u(1) = 1$. Nghiệm $u = \frac{e^{40x} - 1}{e^{40} - 1}$ gần bằng $0$, trừ trong một lớp có bề rộng $\frac{1}{40}$ ở đầu bên phải. Với sai phân trung tâm và $b h \ne 2$, hàm lưới là $W_i = \frac{r^i - 1}{r^n - 1}$ với $r = \frac{1 + bh/2}{1 - bh/2}$. Với $h = \frac1{10}$ ta có $bh = 4$ và $r = -3$. Các giá trị nhảy từ phía này sang phía kia của $0$: $W_8 = 0.1111$ và $W_9 = -0.3334$ (@fig:emx-discrete), điều này vi phạm nguyên lý cực đại. Với $h = \frac{1}{40}$ ta có $bh = 1$ và $r = 3$. Bây giờ $W$ tăng, và ở điểm cạnh đầu mút nó bằng $0.3333$, trong khi $u = e^{-1} = 0.3679$. Sai phân ngược gió với $h = \frac1{10}$ cho $W_i = \frac{5^i - 1}{5^{10} - 1}$ với $W_9 = 0.2000$ và $u = 0.0183$. Nó tăng, nhưng lớp thì quá rộng.
:::

::: figure fig:emx-discrete {fig=n11-emx-discrete width=0.95}
Nghiệm của $-u'' + 40u' = 0$ với $u(0) = 0$ và $u(1) = 1$, một đường cong trơn màu xám, và hàm lưới của sai phân trung tâm, các điểm nối bằng các đoạn thẳng, với $x \ge 0.4$. (a) $h = \frac1{10}$, nên $|b| h = 4 > 2$: dấu thay đổi từ điểm này sang điểm kề. (b) $h = \frac1{40}$, nên $|b| h = 1 < 2$: các giá trị tăng.
:::

## Phép lặp trên một lưới

Để sắp thứ tự các hàm lặp, chứng minh của @thm:emx-iteration chỉ dùng phép so sánh cho $-\Delta + K$. Vậy cùng chứng minh đó dùng được trên một lưới. Cho $\underline W \le \bar W$ là các hàm lưới thỏa mãn các bất đẳng thức của một nghiệm dưới và một nghiệm trên của $L_h W = f(W)$, trong đó $L_h$ là lược đồ cho $-u''$. Khi đó các hàm lặp xuất phát từ $\underline W$ tăng, các hàm lặp xuất phát từ $\bar W$ giảm, và cả hai hội tụ tới các nghiệm của phương trình sai phân.

::: algorithm alg:emx-monotone (Phép lặp đơn điệu)
Đầu vào: hàm $f$, một số $K$ sao cho $f(s) + Ks$ tăng giữa giá trị nhỏ nhất và giá trị lớn nhất, một hàm xuất phát $u_0$ là một nghiệm dưới hoặc một nghiệm trên, và số bước. Đầu ra: các hàm lặp của $-u_{k+1}'' + K u_{k+1} = f(u_k) + K u_k$ với các giá trị biên $0$.
:::

```go file=examples/N11/maximum/maximum.go region=monotone
// Monotone returns the iterates of -u_xx + K u = f(u_old) + K u_old on the grid
// i/n in (0, 1) with the boundary values 0. It starts from u and does the
// given number of steps.
func Monotone(f func(s float64) float64, K float64, u []float64, steps int) [][]float64 {
    n := len(u) - 1
    zero := func(float64) float64 { return 0 }
    m := Scheme(n, zero, func(float64) float64 { return K }, true)
    out := [][]float64{u}
    for range steps {
        g := make([]float64, n)
        for i := 1; i < n; i++ {
            g[i] = f(u[i]) + K*u[i]
        }
        u = m.Solve(g, 0, 0)
        out = append(out, u)
    }
    return out
}
```

::: example ex:emx-grid (Cá trên 200 khoảng)
Với $-u'' = 20 u (1 - u)$, $K = 20$ và $h = \frac{1}{200}$, chương trình cho các giá trị sau ở chính giữa.

| $k$ | 0 | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- | --- |
| từ $0.1 \sin \pi x$ | 0.1000 | 0.1279 | 0.1618 | 0.2464 | 0.4369 |
| từ $1$ | 1.0000 | 0.7886 | 0.7096 | 0.6367 | 0.5975 |

Giới hạn nằm giữa hai giá trị của mỗi cột. Vậy sau $k$ bước ta biết một khoảng chứa nghiệm của phương trình sai phân. Từ phía trên, mỗi bước nhân sai số với khoảng $0.67$, và một sai số $10^{-6}$ cần $31$ bước. Một $K$ lớn hơn là được phép, nhưng nó làm cho mỗi bước nhỏ hơn: với $K = 80$ số bước là $107$.
:::

Với $-u'' - \mu u$ trên $(0, 1)$, trị riêng nhỏ nhất của lược đồ cho $-u''$ là $\frac{4}{h^2} \sin^2 \frac{\pi h}{2}$, với vectơ riêng $\sin (\pi i h)$. Lược đồ biến dữ liệu dương thành các hàm lưới dương khi và chỉ khi $\mu$ nhỏ hơn số này. Với $h = \frac{1}{200}$ nó là $9.8694$, còn trong @ex:emx-threshold nó là $\pi^2 = 9.8696$.

::: check chk:emx-computing
1. Hãy viết lược đồ cho $-u''$ trên $(0, 1)$ với $h = \frac14$ thành một ma trận có ba hàng và năm cột. Hãy kiểm tra các giả thiết của @prop:emx-discrete.
2. Cho $b = 100$. Lược đồ trung tâm cần bao nhiêu khoảng để có các dấu đúng? Khi đó nghiệm có chính xác ở gần lớp mỏng đó không?
3. Trong mặt phẳng, lược đồ năm điểm có giá trị $\frac{4}{h^2}$ trên đường chéo và $-\frac{1}{h^2}$ cho mỗi điểm kề. Với một hình vuông, có thể bỏ những điểm nào khỏi $J$?
:::
