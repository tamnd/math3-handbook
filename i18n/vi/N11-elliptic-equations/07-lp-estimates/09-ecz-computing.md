---
title: "Tính toán với nhân tử"
source: content/N11-elliptic-equations/07-lp-estimates/09-ecz-computing.md
source_hash: "305b6f3e"
translator: agent
reviewed_by: ""
---

## Các hình lập phương trên một lưới

Phép dựng của @sec:ecz-cubes tự nó đã là một thuật toán. Trên máy tính, hàm có một giá trị trên mỗi ô của một lưới gồm $2^k \times 2^k$ ô, và việc cắt kết thúc ở các ô đơn lẻ.

::: algorithm alg:ecz-cubes (Các hình lập phương dừng)
Đầu vào: một hàm $f$ trên một lưới có $2^k$ ô ở mỗi cạnh, và một mức $t \ge |f|_{Q_0}$. Đầu ra: các hình lập phương dừng. Cắt hình vuông thành bốn phần. Với mỗi phần, tính trung bình của $|f|$. Nếu trung bình lớn hơn $t$, đưa phần đó vào danh sách. Nếu không, và phần đó có nhiều hơn một ô, cắt nó theo cùng cách.
:::

```go file=examples/N11/lp/lp.go region=cubes
// Cubes returns the stopping squares of f at the height t. The grid f has
// 2^k rows and columns with one value for each cell. The caller must take t
// at least as large as the mean of |f|.
func Cubes(f [][]float64, t float64) []Square {
    var out []Square
    var cut func(i, j, side int)
    cut = func(i, j, side int) {
        h := side / 2
        for _, c := range [][2]int{{i, j}, {i + h, j}, {i, j + h}, {i + h, j + h}} {
            m := mean(f, c[0], c[1], h)
            if m > t {
                out = append(out, Square{c[0], c[1], h, m}) // stop
            } else if h > 1 {
                cut(c[0], c[1], h)
            }
        }
    }
    cut(0, 0, len(f))
    return out
}

// mean returns the mean of |f| over a square of cells.
func mean(f [][]float64, i, j, side int) float64 {
    sum := 0.0
    for _, row := range f[i : i+side] {
        for _, v := range row[j : j+side] {
            sum += math.Abs(v)
        }
    }
    return sum / float64(side*side)
}
```

Mỗi ô nằm trong nhiều nhất một hình vuông của mỗi cỡ. Vậy khối lượng tính toán không vượt quá $4^k$ phép cộng cho mỗi cỡ trong $k$ cỡ. Phần tốt suy ra từ danh sách. Chương trình kiểm tra rằng các trung bình nằm giữa $t$ và $4t$, rằng phần tốt không vượt quá $4t$, và rằng không giá trị nào lớn hơn $t$ bị bỏ lại bên ngoài.

## Nhân tử

