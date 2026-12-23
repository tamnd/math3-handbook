---
title: "Tính các số beta và các hình chiếu"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/09-rcfb-computing.md
source_hash: "df942f12"
translator: agent
reviewed_by: ""
---

## Các số beta của một tập hữu hạn

Với một tập hữu hạn các điểm trong mặt phẳng, cận dưới đúng trong @eq:rcfb-beta là giá trị nhỏ nhất trên hữu hạn đường thẳng. Một dải chứa các điểm khi và chỉ khi nó chứa bao lồi của chúng. Dải mỏng nhất quanh một đa giác lồi có một cạnh của đa giác nằm trên biên của nó. Thật vậy, giả sử mỗi đường biên chỉ chạm đa giác tại một đỉnh. Khi đó một phép quay nhỏ theo một trong hai chiều làm cho dải mỏng hơn. Đường thẳng $\Lambda$ tốt nhất là đường giữa của dải.

::: algorithm alg:rcfb-beta (Các số beta trên các hình vuông nhị phân)
Đầu vào: một tập hữu hạn $P \subset \mathbb{R}^2$ và một mức $k$. Đầu ra: các số $\beta_P(Q)$ với mọi hình vuông nhị phân $Q$ ở mức $k$ có $P \cap 3Q \ne \emptyset$.
1. Với mỗi điểm, tìm hình vuông mức $k$ chứa nó. Thêm điểm đó vào danh sách của hình vuông này và của tám hình vuông kề với nó.
2. Với mỗi danh sách, tính bao lồi.
3. Với mỗi cạnh của bao lồi, tính khoảng cách lớn nhất từ một đỉnh đến đường thẳng chứa cạnh đó. Số nhỏ nhất trong các số này là bề rộng $w$.
4. Trả về $\beta_P(Q) = \frac{w}{2 \ell(Q)}$. Nếu mọi điểm của danh sách nằm trên một đường thẳng thì trả về $0$.
:::

Hàm `Hull` tìm các đỉnh của bao lồi theo thứ tự của chúng. Các bước 1, 3 và 4 là hai đoạn mã sau.

```go file=examples/N20/rectifiable/rectifiable.go region=hull
// Point is a point of the plane.
type Point struct{ X, Y float64 }

// cross is twice the signed area of the triangle a, b, c.
func cross(a, b, c Point) float64 {
    return (b.X-a.X)*(c.Y-a.Y) - (b.Y-a.Y)*(c.X-a.X)
}

// Width returns the least width of a strip that holds the corners h of a
// convex polygon. The best strip has one edge of h on its boundary.
func Width(h []Point) float64 {
    if len(h) < 3 {
        return 0
    }
    best := math.Inf(1)
    for i, a := range h {
        b, far := h[(i+1)%len(h)], 0.0
        for _, c := range h {
            far = max(far, math.Abs(cross(a, b, c)))
        }
        best = min(best, far/math.Hypot(b.X-a.X, b.Y-a.Y))
    }
    return best
}
```

```go file=examples/N20/rectifiable/rectifiable.go region=beta
// Beta returns the beta number of p for each half-open dyadic square of the
// side 2^-k whose triple meets p. The key is the lower left corner times 2^k.
func Beta(p []Point, k int) map[[2]int]float64 {
    scale := math.Ldexp(1, k)
    near := map[[2]int][]Point{}
    for _, v := range p {
        i, j := int(math.Floor(v.X*scale)), int(math.Floor(v.Y*scale))
        for a := -1; a <= 1; a++ {
            for b := -1; b <= 1; b++ {
                q := [2]int{i + a, j + b}
                near[q] = append(near[q], v)
            }
        }
    }
    beta := map[[2]int]float64{}
    for q, s := range near {
        beta[q] = Width(Hull(s)) / 2 * scale
    }
    return beta
}

// LevelSum returns the sum of beta^2 times the side over the squares of level k.
func LevelSum(p []Point, k int) float64 {
    sum := 0.0
    for _, b := range Beta(p, k) {
        sum += b * b
    }
    return math.Ldexp(sum, -k)
}
```

::: example ex:rcfb-level-sums (Hai dãy tổng theo mức)
Chương trình tính $S_k = \sum_Q \beta_P(Q)^2 \ell(Q)$ trên các hình vuông mức $k$. Tập thứ nhất gồm $2048$ điểm cách đều nhau trên đường tròn đơn vị. Tập thứ hai gồm $4096$ đỉnh của các hình vuông mức $5$ của $F$.

