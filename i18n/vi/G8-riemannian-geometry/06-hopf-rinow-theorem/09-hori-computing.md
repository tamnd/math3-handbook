---
title: "Tính các đường trắc địa ngắn nhất"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/09-hori-computing.md
source_hash: "fa3b5356"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:hori-closed-geodesic không nói cách tìm vòng kín. Gói chương trình `examples/G8/completeness` làm cho một vòng kín ngắn dần từng bước.

## Rút ngắn một vòng kín

Cho $M$ là thương của một miền của $\mathbb{R}^n$ theo một nhóm các phép đẳng cự, chẳng hạn một mặt xuyến hoặc mặt trụ $C_\lambda$. Cho $T$ là một phần tử của nhóm. Chương trình lưu các điểm $x_0, \dots, x_{n-1}$ của miền, với $x_n = T(x_0)$. Các đường trắc địa ngắn nhất giữa các điểm kề nhau biến chúng thành một vòng kín trong $M$.

::: algorithm alg:hori-shorten (Rút ngắn một vòng kín)
Đầu vào: một mêtric $g$, một phép đẳng cự $T$, các điểm $x_0, \dots, x_{n-1}$ với $n \ge 2$ và các điểm kề gần nhau, và một số $\varepsilon > 0$.

1. Lần lượt với $i = 0, 1, \dots, n - 1$, thay $x_i$ bằng trung điểm của đường trắc địa ngắn nhất từ $x_{i-1}$ đến $x_{i+1}$. Ở đây $x_{-1} = T^{-1}(x_{n-1})$ và $x_n = T(x_0)$. Đây là một lượt quét.
2. Sau mười lượt quét, tính độ dài $\sum_i d(x_i, x_{i+1})$.
3. Dừng lại khi mười lượt quét làm cho vòng kín ngắn đi ít hơn $\varepsilon$.
:::

::: proposition prop:hori-shorten (Tác dụng của một lượt quét)
Cho $M$ compact và liên thông, lấy $\delta$ từ @lem:hori-near-loops, và cho mọi cặp điểm kề nhau của một vòng kín cách nhau một khoảng nhỏ hơn $\frac{\delta}{2}$.

1. Không bước nào làm cho vòng kín dài hơn, hoặc làm cho khoảng cách lớn nhất giữa các điểm kề nhau lớn hơn. Vòng kín vẫn nằm trong lớp của nó.
2. Nếu một vòng kín là giới hạn của một dãy con của các lượt quét, thì nó là một đường trắc địa đóng hoặc là hằng.
:::

::: proof
Cho $x$ có các điểm kề $p$ và $q$, và gọi $m$ là trung điểm. Khi đó $d(p, m) + d(m, q) = d(p, q) \le d(p, x) + d(x, q)$, và $d(p, m) = d(m, q) = \frac{1}{2} d(p, q)$ không quá số lớn hơn trong hai số $d(p, x)$ và $d(x, q)$. Đoạn từ $p$ đến $x$ và đoạn từ $p$ đến $m$ đều luôn cách $p$ một khoảng nhỏ hơn $\frac{\delta}{2}$, và hai đoạn còn lại cũng gần $q$ như vậy. Vậy vòng kín cũ và vòng kín mới cách nhau một khoảng nhỏ hơn $\delta$, và chúng nằm trong cùng một lớp.

Với phần 2, gọi $z$ là vòng kín giới hạn. Một lượt quét $S$ phụ thuộc liên tục vào các điểm. Độ dài của các vòng kín giảm đến một giới hạn $\ell$, nên $L(z) = \ell$ và $L(S(z)) = \ell$. Vậy không bước nào trong lượt quét của $z$ làm thay đổi độ dài. Do đó tại mỗi bước ta có $d(p, x) + d(x, q) = d(p, q)$. Khi đó hai đoạn tại $x$ tạo thành đường trắc địa ngắn nhất từ $p$ đến $q$. Vậy vòng kín không có chỗ gãy tại $x$, và bước này chỉ dời $x$ dọc theo vòng kín. Điều này lần lượt đúng với mỗi điểm, nên $z$ không có chỗ gãy nào. Nếu một số điểm kề nhau trùng nhau và $\ell > 0$, dùng $S(S(z))$: đó là cùng một đường cong, và mọi cặp điểm kề nhau của nó đều khác nhau.
:::

```go file=examples/G8/completeness/completeness.go region=shorten
// Sweep moves each point of the loop in turn to the middle of the geodesic between its two neighbours.
func Sweep(g Metric, T Deck, loop [][]float64, steps int) {
    for i := range loop {
        p, q := neighbours(T, loop, i)
        loop[i], _ = geodesics.Flow(g, p, between(g, p, q, steps, 1e-7), 0.5, steps)
    }
}

// Shorten sweeps in rounds of ten until one round makes the loop shorter by less than tol. It returns the length and
// the number of sweeps, at most most.
func Shorten(g Metric, T Deck, loop [][]float64, steps, most int, tol float64) (float64, int) {
    last, k := Length(g, T, loop, steps), 0
    for k < most {
        for range 10 {
            Sweep(g, T, loop, steps)
        }
        k += 10
        next := Length(g, T, loop, steps)
        if last-next < tol {
            return next, k
        }
        last = next
    }
    return last, k
}
```

Hàm `between` tìm vectơ $v$ với $\exp_p(v) = q$, bằng các bước giống như trong @alg:rgeo-shooting. Hàm `neighbours` trả về các điểm ngay trước và ngay sau `loop[i]`, và `Length` cộng độ dài của các đoạn.