Trên hình xuyến, toán tử $T$ là phép nhân các hệ số Fourier với một thừa số. Cho $f$ tuần hoàn với chu kỳ $1$ theo $x$ và $y$ và có trung bình $0$, và cho $-\Delta u = f$. Với $k \in \mathbb{Z}^2$, $k \ne 0$, các hệ số thỏa mãn
$$ \widehat{\partial_{ij} u}(k) = -\frac{k_i k_j}{|k|^2} \, \hat f(k) . $$ {#eq:ecz-torus}
Thừa số này chỉ phụ thuộc vào hướng của $k$ (@fig:ecz-symbol). Các tần số cao và thấp được xử lý như nhau. Đây là lý do vì sao phép đổi thang không loại số mũ $p$ nào. Đây cũng là lý do vì sao phép tính ổn định: thừa số lớn nhất là $1$.

::: algorithm alg:ecz-symbol (Các đạo hàm cấp hai từ vế phải)
Đầu vào: các giá trị của $f$ trên một lưới gồm $N \times N$ điểm, và $i$, $j$. Đầu ra: các giá trị của $\partial_{ij} u$. Biến đổi $f$, nhân với các thừa số trong @eq:ecz-torus, đặt $0$ tại $k = 0$, rồi biến đổi ngược lại.
:::

```go file=examples/N11/lp/lp.go region=symbol
// Second returns the second derivative number (a, b), with a and b in {0, 1},
// of the periodic solution of -Laplace u = f on the unit square. The values
// f[i][j] belong to the points (i/n, j/n), n is a power of 2, and the mean of
// f is taken to be 0.
func Second(f [][]float64, a, b int) [][]float64 {
    n := len(f)
    z := Transform2(toComplex(f), -1)
    for i := range z {
        for j := range z[i] {
            xi := [2]float64{freq(i, n), freq(j, n)}
            if i == 0 && j == 0 || a != b && (2*i == n || 2*j == n) {
                z[i][j] = 0
                continue
            }
            m := -xi[a] * xi[b] / (xi[0]*xi[0] + xi[1]*xi[1])
            z[i][j] *= complex(m/float64(n*n), 0)
        }
    }
    return toReal(Transform2(z, 1))
}

// freq returns the frequency of the index i: 0, 1, ..., n/2, ..., -2, -1.
func freq(i, n int) float64 {
    if 2*i > n {
        i -= n
    }
    return float64(i)
}
```

Các tần số $\frac N2$ và $-\frac N2$ trùng nhau trên lưới. Thừa số với $i \ne j$ có dấu trái nhau tại hai tần số này, nên chương trình lấy $0$ ở đó. Với $f$ trơn, điều này không quan trọng, vì hệ số rất nhỏ.

::: figure fig:ecz-symbol {fig=n11-ecz-symbol width=0.95}
(a) Các thừa số trong @eq:ecz-torus trên đường tròn đơn vị theo góc: $-\cos^2\theta$ cho $\partial_{11} u$ và $-\cos\theta \sin\theta$ cho $\partial_{12} u$. (b) Sai số tương đối lớn nhất của $\partial_{12} u$ tính được với $u = \exp(\sin 2\pi x + \cos 2\pi(x + y))$ theo $N$, với @alg:ecz-symbol (nét liền) và với tỉ sai phân (nét đứt).
:::

Với một hàm trơn, sai số giảm nhanh hơn mọi lũy thừa của $N$. Với $32$ điểm theo mỗi hướng, nó đã nhỏ hơn $10^{-11}$ lần giá trị lớn nhất. Với tỉ sai phân, sai số chỉ giảm $4$ lần khi $N$ tăng gấp đôi.

## Quan sát bất đẳng thức không còn đúng

Bây giờ lấy một vế phải bị chặn nhưng không liên tục. Hàm
$$ f(x, y) = -\frac{\sin 2\pi x \, \sin 2\pi y}{\sin^2 \pi x + \sin^2 \pi y} $$ {#eq:ecz-bounded-f}
có chu kỳ $1$ và trung bình $0$. Ở gần $0$, nó gần với $-\frac{4xy}{r^2}$, tức là $-\Delta(xy \log r)$. Vậy $\partial_{12} u$ phải có dáng điệu như $\log r$.

::: example ex:ecz-grid-log (Lôgarit trên một lưới)
Bảng cho thấy đầu ra của @alg:ecz-symbol. Ba cột cuối là các thương $\lVert \partial_{12} u \rVert_p / \lVert f \rVert_p$ trên hình vuông đơn vị.

| $N$ | $\max \lvert f \rvert$ | $\max \lvert \partial_{12} u \rvert$ | $p = 2$ | $p = 4$ | $p = 16$ |
| --- | --- | --- | --- | --- | --- |
| $64$ | $1.9952$ | $3.3448$ | $0.4746$ | $0.6448$ | $1.3470$ |
| $128$ | $1.9988$ | $4.0383$ | $0.4745$ | $0.6530$ | $1.4999$ |
| $256$ | $1.9997$ | $4.7315$ | $0.4745$ | $0.6561$ | $1.6223$ |
| $512$ | $1.9999$ | $5.4247$ | $0.4745$ | $0.6572$ | $1.7198$ |
| $1024$ | $2.0000$ | $6.1179$ | $0.4745$ | $0.6576$ | $1.7964$ |

Giá trị lớn nhất tăng thêm $0.693 = \log 2$ ở mỗi hàng. Đây là lôgarit, nhìn ở khoảng cách $\frac1N$ từ điểm kỳ dị của nó. Với $p = 2$ và $p = 4$, các thương ổn định ngay, còn với $p = 16$ thì chậm. Với $p = 2$, thương nhỏ hơn $\frac12$, đúng như lý thuyết đòi hỏi (@exr:ecz-symbol).
:::

Một hàm cho ta một cận dưới của hằng số trong @thm:ecz-inequality. Các hàm tốt hơn cho ta các cận tốt hơn. Các hàm $u = xy \, r^{-\beta}$ có các đạo hàm cấp hai thuần nhất bậc $-\beta$. Khi $\beta \to \frac2p$ từ phía dưới, với một hàm cắt, các tích phân của $|\partial_{12} u|^p$ và $|\Delta u|^p$ ở gần $0$ tiến tới vô cực. Vậy trong giới hạn chỉ có góc là đáng kể, và
$$ \lVert T_{12} \rVert_p \ge \frac{ \big\lVert 1 - \beta + \frac14 \beta (\beta + 2) \sin^2 2\theta \big\rVert_p }{ \frac12 \beta (4 - \beta) \, \lVert \sin 2\theta \rVert_p } , \qquad \beta = \frac2p , $$ {#eq:ecz-power-bound}
với các chuẩn trong $L^p$ của đường tròn (@exr:ecz-power-bound). Người ta biết chuẩn chính xác: nó là $\frac12 (p - 1)$ với $p \ge 2$ và $\frac12 (p' - 1)$ với $p \le 2$ [@geiss2010]. Chúng tôi phát biểu kết quả này mà không chứng minh.

| $p$ | $2$ | $3$ | $4$ | $8$ | $16$ | $64$ |
| --- | --- | --- | --- | --- | --- | --- |
| cận @eq:ecz-power-bound | $0.433$ | $0.715$ | $0.997$ | $2.084$ | $4.172$ | $16.345$ |
| chuẩn của $T_{12}$ | $0.5$ | $1$ | $1.5$ | $3.5$ | $7.5$ | $31.5$ |

Khi $p$ lớn, các hàm đơn giản này đạt khoảng một nửa của chuẩn. Chúng cho thấy rằng độ tăng theo $p$ là tuyến tính. Khi $p$ nhỏ hơn khoảng $1.9$, các lũy thừa của $r$ tốt hơn (@exr:ecz-power-bound).

## Liên kết: N13 {#sec:ecz-n13-link link=N13}

N13 lấy ba tính chất được liệt kê sau @thm:ecz-weak-bound làm định nghĩa và nghiên cứu mọi toán tử như vậy cùng một lúc, với những nhân không nhất thiết chỉ phụ thuộc vào $x - y$. Ở đó, phép tách của @lem:ecz-stopping-cubes có dạng tổng quát của nó, và các hàm của @lem:ecz-exponential trở thành một không gian, là đối ngẫu của một không gian các hàm khả tích có sự triệt tiêu. Khi đó các đầu mút còn thiếu của @thm:ecz-inequality cũng là các định lý.

::: check chk:ecz-computing
1. Hãy tính phần tốt của hàm trên một lưới gồm $4$ ô với các giá trị $0, 1, 2, 9$ ở mức $t = 4$.
2. Vì sao trung bình của $f$ phải bằng $0$ trên hình xuyến?
3. Thừa số cho $\partial_{11} u$ nằm giữa $-1$ và $0$. Điều này nói gì về $\int f \, \partial_{11} u \, dx$?
4. Dựa vào bảng của @ex:ecz-grid-log, hãy dự đoán $\max |\partial_{12} u|$ với $N = 4096$.
:::
