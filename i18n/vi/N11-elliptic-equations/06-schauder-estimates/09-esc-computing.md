---
title: "Đo và đi"
source: content/N11-elliptic-equations/06-schauder-estimates/09-esc-computing.md
source_hash: "97a3e570"
translator: agent
reviewed_by: ""
---

## Một số mũ từ các tích phân

@thm:esc-campanato cũng là một phương pháp đo. Căn của $J(g, B_r) / |B_r|$ là căn của trung bình bình phương khoảng cách từ $g$ tới trung bình của nó. Nếu đại lượng này có dáng điệu như $r^\gamma$, thì khi giảm $r$ một nửa, nó bị chia cho $2^\gamma$, và một lôgarit cho thấy $\gamma$.

::: algorithm alg:esc-oscillation (Số mũ của một hàm tại một điểm)
Đầu vào: một hàm $g$ trên một đĩa quanh $0$ và một số nguyên $k$. Đầu ra: số mũ mà thang độ dài $r = 2^{-k}$ cho thấy. Tính dao độ với các bán kính $r$ và $r/2$ bằng quy tắc điểm giữa trong tọa độ cực. Trả về lôgarit cơ số $2$ của thương của chúng.
:::

```go file=examples/N11/schauder/schauder.go region=oscillation
// Oscillation returns the root of J(g, B_r)/|B_r| for the disc B_r around 0:
// the root of the mean square distance of g to its mean. It uses the midpoint
// rule with m rings and 4m angles.
func Oscillation(g func(x, y float64) float64, r float64, m int) float64 {
    var area, sum, square float64
    for i := 0; i < m; i++ {
        s := (float64(i) + 0.5) * r / float64(m)
        for k := 0; k < 4*m; k++ {
            t := (float64(k) + 0.5) * math.Pi / float64(2*m)
            v := g(s*math.Cos(t), s*math.Sin(t))
            area += s
            sum += s * v
            square += s * v * v
        }
    }
    mean := sum / area
    return math.Sqrt(math.Max(square/area-mean*mean, 0))
}

// Exponent returns the slope of log Oscillation against log r between the
// radii 2^-k and 2^-(k+1): the Hölder exponent that this scale shows.
func Exponent(g func(x, y float64) float64, k int) float64 {
    r := math.Pow(2, -float64(k))
    return math.Log2(Oscillation(g, r, 60) / Oscillation(g, r/2, 60))
}
```

::: example ex:esc-exponents (Hai họ, hai câu trả lời)
Với các hàm @eq:esc-gamma-family, chương trình tính $\partial_{12} u$ bằng tỉ sai phân rồi tính số mũ của nó. Với $\gamma = 0.1, 0.2, \dots, 0.9$, nó trả về $\gamma$ với sai số dưới $0.0001$. Các đạo hàm cấp hai trơn như vế phải, và không kém hơn (@fig:esc-exponent).

Với $u = xy \sqrt{-\log r}$, các con số thì khác. Bảng cho các dao độ trên $B_r$ với $r = 2^{-k}$, và các số mũ.

| $k$ | dao độ của $\Delta u$ | số mũ | dao độ của $\partial_{12} u$ | số mũ |
| --- | --- | --- | --- | --- |
| $3$ | $0.4696$ | $0.1952$ | $0.1735$ | $0.1906$ |
| $6$ | $0.3382$ | $0.1068$ | $0.1258$ | $0.1052$ |
| $12$ | $0.2419$ | $0.0564$ | $0.0904$ | $0.0559$ |
| $24$ | $0.1721$ | $0.0291$ | $0.0644$ | $0.0289$ |
| $48$ | $0.1221$ | $0.0148$ | $0.0458$ | $0.0147$ |

Cả hai số mũ tiến tới $0$, xấp xỉ như $0.7/k$. Vậy $\Delta u$ không thuộc không gian Hölder nào, và @thm:esc-interior không nói gì. Cột cuối có một thông điệp thứ hai. Dao độ của $\partial_{12} u$ tiến tới $0$, dù bản thân $\partial_{12} u$ không bị chặn: trung bình của nó trên $B_r$ tăng, và tích phân $J$ không nhìn thấy trung bình.
:::

::: figure fig:esc-exponent {fig=n11-esc-exponent width=0.9}
Các số mũ mà chương trình đo được cho $\partial_{12} u$. (a) Với họ @eq:esc-gamma-family theo $\gamma$, trên thang $r = 2^{-6}$. (b) Với $u = xy \sqrt{-\log r}$ trên các thang $r = 2^{-k}$.
:::

Chỉ một thang độ dài thì không chứng minh được gì. Trên thang $2^{-3}$, hàm thứ hai trông như một hàm có số mũ $0.19$. Một số mũ đo được chỉ có giá trị nếu nó giữ nguyên trên nhiều thang.

## Cuộc đi trên một lưới

