---
title: "Phương pháp hợp thành và ziggurat"
source: content/C13-monte-carlo-methods/02-generating-random-variables/06-rvgn-ziggurat.md
source_hash: "5becfa21"
translator: agent
reviewed_by: ""
---

Marsaglia và Tsang xây dựng một hàm bao sát cho một mật độ giảm từ nhiều hình chữ nhật mỏng có diện tích bằng nhau [@marsaglia2000]. Chồng hình chữ nhật này trông giống một ngôi đền bậc thang, một ziggurat. Một vòng chọn một hình chữ nhật và một điểm trong đó, và trong phần lớn các vòng, một phép so sánh là đủ để chấp nhận điểm đó.

## Phương pháp hợp thành

::: proposition prop:rvgn-composition (Phương pháp hợp thành) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $g_1, \dots, g_K$ là các mật độ trên $\mathbb{R}^d$, và cho $w_1, \dots, w_K \ge 0$ với $w_1 + \dots + w_K = 1$. Lấy $I$ với $\mathbb{P}(I = i) = w_i$, rồi lấy $Y$ có mật độ $g_I$ khi biết $I$. Khi đó $Y$ có mật độ $g = \sum_i w_i g_i$. Đặc biệt, nếu $A_1, \dots, A_K$ là các tập rời nhau có thể tích hữu hạn dương và $w_i = \lambda(A_i) / \lambda(A)$ với $A = A_1 \cup \dots \cup A_K$, thì một điểm đều của $A_I$ là một điểm đều của $A$.
:::

::: proof
Với một tập Borel $B$, $\mathbb{P}(Y \in B) = \sum_i \mathbb{P}(I = i) \, \mathbb{P}(Y \in B \mid I = i) = \sum_i w_i \int_B g_i = \int_B g$. Với khẳng định thứ hai, $\sum_i \frac{\lambda(A_i)}{\lambda(A)} \cdot \frac{\mathbf{1}_{A_i}}{\lambda(A_i)} = \frac{\mathbf{1}_A}{\lambda(A)}$. Khẳng định vẫn đúng khi các tập giao nhau trên một tập có thể tích không.
:::

Đây là **phương pháp hợp thành**. Nó biến một mật độ khó thành một lựa chọn giữa các mật độ dễ.

## Ziggurat

Cho $f : [0, \infty) \to (0, \infty)$ liên tục, giảm ngặt và khả tích. Cho $N \ge 2$, và cho $0 = x_0 < x_1 < \dots < x_{N-1} = r$ và $v > 0$ thỏa mãn

