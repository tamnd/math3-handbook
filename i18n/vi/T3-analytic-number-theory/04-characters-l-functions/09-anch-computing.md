---
title: "Tính các hàm L bằng máy tính"
source: content/T3-analytic-number-theory/04-characters-l-functions/09-anch-computing.md
source_hash: "62174de5"
translator: agent
reviewed_by: ""
---

## Bảng các đặc trưng

::: algorithm alg:anch-character-table (Mọi đặc trưng modulo q)
**Đầu vào:** một số nguyên $q \ge 1$.

1. Với mỗi lũy thừa $P = p^k$ của một số nguyên tố lẻ $p$ trong phân tích của $q$, tìm một căn nguyên thủy $g$ modulo $P$ và lưu chỉ số của mỗi phần tử khả nghịch $g^j$. Với $P = 4$ dùng $g = 3$, và bỏ qua $P = 2$. Với $P = 2^k$ mà $k \ge 3$, lưu hai số $i$ và $j$ với $n \equiv (-1)^i 5^j$.
2. Gọi $m$ là bội chung nhỏ nhất của $m_1, \dots, m_r$, trong đó $m_i$ là số các giá trị của chỉ số thứ $i$.
3. Với mỗi vectơ $(j_1, \dots, j_r)$ có $0 \le j_i < m_i$ và mỗi $n$ nguyên tố cùng nhau với $q$, lưu $h(n) = \sum_i j_i \operatorname{ind}_i(n) \frac{m}{m_i}$ modulo $m$.

**Đầu ra:** $\varphi(q)$ bảng với $\chi(n) = e(\frac{h(n)}{m})$, theo @eq:anch-index-form.
:::

Chương trình giữ các số nguyên $h(n)$, nên các tích và các dẫn tử không cần làm tròn. Trong đoạn mã, `Axes(q)` trả về một mục cho mỗi chỉ số, với bảng `Ind` modulo lũy thừa nguyên tố `P`, và $-1$ đánh dấu các $n$ không nguyên tố cùng nhau với $P$.

```go file=examples/T3/characters/characters.go region=all
axes := Axes(q)
m := 1
for _, a := range axes {
    m = m / GCD(m, a.Order) * a.Order
}
roots := make([]complex128, m)
for k := range roots {
    roots[k] = E(k, m)
}
var list []*Character
for i := 0; i < Phi(q); i++ {
    c := &Character{Modulus: q, Exponent: m, Index: make([]int, len(axes)), phase: make([]int, q), roots: roots}
    for r, rest := 0, i; r < len(axes); r++ {
        c.Index[r], rest = rest%axes[r].Order, rest/axes[r].Order
    }
    for n := range c.phase {
        for r, a := range axes {
            if a.Ind[n%a.P] < 0 {
                c.phase[n] = -1
                break
            }
            c.phase[n] = (c.phase[n] + c.Index[r]*a.Ind[n%a.P]*(m/a.Order)) % m
        }
    }
    list = append(list, c)
}
return list
```

Để tìm dẫn tử, thử các ước $d$ của $q$ theo thứ tự tăng dần cho tới khi $\chi(n) = 1$ với mọi phần tử khả nghịch $n \equiv 1$ modulo $d$ (@lem:anch-induced).

## Các giá trị

::: algorithm alg:anch-l-value (Một giá trị của một hàm L cùng với một cận)
**Đầu vào:** một đặc trưng $\chi \neq \chi_0$ modulo $q$, một số phức $s$, và các số nguyên $N \ge 0$ và $K \ge 0$ với $\sigma > -2K - 1$.

1. Với mỗi $a$ mà $1 \le a \le q$ và $\gcd(a, q) = 1$, tính tổng trong @eq:anch-hurwitz-em cho $\zeta(s, \frac aq)$ và cận của sai số. Dùng $\frac{x^{1 - s} - 1}{s - 1}$ thay cho $\frac{x^{1 - s}}{s - 1}$.
2. Cộng các tổng này với các trọng số $\chi(a)$, và cộng các cận.
3. Nhân hai kết quả lần lượt với $q^{-s}$ và với $q^{-\sigma}$.

**Đầu ra:** $L(s, \chi)$ và một cận cho sai số, không kể sai số làm tròn.
:::

Bước 1 trừ $\frac{1}{s - 1}$ khỏi mỗi hàm zeta Hurwitz. Việc này không làm thay đổi kết quả, vì $\sum_a \chi(a) = 0$. Số hạng mới có giới hạn $-\log x$ tại $s = 1$.

