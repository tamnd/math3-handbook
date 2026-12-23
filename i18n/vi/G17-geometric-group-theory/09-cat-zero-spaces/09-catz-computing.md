---
title: "Tính toán"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/09-catz-computing.md
source_hash: "c681a7a7"
translator: agent
reviewed_by: ""
---

Ta tính điều kiện về đồ thị liên kết cho một phức hữu hạn, và tâm của một tập hữu hạn.

::: algorithm alg:catz-links (Điều kiện về đồ thị liên kết trong số chiều 2)
Đầu vào: một danh sách hữu hạn các đa giác đều có cạnh $1$, mỗi đa giác được cho bởi một từ theo các cạnh có hướng của phức. Đầu ra: độ dài của một vòng đơn ánh ngắn nhất trong các đồ thị liên kết, hoặc $\infty$.

1. Với mỗi góc giữa hai cạnh liên tiếp $s$ và $t$ của một đa giác có $n$ cạnh, nối điểm cuối của $s$ với điểm đầu của $t$ bằng một cạnh có độ dài $(1 - \frac2n)\pi$.
2. Với mỗi cạnh của đồ thị này, bỏ cạnh đó và tính đường đi ngắn nhất giữa hai đầu mút của nó trong phần còn lại. Cộng thêm độ dài của cạnh.
3. Trả về số nhỏ nhất trong các tổng này. Phức thỏa mãn điều kiện về đồ thị liên kết khi và chỉ khi kết quả ít nhất là $2\pi$.
:::

Đồ thị của bước 1 là hợp của mọi đồ thị liên kết. Một chữ cái viết hoa trong một từ ứng với một cạnh được đi qua từ điểm cuối đến điểm đầu. Các độ dài là bội của $\pi$. Hàm `ShortestLoop` trong cùng tệp thực hiện các bước 2 và 3.

```go file=examples/G17/catzero/links.go region=links
// Edge is an edge of a link. Its length is an angle, in multiples of pi.
type Edge struct {
    U, V   int
    Length float64
}

// Links returns the edges of all links. The start of a is the vertex 0, its end is 1, the start of b is 2, and so on.
func Links(polygons []string) []Edge {
    var link []Edge
    for _, w := range polygons {
        n := len(w)
        for i := range w {
            s, t := w[i], w[(i+1)%n]
            end, start := 2*int(s|0x20-'a')+1, 2*int(t|0x20-'a')
            if s < 'a' {
                end--
            }
            if t < 'a' {
                start++
            }
            link = append(link, Edge{end, start, 1 - 2/float64(n)})
        }
    }
    return link
}
```

| Phức | Các từ | Số góc | Vòng ngắn nhất | Điều kiện về đồ thị liên kết |
|---|---|---|---|---|
| mặt xuyến | $abAB$ | $4$ | $2\pi$ | thỏa mãn |
| mặt của một hình lập phương | sáu hình vuông | $24$ | $\frac{3\pi}{2}$ | không thỏa mãn |
| bảy tam giác | @ex:catz-seven | $21$ | $2\pi$ | thỏa mãn |
| giống $2$ từ ba hình vuông | $abAP$, $pBqD$, $cdCQ$ | $12$ | $6\pi$ | thỏa mãn |
| $BS(1, 2)$ từ một hình năm cạnh | $taTAA$ | $5$ | $\frac{9\pi}{5}$ | không thỏa mãn |

## Tâm của một tập hữu hạn

Với một tập hữu hạn $Y$, gọi $R(x)$ là khoảng cách lớn nhất từ $x$ đến một điểm của $Y$. Tâm $c_Y$ là điểm mà tại đó $R$ nhỏ nhất.

::: algorithm alg:catz-centre (Các bước về phía điểm xa nhất)
Đầu vào: một tập hữu hạn $Y$ trong một không gian CAT(0) đầy đủ mà ở đó ta tính được các khoảng cách và các điểm của đường trắc địa, và một số $n$. Đầu ra: một điểm $x_n$.

1. Lấy $x_1$ là một điểm bất kỳ của $Y$.
2. Với $i = 1, \dots, n - 1$, gọi $y$ là một điểm của $Y$ xa $x_i$ nhất. Lấy $x_{i+1}$ là điểm ở tỉ lệ $\frac{1}{i+1}$ của $[x_i, y]$.
:::

::: proposition prop:catz-farthest (Sai số của thuật toán)
Với các điểm của @alg:catz-centre, ta có $d(x_i, c_Y) \leq \frac{r_Y}{\sqrt i}$, nên $R(x_i) \leq r_Y \bigl( 1 + \frac{1}{\sqrt i} \bigr)$.
:::

