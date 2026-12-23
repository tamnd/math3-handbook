---
title: "Tính các chữ số và các phân phối"
source: content/N16-ergodic-theory/06-continued-fraction-digits/09-gkm-computing.md
source_hash: "029aaffe"
translator: agent
reviewed_by: ""
---

Theo @thm:gkm-lochs một số dấu phẩy động có $16$ chữ số thập phân chỉ xác định khoảng $16$ chữ số. Vậy ta tính bằng các số nguyên, và với một khoảng thay cho một điểm.

Giả sử $x$ là số vô tỉ và $\frac uv < x < \frac wz$. Khi đó $\frac zw < \frac1x < \frac vu$. Vậy $a_1(x)$ ít nhất là $\lfloor \frac zw \rfloor$ và nhiều nhất là $\lceil \frac vu \rceil - 1$. Nếu hai cận này là cùng một số $k$, thì chữ số ấy là chắc chắn, và $Gx$ nằm giữa $\frac zw - k$ và $\frac vu - k$.

::: algorithm alg:gkm-digits (Các chữ số chắc chắn)
Đầu vào: các số nguyên $0 \le a < d$. Đầu ra: mọi chữ số mà các số vô tỉ $x$ với $\frac ad < x < \frac{a+1}{d}$ có chung.

1. Đặt $(u, v) = (a, d)$ và $(w, z) = (a + 1, d)$.
2. Nếu $u = 0$, dừng lại. Cho $k = \lfloor z / w \rfloor$ và $l = \lfloor (v - 1) / u \rfloor$. Nếu $k \ne l$, dừng lại.
3. Đưa ra $k$. Thay $(u, v)$ bằng $(z - k w, w)$ và $(w, z)$ bằng $(v - k u, u)$, cả hai cùng một lúc. Quay lại bước 2.
:::

```go file=examples/N16/gauss/gauss.go region=digits
// Digits returns the digits that all irrational x with a/d < x < (a+1)/d have
// in common, for 0 <= a < d.
func Digits(a, d *big.Int) []int64 {
    one := big.NewInt(1)
    u, v := new(big.Int).Set(a), new(big.Int).Set(d) // lower end u/v
    w, z := new(big.Int).Add(a, one), new(big.Int).Set(d)
    var out []int64
    for u.Sign() > 0 {
        k := new(big.Int).Div(z, w)
        l := new(big.Int).Sub(v, one)
        if l.Div(l, u); k.Cmp(l) != 0 {
            break
        }
        out = append(out, k.Int64())
        z.Sub(z, new(big.Int).Mul(k, w)) // 1/(w/z) - k = z/w
        v.Sub(v, new(big.Int).Mul(k, u)) // 1/(u/v) - k = v/u
        u, v, w, z = z, w, v, u
    }
    return out
}
```

Với $\pi$ ta lấy $d = 10^n$ và $n$ chữ số thập phân đầu tiên sau dấu thập phân.

| số chữ số thập phân $n$ | $5$ | $10$ | $20$ | $50$ | $100$ | $1000$ |
| --- | --- | --- | --- | --- | --- | --- |
| số chữ số chắc chắn | 1 | 6 | 18 | 42 | 96 | 968 |

Với $5$ chữ số thập phân ta biết rằng $0.14159 < x < 0.14160$, và chữ số thứ hai có thể là $15$ hoặc $16$.

## Phân phối của các lần lặp

Cho $\Phi_n(t) = m \{ x : G^n x < t \}$. Vậy $\Phi_0(t) = t$, và các nghịch ảnh của $[0, t)$ cho
$$ \Phi_{n+1}(t) = \sum_{k \ge 1} \Big( \Phi_n \Big( \frac1k \Big) - \Phi_n \Big( \frac{1}{k + t} \Big) \Big) . $$ {#eq:gkm-law-step}
Ta lưu các giá trị của $\Phi_n$ trên một lưới và nội suy bằng các đa thức bậc ba. Ta cộng $K$ số hạng đầu tiên. Một tích phân thay cho tổng trên $k > K$. Đó là tích phân của $\Phi_n(\frac1s)$ trên $K + \frac12 < s < K + \frac12 + t$, khoảng $t \, \Phi_n \big( \frac{1}{K + 1/2 + t/2} \big)$.

```go file=examples/N16/gauss/gauss.go region=law
// Terms is the number of preimages that Next adds one by one.
const Terms = 200

// Next returns the values of the distribution function of Gx on an even grid
// of [0, 1], where f has the values for x on the same grid.
func Next(f []float64) []float64 {
    g := make([]float64, len(f))
    for i := range g {
        x := float64(i) / float64(len(f)-1)
        g[i] = x * at(f, 1/(Terms+0.5+x/2)) // the preimages k > Terms
        for k := 1.0; k <= Terms; k++ {
            g[i] += at(f, 1/k) - at(f, 1/(k+x))
        }
    }
    return g
}
```

Với $201$ điểm lưới cách này cho bảng của @sec:gkm-kuzmin và các sai số $7.5 \cdot 10^{-5}$, $2.3 \cdot 10^{-5}$ và $6.9 \cdot 10^{-6}$ với $n = 6, 7, 8$. Một lưới có $401$ điểm cho cùng các chữ số ấy. Cận đã chứng minh với $n = 8$ là $\theta^8 \log 2 = 0.076$.

::: check chk:gkm-computing
1. Áp dụng @alg:gkm-digits cho $a = 25$ và $d = 100$.
2. Vì sao thuật toán dùng $\lfloor (v - 1)/u \rfloor$ mà không dùng $\lfloor v/u \rfloor$?
3. Suy ra @eq:gkm-law-step từ các nghịch ảnh của $[0, t)$.
:::