## Vòng kín nào là ngắn nhất?

Giới hạn không nhất thiết là một vòng kín ngắn nhất, và nó có thể phụ thuộc vào vòng kín xuất phát. Vì thế chương trình thử nhiều vòng kín xuất phát.

::: algorithm alg:hori-classes (Các vòng kín ngắn nhất trên một mặt xuyến)
Đầu vào: một mêtric $g$ trên $\mathbb{R}^2/\mathbb{Z}^2$, một lớp $(a, b) \ne (0, 0)$, và các số $m$ và $n$.

1. Lấy $m$ đoạn thẳng song song từ $x$ đến $x + (a, b)$, với $n$ điểm trên mỗi đoạn.
2. Áp dụng mười lượt quét cho mỗi vòng kín, và giữ lại kết quả ngắn nhất.
3. Áp dụng @alg:hori-shorten cho vòng kín này.
:::

```go file=examples/G8/completeness/completeness.go region=classes
// Shortest looks for a shortest loop of the class (a, b) on the torus R^2/Z^2 with the metric g.
func Shortest(g Metric, a, b float64, m, n int) ([][]float64, float64) {
    T := Shift(a, b)
    var best [][]float64
    length := math.Inf(1)
    for i := range m {
        s := float64(i) / float64(m) / (a*a + b*b)
        loop := Line(T, []float64{-b * s, a * s}, n)
        if l, _ := Shorten(g, T, loop, 3, 10, 1e-4); l < length {
            best, length = loop, l
        }
    }
    length, _ = Shorten(g, T, best, 4, 100, 1e-6)
    return best, length
}
```

Các phép thử so sánh kết quả với những độ dài đã biết.

- *Xuyến phẳng, lớp $(1, 2)$.* Tám điểm của một đoạn thẳng được dời ngẫu nhiên, nhiều nhất là $0.2$ trong mỗi tọa độ. Sau 40 lượt quét, độ dài là $2.236067977$, gần với $\sqrt5$.
- *Mặt trụ $C_2$.* Bốn điểm trên đường thẳng $x = y$ cho một vòng kín có độ dài $0.97890$. Sau 320 lượt quét, độ dài là $0.693147$, tức là $\log 2$ (@ex:hori-cylinder-geodesic).
- *Mặt sừng của @ex:hori-horn.* Mười hai điểm xuất phát trên đường tròn $r = 0$. Sau 5 lượt quét, điểm đầu tiên ở $r = 0.585$, và sau 15 lượt quét, nó ở $r = 1.066$. Các độ dài là $3.416$ và $2.143$. Vòng kín trượt đi xa mãi.

::: example ex:hori-bump (Một mặt xuyến có một chỗ nhô lên)
Cho $\mathbb{R}^2/\mathbb{Z}^2$ có mêtric $g = dx^2 + dy^2 + dh^2$ của đồ thị của $h = \frac{1}{2} \sin^2(\pi x) \sin^2(\pi y)$. Ta có $g \ge dx^2 + dy^2$, nên mỗi vòng kín của lớp $(a, b)$ có độ dài ít nhất là $\sqrt{a^2 + b^2}$. Các đường thẳng $y = 0$ và $x = 0$ có độ dài $1$, vì $h = 0$ trên đó. Vậy đây là độ dài ngắn nhất của các lớp $(1, 0)$ và $(0, 1)$, và chương trình tìm ra các đường này.

Với lớp $(1, 1)$, chương trình tìm được một vòng kín có độ dài $1.4679$ đi vòng quanh chỗ nhô lên (@fig:hori-shorten). Đường chéo $x = y$ đi qua đỉnh của chỗ nhô lên. Nó là một đường trắc địa đóng theo @prop:rgeo-fixed-set, vì phép phản xạ $(x, y) \mapsto (y, x)$ bảo toàn $g$. Độ dài của nó là $1.8394$. Các lượt quét xuất phát trên đường chéo thì ở lại trên đó, còn các lượt quét xuất phát gần đường chéo thì rời xa nó.

Điều gì được chứng minh? Nếu bỏ qua sai số của phép tính, độ dài ngắn nhất nằm giữa $\sqrt2 = 1.4142$ và $1.4679$. Các con số không chứng minh rằng không có vòng kín nào ngắn hơn.
:::

::: figure fig:hori-shorten {fig=g8-hori-shorten width=1.0}
Các vòng kín của lớp $(1, 1)$ trên mặt xuyến có một chỗ nhô lên, cùng với các đường mức của độ cao. (a) Một vòng kín với 8 điểm (các chấm; chấm cuối lại là điểm đầu tiên) và các vòng kín sau một, hai, ba và bốn lượt quét. (b) Vòng kín mà chương trình tìm được, và đường trắc địa đóng đi qua đỉnh (nét đứt).
:::

::: check chk:hori-computing
1. Các điểm nằm trên một đường trắc địa đóng, nhưng khoảng cách giữa chúng không bằng nhau. Một lượt quét làm gì?
2. Xuất phát với các điểm trên một vĩ tuyến của $S^2$ ở phía bắc xích đạo, với các điểm kề gần nhau. Độ dài của các vòng kín thay đổi thế nào?
3. Tìm một cận trên và một cận dưới cho độ dài của một vòng kín ngắn nhất của lớp $(1, 2)$ trên mặt xuyến có một chỗ nhô lên.
:::