::: proof
Đặt $c = c_Y$ và $r = r_Y$. Trước hết ta chứng tỏ rằng
$$ R(x)^2 \geq r^2 + d(x, c)^2 \qquad \text{với mọi } x . $$ {#eq:catz-far}
Gọi $z$ là điểm ở tỉ lệ $t > 0$ của $[c, x]$, và cho $y \in Y$ là điểm xa $z$ nhất. Khi đó $r^2 \leq d(y, z)^2 \leq (1 - t)r^2 + tR(x)^2 - t(1 - t)d(x, c)^2$ theo @eq:catz-fraction. Do đó $R(x)^2 \geq r^2 + (1 - t)d(x, c)^2$. Cho $t \to 0$.

Bây giờ gọi $y$ là điểm xa $x_i$ nhất, và đặt $t = \frac{1}{i+1}$ và $\delta_i = d(x_i, c)^2$. Theo @eq:catz-fraction với đỉnh $c$ và theo @eq:catz-far, ta có
$$ \delta_{i+1} \leq (1 - t)\delta_i + tr^2 - t(1 - t)(r^2 + \delta_i) = (1 - t)^2\delta_i + t^2r^2 . $$
Ta có $\delta_1 \leq r^2$. Nếu $\delta_i \leq \frac{r^2}{i}$, thì $\delta_{i+1} \leq \frac{ir^2}{(i+1)^2} + \frac{r^2}{(i+1)^2} = \frac{r^2}{i+1}$.
:::

Trong một cây, ta có đáp số chính xác: $c_Y$ là trung điểm $m$ của hai điểm $y, z \in Y$ có khoảng cách lớn nhất. Nếu không, $d(m, w) > \frac12 d(y, z)$ với một $w \in Y$ nào đó. Đường đi từ $m$ đến $w$ rời $m$ theo một hướng khác với $[m, y]$ hoặc khác với $[m, z]$, nên $w$ ở quá xa $y$ hoặc $z$. Trong mặt phẳng, quy tắc này sai. Với một tam giác đều có cạnh $1$, bán kính là $\frac{1}{\sqrt3} = 0.577$ chứ không phải $\frac12$.

```go file=examples/G17/catzero/centre.go region=centre
// Space is a geodesic space. Along(x, y, t) is the point at the fraction t of [x, y].
type Space[P any] interface {
    Dist(x, y P) float64
    Along(x, y P, t float64) P
}

// Farthest returns a farthest point of ys from x, and its distance.
func Farthest[P any](s Space[P], x P, ys []P) (P, float64) {
    far, r := ys[0], 0.0
    for _, y := range ys {
        if d := s.Dist(x, y); d > r {
            far, r = y, d
        }
    }
    return far, r
}

// Centre starts in ys[0] and moves toward the farthest point.
func Centre[P any](s Space[P], ys []P, steps int) P {
    x := ys[0]
    for i := 1; i <= steps; i++ {
        far, _ := Farthest(s, x, ys)
        x = s.Along(x, far, 1/float64(i+1))
    }
    return x
}
```

Bảng tiếp theo cho kết quả của @alg:catz-centre với $1000$ đỉnh ngẫu nhiên của một cây ngẫu nhiên có $5000$ đỉnh, và với $1000$ điểm ngẫu nhiên của một đĩa bán kính $3$ trong $\mathbb{H}^2$.

| Số bước | $R$ trong cây | Khoảng cách đến $c_Y$ | Cận | $R$ trong $\mathbb{H}^2$ |
|---|---|---|---|---|
| $10$ | $15.364$ | $0.364$ | $4.523$ | $3.207$ |
| $100$ | $15.040$ | $0.040$ | $1.493$ | $3.007$ |
| $1000$ | $15.004$ | $0.004$ | $0.474$ | $3.000$ |

Bán kính chính xác trong cây là $15$. Trong các ví dụ này, thuật toán tốt hơn nhiều so với cận của nó.

::: check chk:catz-computing
1. Bước 1 của @alg:catz-links cho đồ thị nào với một từ duy nhất $aaa$, và vòng ngắn nhất là gì?
2. Thực hiện @alg:catz-centre bằng tay cho $Y = \{0, 1\} \subset \mathbb{R}$ với $x_1 = 0$. Các điểm $x_2$, $x_3$ và $x_4$ là gì?
:::
