---
title: "Tính toán với các dàn phẳng"
source: content/G12-lie-groups/12-lattices/09-mahl-computing.md
source_hash: "34663f6a"
translator: agent
reviewed_by: ""
---

Mục này biến hai kết quả của chương thành chương trình: việc rút gọn một cơ sở, và việc chọn một dàn ngẫu nhiên. Với $n = 2$, việc rút gọn dễ thực hiện. Nó trông giống thuật toán Euclid, với các vectơ thay cho các số.

::: algorithm alg:mahl-reduce (Phép rút gọn Lagrange)
**Đầu vào:** một cơ sở $v, w$ của một dàn trong mặt phẳng. **Đầu ra:** một cơ sở $v, w$ với $|v| \le |w|$ và $|\langle v, w \rangle| \le \frac12|v|^2$.

1. Nếu $|w| < |v|$, hoán đổi $v$ và $w$.
2. Cho $m$ là một số nguyên gần $\langle v, w \rangle/|v|^2$ nhất, và cho $u = w - mv$.
3. Nếu $|u| \ge |w|$, dừng lại. Nếu không, thay $w$ bằng $u$ và quay lại bước 1.
:::

Thuật toán dừng, vì mỗi vòng mới làm cho số $|v|^2 + |w|^2$ nhỏ hơn, và một dàn chỉ có hữu hạn vectơ với độ dài bị chặn. Khi kết thúc, $m = 0$ là một cách chọn được trong bước 2, nên đầu ra đúng như đã hứa. Khi đó vectơ thứ nhất là một vectơ ngắn nhất, theo phép tính trong @eq:mahl-form-bound.

