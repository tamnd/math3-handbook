---
title: "Tính toán"
source: content/G12-lie-groups/06-representations-su2/09-sutw-computing.md
source_hash: "ae725faa"
translator: agent
reviewed_by: ""
---

## Ma trận Wigner

Trong @eq:sutw-wigner-formula, các số hạng có cả hai dấu, và với $m$ lớn, chúng lớn hơn tổng rất nhiều. Với $m = 40$ và $\beta = 90^\circ$, phần tử ở giữa là $P_{20}(0) \approx 0.176$, nhưng số hạng lớn nhất trong tổng của nó là $\binom{20}{10}^2/2^{20} \approx 32553$. Vậy các chữ số bị mất. Một phép truy hồi theo bậc tránh được điều này.

::: proposition prop:sutw-recursion (Từ bậc $m - 1$ đến bậc $m$) {lean="none: phát biểu dùng các biểu diễn V_m của SU(2), mà thư viện này chưa định nghĩa"}
Với $m \ge 1$, ánh xạ tuyến tính $W \colon V_m \to V_{m-1} \otimes V_1$ với
$$ Wp_k = \sqrt{\tfrac{m-k}{m}} \; p_k \otimes p_0 + \sqrt{\tfrac km} \; p_{k-1} \otimes p_1 $$ {#eq:sutw-lift}
là một $G$-ánh xạ bảo toàn tích vô hướng. Vậy $D^m(g) = W^*\big( D^{m-1}(g) \otimes g \big)W$.
:::

::: proof
Theo @eq:sutw-basis, $W$ là ánh xạ $p \mapsto \frac{1}{\sqrt m}\big( w_1\frac{\partial p}{\partial z_1} + w_2\frac{\partial p}{\partial z_2} \big)$ từ các đa thức theo $z$ vào các đa thức theo $z$ và $w$. Đây là đạo hàm của $p$ theo hướng $w$, nên $W$ giao hoán với phép thế $g^{-1}z$ và $g^{-1}w$. Các vectơ $Wp_k$ trực chuẩn, vì bình phương của hai hệ số có tổng $1$. Vậy $W^*W = 1$, và $W^*(D^{m-1}(g) \otimes g)W = W^*WD^m(g) = D^m(g)$.
:::

::: algorithm alg:sutw-wigner-d (Ma trận Wigner bằng truy hồi)
Đầu vào: $m \ge 0$ và $g$ với các phần tử $a$, $b$ như trong @eq:sutw-element. Đầu ra: $D^m(g)$.

1. Cho $D$ là ma trận $(1)$ cỡ $1 \times 1$.
2. Với $n = 1, \dots, m$, cho $D'$ là ma trận $0$ cỡ $(n+1) \times (n+1)$. Với mỗi phần tử $D_{jk}$, đặt $x = D_{jk}/n$ và cộng
$$ \begin{aligned} & \sqrt{(n-j)(n-k)}\,ax \text{ vào } D'_{j,k} , & & \sqrt{(n-j)(k+1)}\,bx \text{ vào } D'_{j,k+1} , \\ & -\sqrt{(j+1)(n-k)}\,\bar bx \text{ vào } D'_{j+1,k} , & & \sqrt{(j+1)(k+1)}\,\bar ax \text{ vào } D'_{j+1,k+1} . \end{aligned} $$
Sau đó thay $D$ bằng $D'$.
3. Trả về $D$.
:::

```go file=examples/G12/su2/wigner.go region=wigner
func Wigner(m int, g Element) [][]complex128 {
    a, b := g.A, g.B
    d := [][]complex128{{1}}
    for n := 1; n <= m; n++ {
        e := make([][]complex128, n+1)
        for j := range e {
            e[j] = make([]complex128, n+1)
        }
        for j, row := range d {
            for k, x := range row {
                x /= complex(float64(n), 0)
                p, q := root(n-j), root(j+1)
                u, v := root(n-k), root(k+1)
                e[j][k] += p * u * a * x
                e[j][k+1] += p * v * b * x
                e[j+1][k] -= q * u * cmplx.Conj(b) * x
                e[j+1][k+1] += q * v * cmplx.Conj(a) * x
            }
        }
        d = e
    }
    return d
}
```

Số phép toán có cấp $m^3$. Các ánh xạ $W$, $W^*$ và $D^{n-1} \mapsto D^{n-1} \otimes g$ không làm tăng chuẩn. Vậy một sai số ở một bước không bị các bước sau khuếch đại. Với $m = 40$ và phép xoay góc $90^\circ$, các phần tử của $D^{\mathsf{T}}D - 1$ nhỏ hơn $10^{-14}$, còn tổng hữu hạn, với các giai thừa tính từ lôgarit của hàm gamma, có sai số lớn hơn $10^{-10}$.

## Các hệ số của một tích tensor

Ở đây $a$ và $b$ là các bậc. Cho $M = a + b - 2r$ với $0 \le r \le \min(a, b)$. Không gian con $V_M$ của $V_a \otimes V_b$ có một cơ sở trực chuẩn $q_0, \dots, q_M$ mà $E$ và $F$ di chuyển như trong @eq:sutw-ladder. Theo các trọng, chỉ các tích $p_i \otimes p_k$ với $i + k = j + r$ xuất hiện trong $q_j$. Vectơ $q_0 = \sum_i c_i \, p_i \otimes p_{r-i}$ có $Eq_0 = 0$, và theo @eq:sutw-ladder, điều này nghĩa là
$$ \sqrt{(i+1)(a-i)} \; c_{i+1} = -\sqrt{(r-i)(b-r+i+1)} \; c_i , \qquad 0 \le i < r . $$ {#eq:sutw-highest}
Vậy $q_0$ là duy nhất sai khác một hằng số nhân. Ta chọn $c_0 > 0$.

::: algorithm alg:sutw-cg-coefficient (Các hệ số bằng các ánh xạ bậc thang)
Đầu vào: $a$, $b$, $r$. Đầu ra: các hệ số của $q_0, \dots, q_M$.

1. Đặt $c_0 = 1$, tính $c_1, \dots, c_r$ từ @eq:sutw-highest, và chia cho chuẩn. Đây là $q_0$.
2. Với $j = 0, \dots, M - 1$, đặt $q_{j+1} = Fq_j/\sqrt{(j+1)(M-j)}$, ở đó $F(p_i \otimes p_k) = Fp_i \otimes p_k + p_i \otimes Fp_k$.
:::

```go file=examples/G12/su2/couple.go region=couple
func Couple(a, b, r int) [][]float64 {
    // step is the factor in F p_i = step(m, i) p_{i+1}.
    step := func(m, i int) float64 { return math.Sqrt(float64((i + 1) * (m - i))) }
    m := a + b - 2*r
    c := make([][]float64, m+1)
    for j := range c {
        c[j] = make([]float64, a+1)
    }
    c[0][0] = 1
    norm := 1.0
    for i := range r {
        c[0][i+1] = -c[0][i] * step(b, r-i-1) / step(a, i)
        norm += c[0][i+1] * c[0][i+1]
    }
    for i := range r + 1 {
        c[0][i] /= math.Sqrt(norm)
    }
    for j := range m {
        for i, x := range c[j] {
            k := j + r - i
            if k < 0 || k > b {
                continue
            }
            if i < a {
                c[j+1][i+1] += x * step(a, i) / step(m, j)
            }
            if k < b {
                c[j+1][i] += x * step(b, k) / step(m, j)
            }
        }
    }
    return c
}
```

Với $a = b = 1$, điều này cho $1$ và $\frac{1}{\sqrt2}$ như trong @ex:sutw-one-one. Với $a = 2$, $b = 1$, $r = 1$ ta được $q_0 = \sqrt{\frac23}\,p_0 \otimes p_1 - \frac{1}{\sqrt3}\,p_1 \otimes p_0$. Với $a, b \le 6$, các vectơ $q_j$ trực chuẩn với sai số nhiều nhất $10^{-14}$. Một bậc thang dài làm mất các chữ số: với $a = b = 20$, sai số vào khoảng $10^{-9}$. @exr:sutw-coefficients có một công thức đóng.

::: check chk:sutw-computing
1. Thực hiện bước 2 của @alg:sutw-wigner-d với $n = 1$. $D^1(g)$ là gì?
2. Tìm $q_0$ với $a = b = 2$ và $r = 2$.
3. Phép kiểm thử nào cho thấy một bảng các hệ số của $V_a \otimes V_b$ là đầy đủ và trực chuẩn?
:::