```go file=examples/T3/characters/lfunc.go region=lvalue
q := c.Modulus
for a := 1; a <= q; a++ {
    if c.Phase(a) >= 0 {
        v, b := Hurwitz(s, float64(a)/float64(q), N, K)
        value += c.At(a) * v
        bound += b
    }
}
p := zeta.Power(float64(q), s)
return p * value, cmplx.Abs(p) * bound
```

Với $L(1, \chi_{-4}) = \frac\pi4 = 0.785398163397\ldots$ và $N = K = 5$, chương trình cho $0.785398163404$ với cận $1.6 \cdot 10^{-11}$. Chi phí là khoảng $\varphi(q) (N + K)$ bước, và $N$ phải lớn hơn $\frac{|t|}{2}$ một chút, như trong Mục 2.9.

## Các không điểm

Trên đường tới hạn, @eq:anch-xi-reflection có dạng $\xi(\frac12 + it, \chi) = W(\chi) \, \overline{\xi(\frac12 + it, \chi)}$. Chọn $w$ với $w^2 = W(\chi)$. Khi đó $w^{-1} \xi(\frac12 + it, \chi)$ là số thực. Chia cho giá trị tuyệt đối của thừa số đứng trước $L$ trong @eq:anch-xi:
$$ Z(t, \chi) = \frac{w^{-1} \, \xi(\frac12 + it, \chi)}{\big| (\frac q\pi)^{(s + a)/2} \, \Gamma(\frac{s + a}{2}) \big|} , \quad s = \tfrac12 + it , \qquad |Z(t, \chi)| = |L(\tfrac12 + it, \chi)| . $$ {#eq:anch-hardy}
Hàm thực này được xác định sai khác một dấu, và mỗi lần nó đổi dấu cho một không điểm của $L(s, \chi)$ trên đường tới hạn. Trong chương trình, `logFactor` là lôgarit của thừa số đó.

```go file=examples/T3/characters/lfunc.go region=hardy
w := cmplx.Sqrt(RootNumber(c))
return func(t float64) float64 {
    s := complex(0.5, t)
    f := cmplx.Exp(complex(0, imag(logFactor(s, c)))) // the factor of ξ(s, χ), without its absolute value
    return real(f * L(s, c) / w)
}
```

| $D$ | $L(1, \chi_D)$ | $L(\frac12, \chi_D)$ | các không điểm đầu tiên $\frac12 + i\gamma$ với $\gamma > 0$ |
|---|---|---|---|
| $-3$ | $0.604600$ | $0.480868$ | $8.039737$, $11.249206$ |
| $-4$ | $0.785398$ | $0.667691$ | $6.020949$, $10.243770$ |
| $5$ | $0.430409$ | $0.231751$ | $6.648453$, $9.831444$ |
| $-163$ | $0.246069$ | $0.068532$ | $0.202901$, $2.368534$, $4.055069$ |

Với $D = -163$, không điểm đầu tiên ở gần $0$ (@fig:anch-real-line), và khi tìm kiếm ta có thể bỏ sót nó. Với các bước có độ dài $\frac12$ bắt đầu từ $t = -\frac14$, các không điểm $\pm 0.202901$ nằm trong cùng một bước, và $Z$ có cùng dấu ở hai đầu. Vì thế nên bắt đầu tại $t = 0$.

::: figure fig:anch-real-line {fig=t3-anch-real-line width=0.85}
$L(\sigma, \chi_D)$ với $0 \le \sigma \le 2$ và $D = -4$ (nét liền), $-3$ (nét đứt), $5$ (chấm chấm) và $-163$ (gạch chấm). Các chấm là các giá trị tại $\sigma = 1$. Không đường cong nào chạm tới $0$ khi $\sigma > 0$, nhưng đường cuối cùng luôn ở dưới $0.25$ từ $\frac12$ tới $1$.
:::

Theo @thm:argp-argument-principle, số các không điểm của $\xi(s, \chi)$ trong một hình chữ nhật là số vòng mà $\xi(s, \chi)$ quay quanh $0$ khi $s$ chạy trên biên. Với $\chi_{-4}$ và hình chữ nhật $-\frac12 \le \sigma \le \frac32$, $0 \le t \le 30$, chương trình đếm được $10$ vòng, và $Z$ đổi dấu $10$ lần với $0 < t < 30$. Vậy mọi không điểm tới chiều cao $30$ đều nằm trên đường tới hạn và là đơn. Đây không phải là một chứng minh, vì ta không có cận cho các sai số làm tròn. Mục 7.3 có một công thức cho số các không điểm.

::: check chk:anch-computing
1. @alg:anch-l-value cần khoảng bao nhiêu bước cho $L(\frac12 + 100i, \chi)$ với $q = 100$?
2. Với $\chi$ phức, vì sao khi tìm các không điểm ta phải dùng cả $t$ âm?
:::