::: example ex:mahl-reduce (Hai phép rút gọn)
Cho $v = (7, 1)$ và $w = (5, 1)$, nên đối thể tích là $2$. Hoán đổi chúng và trừ một lần: cơ sở là $(5, 1)$, $(2, 0)$. Hoán đổi lần nữa. Bây giờ $\langle v, w \rangle/|v|^2 = \frac{10}{4}$, và cả $2$ lẫn $3$ đều là số nguyên gần nhất. Với $m = 2$, cơ sở là $(2, 0)$, $(1, 1)$. Sau một lần hoán đổi nữa, ta lấy $(2, 0)$ trừ đi $(1, 1)$. Kết quả là
$$ v = (1, 1) , \qquad w = (1, -1) . $$ {#eq:mahl-reduced}
Hai vectơ này trực giao. Vậy đây là một dàn vuông có đối thể tích $2$, và hình dạng của nó là $\tau = i$.
:::

Vòng lặp viết bằng Go theo sát thuật toán từng dòng một. Nó cũng dừng khi có hai lựa chọn ngang nhau, lúc $|u| = |w|$.

```go file=examples/G12/lattices/reduce.go region=reduce
func Reduce(v, w Vec) (Vec, Vec) {
    for {
        if Dot(w, w) < Dot(v, v) {
            v, w = w, v
        }
        m := math.Round(Dot(v, w) / Dot(v, v))
        if m == 0 {
            return v, w
        }
        u := Vec{w[0] - m*v[0], w[1] - m*v[1]}
        if Dot(u, u) >= Dot(w, w) { // a tie, |<v, w>| = <v, v>/2
            return v, w
        }
        w = u
    }
}
```

Bây giờ ta chọn một dàn ngẫu nhiên. Theo Mục 12.3, hình dạng có mật độ $\frac3\pi \, dx \, dy/y^2$ trên $\mathcal{F}$, và hướng có phân phối đều. Trước hết ta chọn $x$ rồi chọn $y$. Phép tính @eq:mahl-area cho thấy $x$ có mật độ $\frac3\pi(1 - x^2)^{-1/2}$. Vậy $x = \sin s$ với $s$ có phân phối đều trên $[-\frac\pi6, \frac\pi6]$. Với $x$ cố định, xác suất để $y$ lớn hơn $c \ge \sqrt{1 - x^2}$ là $\sqrt{1 - x^2}/c$. Vậy $\sqrt{1 - x^2}/y$ có phân phối đều trên $(0, 1]$.

::: algorithm alg:mahl-sample (Một dàn ngẫu nhiên của mặt phẳng)
**Đầu vào:** các số ngẫu nhiên độc lập có phân phối đều. **Đầu ra:** một cơ sở rút gọn của một dàn ngẫu nhiên với phân phối $\lambda_1$ trên $X_2$.

1. Chọn $s$ trong $[-\frac\pi6, \frac\pi6]$ và $u$ trong $(0, 1]$. Cho $x = \sin s$ và $y = \sqrt{1 - x^2}/u$.
2. Chọn $\theta$ trong $[0, 2\pi)$, và cho $v = y^{-1/2}(\cos\theta, \sin\theta)$.
3. Cho $w = (x + iy)v$, là tích của hai số phức. Trả về $v, w$.
:::

```go file=examples/G12/lattices/sample.go region=random
func Random(r *rand.Rand) (Vec, Vec) {
    x := math.Sin((r.Float64() - 0.5) * math.Pi / 3)
    y := math.Sqrt(1-x*x) / (1 - r.Float64())
    sin, cos := math.Sincos(2 * math.Pi * r.Float64())
    a := 1 / math.Sqrt(y)
    return Vec{a * cos, a * sin}, Vec{a * (x*cos - y*sin), a * (x*sin + y*cos)}
}
```

Các phép kiểm thử của gói so sánh một mẫu $100000$ dàn với các định lý của Mục 12.6. Số trung bình các điểm nguyên thủy trong một hình tròn có diện tích $5$ và trong một nửa hình tròn có diện tích $5$ phải gần $30/\pi^2 = 3.0396$. Tỉ lệ các dàn có $\ell < \frac12$ phải gần $0.2387$. Trong mọi trường hợp, độ lệch phải nhỏ hơn bốn lần sai số chuẩn.

Nhiệm vụ thứ ba là đi theo một quỹ đạo của $g_t$. Với mỗi $t$, ta rút gọn cơ sở $g_t(1, 0)$, $g_t(\alpha, 1)$ và lấy độ dài của vectơ thứ nhất. Đây là cách @fig:mahl-dani được tạo ra. Cơ sở $e^t(1, 0)$, $(e^t\alpha, e^{-t})$ có các vectơ dài và gần song song khi $t$ lớn, và khi đó phép trừ làm mất chữ số. Sai số làm tròn của $e^t\alpha$ được nhân với một hệ số có cỡ khoảng $e^t$. Vậy với $16$ chữ số thông thường và $\alpha$ gần $1$, độ dài có sai số khoảng $e^{2t} \cdot 10^{-16}$. Với $t \le 10$, số này nhỏ hơn $10^{-7}$, nhưng với $t = 14$ nó khoảng $10^{-4}$.

::: example ex:mahl-orbit-table (Quỹ đạo của $\frac27$)
Với $\alpha = \frac27$ và $t = 0, 1, 2, 3, 4$, chương trình cho các độ dài $1$, $0.8594$, $0.9473$, $0.3485$ và $0.1282$. Ba số cuối là $7e^{-2}$, $7e^{-3}$ và $7e^{-4}$. Từ $t = 2$ trở đi, vectơ $(0, 7)$ của $\Lambda_\alpha$ là vectơ ngắn nhất.
:::

::: check chk:mahl-computing
1. Rút gọn cơ sở $(4, 1)$, $(7, 2)$.
2. Trong @alg:mahl-sample, chứng minh rằng dàn thu được có $\ell(\Lambda) = y^{-1/2}$, và tìm giá trị lớn nhất mà nó có thể nhận.
3. Làm thế nào để có được một dàn ngẫu nhiên có đối thể tích $5$?
:::