| $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| đường tròn | $6.0790$ | $2.6775$ | $0.4217$ | $0.0959$ | $0.0219$ | $0.0052$ | $0.0011$ |
| bốn góc | $2.2476$ | $2.3721$ | $2.7432$ | $2.3633$ | $2.7228$ | $2.3285$ | $2.6436$ |

Với đường tròn, thương của hai số kề nhau trong hàng tiến gần tới $\frac14$, nhân tử của @ex:rcfb-beta-circle. Tổng trên mọi mức $k \ge 0$ là khoảng $9.30$. Với tập bốn góc, các số không giảm dần, và mỗi mức tiếp theo thêm nhiều hơn $2$.
:::

Một tập hữu hạn luôn có $\beta^2(P) < \infty$, nên bảng này không chứng minh điều gì về $F$. Các điểm chỉ đại diện cho $F$ ở những tỉ lệ lớn hơn $4^{-5} = 2^{-10}$. Tương tự, các điểm trên đường tròn cách nhau khoảng $0.003$, và các mức có $2^{-k}$ gần số này không nói gì về đường tròn.

## Các hình chiếu chính xác

Cho $p, q \ge 0$ là các số nguyên, không cùng bằng $0$. Bước $F_k$ gồm $4^k$ hình vuông có đỉnh dưới bên trái $4^{-k}(a, b)$, trong đó các chữ số của $a$ và $b$ trong cơ số $4$ là $0$ hoặc $3$. Ánh xạ $(x, y) \mapsto 4^k (px + qy)$ biến một hình vuông như vậy thành đoạn $[pa + qb, \, pa + qb + p + q]$ có các đầu mút nguyên. Vậy độ dài của hợp là một số nguyên, và chương trình tìm được nó mà không làm tròn. Độ dài hình chiếu của $F_k$ theo hướng $(p, q)$ là số này chia cho $4^k \sqrt{p^2 + q^2}$.

```go file=examples/N20/rectifiable/rectifiable.go region=shadow
// Shadow returns the length of the projection of the stage F_k in the direction
// (p, q), with p, q >= 0, times the whole number 4^k and times |(p, q)|.
func Shadow(k, p, q int) int {
    digits := []int{0} // the corners of the k-th stage of C, times 4^k
    for i := 0; i < k; i++ {
        var next []int
        for _, a := range digits {
            next = append(next, 4*a, 4*a+3)
        }
        digits = next
    }
    var left []int // the left ends of the projected squares
    for _, a := range digits {
        for _, b := range digits {
            left = append(left, p*a+q*b)
        }
    }
    sort.Ints(left)
    total, end := 0, 0
    for _, x := range left {
        total += x + p + q - max(x, end)
        end = x + p + q
    }
    return total
}
```

::: example ex:rcfb-projection-table (Bốn hướng)
Bảng sau cho độ dài hình chiếu của $F_k$ theo bốn hướng.

| $k$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $(1, 0)$ | $0.5000$ | $0.2500$ | $0.1250$ | $0.0625$ | $0.0313$ | $0.0156$ |
| $(1, 1)$ | $1.0607$ | $0.7955$ | $0.5966$ | $0.4475$ | $0.3356$ | $0.2517$ |
| $(1, 3)$ | $1.1068$ | $0.9487$ | $0.8103$ | $0.6917$ | $0.5905$ | $0.5040$ |
| $(1, 2)$ | $1.3416$ | $1.3416$ | $1.3416$ | $1.3416$ | $1.3416$ | $1.3416$ |

Hàng thứ nhất là $2^{-k}$, hàng thứ hai là $\sqrt2 \, (\frac34)^k$, và hàng cuối là $\frac{3}{\sqrt5}$ ở mọi bước. Trung bình trên mọi góc giảm chậm. Với các bước từ $1$ đến $6$, nó là $1.050$, $0.928$, $0.844$, $0.779$, $0.726$ và $0.683$.
:::

Theo @thm:rcfb-four-corner, các độ dài tiến tới $|p_\theta(F)| = 0$ với hầu hết mọi $\theta$, và do đó trung bình tiến tới $0$ theo định lý hội tụ bị trội (@thm:mct-dominated). Định lý không cho tốc độ nào, và bảng gợi ý rằng tốc độ đó nhỏ.

::: check chk:rcfb-computing
1. Vì sao @alg:rcfb-beta đưa mỗi điểm vào chín danh sách?
2. Vì sao độ dài hình chiếu của $F_k$ tiến tới $|p_\theta(F)|$?
3. Chương trình cho $\beta = 0$ với bốn điểm $(0, 0), (1, 1), (2, 2), (3, 3)$. Đây là câu nào của bước 4?
:::
