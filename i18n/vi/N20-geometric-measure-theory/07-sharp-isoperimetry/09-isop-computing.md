---
title: "Tính toán"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/09-isop-computing.md
source_hash: "25c033a7"
translator: agent
reviewed_by: ""
---

Chương trình đối xứng hóa một đa giác hết lần này đến lần khác. Sau đó ta tính các trị riêng của @thm:isop-faber-krahn cho một số đa giác.

## Đối xứng hóa một đa giác

::: algorithm alg:isop-steiner (Phép đối xứng hóa Steiner của một đa giác)
Đầu vào: các đỉnh của một đa giác theo thứ tự ngược chiều kim đồng hồ. Đầu ra: các đỉnh của tập đối xứng hóa của nó theo hướng của trục $y$.

1. Sắp xếp các hoành độ khác nhau $x_0 < x_1 < \dots < x_m$ của các đỉnh.
2. Với mỗi dải $x_{i-1} < x < x_i$, lấy các cạnh đi ngang qua nó. Cho $v(x)$ là tổng các độ cao tại $x$ của các cạnh trên trừ đi tổng tương ứng của các cạnh dưới. Tính các giới hạn của $v$ tại hai đầu của dải.
3. Với mỗi giới hạn $v$ tại một đầu $x$, lưu hai điểm $(x, -\frac v2)$ và $(x, \frac v2)$. Bỏ đi các điểm kề nhau trùng nhau.
4. Trả về các điểm dưới từ trái sang phải, rồi các điểm trên từ phải sang trái.
:::

Không đỉnh nào nằm bên trong một dải, nên không có hai cạnh nào cắt nhau ở đó, và $v$ là độ dài của lát cắt. Nó là hàm bậc nhất trong dải. Vậy đầu ra đúng là $E^s$, và sai số chỉ do làm tròn. Một cạnh trên chạy từ phải sang trái, và điều này cho dấu trong chương trình. Với một hướng khác, trước hết ta quay đa giác. Từ $k$ đỉnh, ta được nhiều nhất $2k$ đỉnh.

```go file=examples/N20/isoperimetric/isoperimetric.go region=steiner
// Steiner symmetrizes a polygon in the direction of the y-axis. The corners
// are in counterclockwise order.
func Steiner(p []Point) []Point {
    xs := make([]float64, len(p))
    for i, a := range p {
        xs[i] = a.X
    }
    slices.Sort(xs)
    xs = slices.CompactFunc(xs, func(a, b float64) bool { return math.Abs(b-a) < 1e-12 })
    var low, high []Point
    for i := 1; i < len(xs); i++ {
        left, right := 0.0, 0.0 // the lengths at the ends of the strip
        for j, a := range p {
            b, sign := p[(j+1)%len(p)], -0.5
            if a.X > b.X {
                a, b, sign = b, a, 0.5
            }
            if mid := (xs[i-1] + xs[i]) / 2; a.X < mid && mid < b.X {
                m := (b.Y - a.Y) / (b.X - a.X)
                left += sign * (a.Y + m*(xs[i-1]-a.X))
                right += sign * (a.Y + m*(xs[i]-a.X))
            }
        }
        low = append(low, Point{xs[i-1], -left}, Point{xs[i], -right})
        high = append(high, Point{xs[i-1], left}, Point{xs[i], right})
    }
    slices.Reverse(high)
    same := func(a, b Point) bool { return math.Hypot(a.X-b.X, a.Y-b.Y) < 1e-12 }
    q := slices.CompactFunc(append(low, high...), same)
    if same(q[0], q[len(q)-1]) {
        q = q[1:]
    }
    return q
}
```

Ta lấy đa giác hình chữ L có các đỉnh $(0, 0), (3, 0), (3, 1), (1, 1), (1, 3), (0, 3)$. Nó có diện tích $5$ và chu vi $12$. Các góc ngẫu nhiên là $\pi s_j / m$ với $m = 2^{31} - 1$ và $s_{j+1} = 48271 \, s_j \bmod m$. Hạt giống là $s_0$, và ta dùng $s_2, s_3, \dots$. Các chu vi là:

| Số vòng | 0 | 1 | 2 | 4 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Hạt giống 1 | 12.000 | 11.184 | 9.584 | 8.569 | 8.091 | 7.989 | 7.949 |
| Hạt giống 3 | 12.000 | 9.675 | 8.717 | 8.006 | 7.947 | 7.930 | 7.928 |

Theo @thm:isop-inequality, không giá trị nào có thể nhỏ hơn $2\sqrt{5\pi} = 7.927$. Bảng gợi ý rằng các chu vi tiến đến số này, nhưng nó không phải là một chứng minh.

## Trị riêng của các đa giác

Với một đa giác lồi, ta đặt một lưới có bề rộng ô $h$ lên mặt phẳng. Tại một điểm lưới, ta thay $-\Delta u$ bằng các hiệu với bốn điểm kề. Nếu một điểm kề nằm ở ngoài thì ta dùng điểm biên ở khoảng cách $d \le h$ trên đường đi đến nó, nơi $u = 0$. Điểm này thêm $\frac{1}{hd}$ vào đường chéo của ma trận, còn một điểm kề ở trong thêm $\frac{1}{h^2}$. Ma trận đối xứng, và ta tìm trị riêng nhỏ nhất của nó bằng phép lặp nghịch đảo. Hàng thứ ba giả sử rằng sai số là một bội của $h^2$, nên nó là $\frac13 (4 \lambda_{1/64} - \lambda_{1/32})$. Các đa giác đều có diện tích $1$:

| Số cạnh | 3 | 4 | 5 | 6 | 8 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| $h = \frac{1}{32}$ | 22.76 | 19.72 | 18.90 | 18.57 | 18.32 | 18.20 |
| $h = \frac{1}{64}$ | 22.78 | 19.74 | 18.91 | 18.58 | 18.34 | 18.21 |
| kết hợp | 22.79 | 19.74 | 18.92 | 18.59 | 18.34 | 18.22 |

Các giá trị chính xác là $\frac{4\pi^2}{\sqrt3} = 22.79$ cho tam giác và $2\pi^2 = 19.74$ cho hình vuông. Mọi giá trị đều lớn hơn $18.17$, giá trị của hình tròn, đúng như @thm:isop-faber-krahn nói. @fig:isop-eigenvalue cho thấy nhiều đa giác hơn.

::: figure fig:isop-eigenvalue {fig=n20-isop-eigenvalue width=0.75}
Trị riêng thứ nhất của các đa giác đều có $k$ cạnh và diện tích $1$. Đường đứt nét là giá trị $18.17$ của hình tròn.
:::

::: check chk:isop-computing
1. @alg:isop-steiner trả về gì cho hình bình hành có các đỉnh $(0, 0), (1, 0), (2, 1), (1, 1)$? So sánh các chu vi.
2. Trong bảng thứ nhất, không số nào lớn hơn số đứng trước nó. Định lý nào nói điều này?
3. Dùng bảng thứ hai để tìm trị riêng thứ nhất của một hình lục giác đều có diện tích $4$.
:::