$$ x_i \big( f(x_{i-1}) - f(x_i) \big) = v \quad (1 \le i \le N - 1) , \qquad r f(r) + \int_r^\infty f(x) \, dx = v . $$ {#eq:rvgn-ziggurat-layers}

Vậy lớp $L_i = [0, x_i] \times [f(x_i), f(x_{i-1})]$ với $i \ge 1$ có diện tích $v$. Đáy $L_0$ là hình chữ nhật $[0, r] \times [0, f(r)]$ cùng với đuôi $T = \{ (x, y) : x > r, \ 0 \le y \le f(x) \}$, cũng có diện tích $v$. **Phương pháp ziggurat** chạy các vòng gồm bốn bước, với các biến đều mới $U$ và $U'$.

1. Lấy $I$ đều trên $\{0, 1, \dots, N - 1\}$.
2. Nếu $I \ge 1$, đặt $X = U x_I$. Nếu $X < x_{I-1}$, trả về $X$. Trong trường hợp ngược lại, đặt $Y = f(x_I) + U' (f(x_{I-1}) - f(x_I))$, và trả về $X$ nếu $Y < f(X)$.
3. Nếu $I = 0$, đặt $X = U v / f(r)$. Nếu $X < r$, trả về $X$. Trong trường hợp ngược lại, trả về một mẫu của mật độ $f / \int_r^\infty f$ trên $(r, \infty)$.
4. Nếu chưa có gì được trả về, bắt đầu một vòng mới.

::: theorem thm:rvgn-ziggurat (Ziggurat là chính xác) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Với điều kiện @eq:rvgn-ziggurat-layers, phương pháp ziggurat trả về $X$ có mật độ $f / \int_0^\infty f$ trên $[0, \infty)$. Số vòng có phân phối hình học với kỳ vọng $M = N v / \int_0^\infty f$.
:::

::: proof
Kế hoạch: một vòng lấy một điểm $P$ đều trên hợp $Z$ của các lớp. Nó trả về $X$ khi và chỉ khi $P$ nằm dưới đồ thị của $f$. Vậy vòng này là một vòng của một bộ lấy mẫu loại bỏ. Khi đó @thm:rejection-correct cho phân phối và chi phí.

Bước 1. Cho một vòng lấy $Y$ cả khi bước 2 hoặc bước 3 không cần đến nó. Khi $I \ge 1$, lấy $Y$ như trong bước 2 cả khi $X < x_{I-1}$. Khi $I = 0$ và $X < r$, lấy $Y$ đều trên $[0, f(r)]$. Ở đuôi, cho $X$ là mẫu đuôi được trả về, và lấy $Y$ đều trên $[0, f(X)]$. Đặt $P = (X, Y)$. Khi biết $I = i \ge 1$, $P$ đều trên $L_i$. Khi biết $I = 0$, biến cố $X < r$ có xác suất $r f(r) / v$, và khi đó $P$ đều trên hình chữ nhật. Đuôi có xác suất $\int_r^\infty f / v$, và ở đó $P$ có mật độ $1 / \int_r^\infty f$ trên $T$. Theo @prop:rvgn-composition, $P$ đều trên $L_0$. Các lớp có diện tích bằng nhau và chỉ giao nhau trên các đoạn thẳng, nên lại theo @prop:rvgn-composition, $P$ đều trên $Z$, là tập có diện tích $N v$.

Bước 2. Đặt $A_f = \{ (x, y) : x \ge 0, \ 0 \le y \le f(x) \}$. Nếu $I \ge 1$ và $X < x_{I-1}$, thì $Y \le f(x_{I-1}) < f(X)$. Nếu $I = 0$ và $X < r$, thì $Y \le f(r) < f(X)$. Ở đuôi, $P \in A_f$. Vậy trong mọi trường hợp, vòng trả về $X$ khi và chỉ khi $P \in A_f$, sai khác biến cố $Y = f(X)$ có xác suất không.

Bước 3. Với $x_{j-1} < x \le x_j$, lát cắt đứng của $Z$ tại $x$ là khoảng $[0, f(x_{j-1})]$, và với $x > r$, nó là $[0, f(x)]$. Gọi độ dài của nó là $H(x)$. Khi đó $f \le H$. Theo định lý Tonelli, $X$ có mật độ $g = H / (N v)$, và khi biết $X$, độ cao $Y$ đều trên $[0, H(X)]$. Vậy $V = Y / H(X)$ đều trên $[0, 1]$ và độc lập với $X$. Với $\bar f = f / \int f$, ta có $\bar f \le M g$, và
$$ P \in A_f \iff V H(X) \le f(X) \iff V M g(X) \le \bar f(X) . $$
Đây là phép kiểm tra của @def:rejection-sampler cho mật độ đề xuất $g$. Các vòng dùng các lần lấy mẫu mới, nên chúng độc lập, và @thm:rejection-correct cho mật độ $\bar f$ và số vòng có phân phối hình học với kỳ vọng $M$.
:::

Với phân phối chuẩn, $f(x) = e^{-x^2/2}$ cho phân phối nửa chuẩn, và một dấu ngẫu nhiên cho $\mathcal{N}(0, 1)$. Đuôi cần một bộ lấy mẫu chính xác. Phương pháp năm 1964 của Marsaglia, như được trình bày trong [@marsaglia2000], lấy $E, E' \sim \operatorname{Exp}(1)$ độc lập và đặt $t = E / r$. Nó trả về $r + t$ khi $2 E' \ge t^2$, và trong trường hợp ngược lại thì bắt đầu lại. Đây là phép loại bỏ từ mật độ $r e^{-r t}$ cho mật độ tỉ lệ với $e^{-(r + t)^2/2} = e^{-r^2/2} e^{-r t} e^{-t^2/2}$, với phép kiểm tra $e^{-E'} \le e^{-t^2/2}$.

Để xây dựng bảng, cố định $r$, tính $v$ từ phương trình thứ hai của @eq:rvgn-ziggurat-layers, và giải các phương trình thứ nhất theo chiều đi xuống để được $x_{N-2}, \dots, x_1$. Giá trị $f(x_1) + v / x_1$ phải bằng $f(0) = 1$. Mã nguồn của chúng tôi tìm $r$ bằng phương pháp chia đôi theo điều kiện này.

::: example ex:rvgn-ziggurat-8 (Tám lớp)
Với $N = 8$, chương trình tìm được $r = 2.338371698247253$ và $v = 0.1761736401187775$, với các đầu mút phải sau.

| $i$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x_i$ | $0$ | $0.738369$ | $1.027386$ | $1.262970$ | $1.485359$ | $1.716508$ | $1.981905$ | $2.338372$ |
| $f(x_i)$ | $1$ | $0.761402$ | $0.589924$ | $0.450433$ | $0.331826$ | $0.229191$ | $0.140300$ | $0.064960$ |

Kiểm tra lớp trên cùng bằng tay: $x_1 (1 - f(x_1)) = 0.738369 \cdot 0.238598 = 0.17617 = v$. Diện tích dưới $f$ là $\int_0^\infty e^{-x^2/2} \, dx = 1.2533141373$, nên $M = 8 v / 1.2533 = 1.1245$, và một vòng chấp nhận với xác suất $0.889261$. Một vòng chấp nhận ngay, nhờ hàm kẹp hoặc trong hình chữ nhật của đáy, với xác suất $0.727954$. @fig:rvgn-ziggurat vẽ các lớp này.
:::

::: figure fig:rvgn-ziggurat {fig=c13-rvgn-ziggurat width=0.8}
Ziggurat với $N = 8$ lớp cho $f(x) = e^{-x^2/2}$. Mỗi lớp và đáy có diện tích $v = 0.17617$. Phần màu nhạt của một lớp nằm bên trái $x_{i-1}$ và dưới đường cong, nên một điểm ở đó được chấp nhận ngay. Đáy là hình chữ nhật $[0, r] \times [0, f(r)]$ cùng với đuôi nằm sau $r = 2.3384$.
:::

Marsaglia và Tsang dùng $N = 128$ cho phân phối chuẩn. Mã nguồn của chúng tôi cho $r = 3.442619855896652$ và $v = 0.009912563035336455$. Bài báo của họ in $r = 3.442619855899$ và $v = 9.91256303526217 \cdot 10^{-3}$, là các giá trị khớp với giá trị của chúng tôi trong phạm vi $3 \cdot 10^{-12}$ và $10^{-13}$. Bài báo cho hiệu suất $98.78\%$, và chúng tôi tìm được $1/M = 0.987789$. Một vòng chấp nhận ngay với xác suất $0.972440$. Tệp kiểm thử kiểm tra các giá trị này.

```go file=examples/C13/rng/ziggurat.go region=sample
// HalfNormal samples the density proportional to exp(-x^2/2) on [0, inf).
func (z *Ziggurat) HalfNormal(s Source) float64 {
    for {
        i := int(Below(s, uint64(z.N)))
        if i == 0 { // the base: a rectangle and the tail, area v
            x := z.V * Uniform(s) / z.F[z.N-1]
            if x < z.R {
                return x
            }
            return z.R + NormalTail(s, z.R)
        }
        x := Uniform(s) * z.X[i]
        if x < z.X[i-1] { // under the curve for sure
            return x
        }
        y := z.F[i] + Uniform(s)*(z.F[i-1]-z.F[i])
        if y < gauss(x) {
            return x
        }
    }
}
```

::: check chk:rvgn-ziggurat

1. Xác suất để một vòng của ziggurat với $N = 8$ cần đến bộ lấy mẫu đuôi là bao nhiêu?
2. Tại sao $f$ phải giảm thì hàm kẹp $X < x_{I-1}$ mới dùng được?
3. Tìm bộ lấy mẫu đuôi cho $f(x) = e^{-x}$.
:::