Phương pháp liên tục có thể chạy nguyên dạng trên máy tính. Ta lấy khoảng $(0, 1)$ với giá trị biên bằng không, $L_0 u = -u''$, và
$$ L_1 u = -\big( 1 + 2 \, |x - \tfrac12|^{1/2} \big) u'' + 3x \, u' + 5u , \qquad f = \sqrt x . $$ {#eq:esc-walk}
Hệ số của $u''$ liên tục Hölder với số mũ $\frac12$ và không có đạo hàm tại $\frac12$. Trên một lưới có $n$ điểm bên trong, các sai phân trung tâm biến $L_0$ và $L_1$ thành các ma trận. Ta biết nghịch đảo của $L_0$: nó gồm các giá trị của hàm Green.

::: algorithm alg:esc-continuation (Phương pháp liên tục)
Đầu vào: $L_0$, $L_1$ và $L_0^{-1}$. Đầu ra: $L_1^{-1}$. Bắt đầu với $t = 0$. Trong khi $t < 1$, đặt $E = (L_0 - L_1) L_t^{-1}$ và chọn $d \le 1 - t$ lớn nhất có thể với $d \, \lVert E \rVert \le \frac12$. Tính $L_{t+d}^{-1}$ bằng @eq:esc-walk-series, và lấy $t + d$ làm $t$ mới.
:::

Nghịch đảo sau một bước là một chuỗi theo nghịch đảo cũ:
$$ L_{t+d}^{-1} = L_t^{-1} \sum_{i \ge 0} (dE)^i . $$ {#eq:esc-walk-series}
Chương trình cộng các số hạng tới $i = 50$, nên sai số tương đối không vượt quá $2^{-50}$.

```go file=examples/N11/schauder/schauder.go region=continuation
// Continue returns the inverse of l1 and the number of steps, from the inverse
// inv of l0. A step of the length d goes from t to t + d, with d so small that
// the operator d (l0 - l1) L_t^-1 has the norm 1/2 at most. It stops with the
// inverse at t < 1 if the steps are used up.
func Continue(l0, l1, inv Matrix, steps int) (Matrix, float64, int) {
    n := len(l0)
    zero := New(n, func(i, j int) float64 { return 0 })
    diff := New(n, func(i, j int) float64 { return l0[i][j] - l1[i][j] })
    t, k := 0.0, 0
    for ; t < 1 && k < steps; k++ {
        e := AddMul(zero, 1, diff, inv)
        d := math.Min(1-t, 1/(2*e.Norm()))
        next := inv
        for i := 0; i < 50; i++ { // the Neumann series up to the power 50
            next = AddMul(inv, d, next, e)
        }
        inv, t = next, t+d
    }
    return inv, t, k
}
```

::: example ex:esc-walk-arrives (Bốn bước)
Với @eq:esc-walk, cuộc đi tới đích sau $4$ bước, như nhau với $n = 15$, $31$ và $47$ điểm. Nghiệm khác kết quả của phép khử Gauss ít hơn $10^{-15}$, và $u(\frac12)$ là $0.041$, $0.040$ và $0.040$. Với họ của @ex:esc-walk-stops, cuộc đi ở $t = 0.2000$ sau $1$ bước, ở $0.4544$ sau $5$ bước, ở $0.4899$ sau $10$ bước và ở $0.4931$ sau $20$ bước. Nó không bao giờ vượt qua $\frac{\pi^2}{20} \approx 0.4935$, và với $n = 31$, chuẩn của nghịch đảo đã tăng từ $0.2$ sau $1$ bước lên $3000$ sau $20$ bước.
:::

Thứ tự của các thừa số trong $E$ là quan trọng. Chứng minh của @thm:esc-continuity dùng toán tử $L_t^{-1} (L_0 - L_1)$, tác dụng trên $X$. Nếu chương trình đo toán tử này bằng chuẩn cực đại của $u$, thì nó cần $13$, $19$ và $28$ bước với $n = 15$, $31$ và $63$. Con số này tăng theo lưới, vì $L_0 - L_1$ chứa $u''$, và giá trị lớn nhất của $|u|$ không chặn được $u''$. Đây không phải là chuẩn thích hợp trên $X$. Toán tử $(L_0 - L_1) L_t^{-1}$ tác dụng trên $Y$: nó biến một vế phải thành các đạo hàm cấp hai của nghiệm tương ứng. Khi số chiều là $1$, toán tử này bị chặn theo chuẩn cực đại, vì chính phương trình cho $u''$. Khi số chiều là $2$, điều này sai, theo @prop:esc-counterexample. Ở đó, một cận không phụ thuộc vào lưới cần các chuẩn Hölder, và đây là nội dung của ước lượng Schauder.

::: check chk:esc-computing
1. `Exponent` trả về gì với một hàm tuyến tính, và trả về gì với $g = |x|^{1/2} + 5$?
2. Một chương trình trả về số mũ $0$ tại một điểm mà $g$ có bước nhảy. Vì sao?
3. Hãy chứng tỏ @eq:esc-walk-series từ $L_{t+d} = (I - dE) L_t$.
4. Cho $\lVert (L_0 - L_1) L_t^{-1} \rVert \le M$ với mọi $t$. Cuộc đi cần nhiều nhất bao nhiêu bước?
:::
