---
title: "Tính toán"
source: content/G9-differential-topology/04-oriented-intersection/09-oint-computing.md
source_hash: "9041791f"
translator: agent
reviewed_by: ""
---

Một số nguyên mà máy tính tìm được từ các số đã làm tròn chỉ là một dự đoán. Cả hai số trong mục này đều đến từ dấu của các số nguyên hoặc của các phân số, nên các kết quả là chính xác.

## Điểm bắt chéo có dấu

Hãy nhìn hai đường cong rời nhau $K$ và $L$ từ trên xuống. Trong sơ đồ của hai đường cong này, ta thấy các điểm bắt chéo, và tại mỗi điểm bắt chéo, một đường cong đi phía trên đường cong kia. *Dấu của một điểm bắt chéo* là dấu của thành phần $z$ của
$$ (\text{hướng của đường cong phía trên}) \times (\text{hướng của đường cong phía dưới}) . $$ {#eq:oint-crossing-sign}
Một điểm bắt chéo dương tuân theo quy tắc bàn tay phải: quay mũi tên phía trên ngược chiều kim đồng hồ một góc nhỏ hơn $\pi$, ta được hướng của mũi tên phía dưới. @fig:oint-crossings cho thấy cả hai dấu.

::: figure fig:oint-crossings {fig=g9-oint-crossings width=1}
(a) Một điểm bắt chéo dương. (b) Một điểm bắt chéo âm. (c) Một sơ đồ của vòng móc Whitehead. Giữa $K$ và $L$ có hai điểm bắt chéo dương và hai điểm bắt chéo âm.
:::

::: proposition prop:oint-crossings (Số móc nối từ một sơ đồ) {lean="none: Mathlib không có bậc của ánh xạ giữa các đa tạp"}
Cho $K$ và $L$ là các đường cong đóng có hướng, rời nhau, trong $\mathbb{R}^3$. Giả sử $-\mathbf{e}_3$ là một giá trị chính quy của ánh xạ $\lambda$ trong @def:oint-linking-number. Khi đó $\operatorname{lk}(K, L)$ là tổng các dấu của những điểm bắt chéo mà tại đó $K$ đi phía trên $L$. Nếu $\mathbf{e}_3$ là một giá trị chính quy thì số này cũng là tổng lấy theo những điểm bắt chéo mà tại đó $L$ đi phía trên $K$. Vậy khi cả hai là giá trị chính quy, $\operatorname{lk}(K, L)$ là một nửa của tổng lấy theo mọi điểm bắt chéo của $K$ với $L$.
:::

::: proof
Ta có $\lambda(x, y) = -\mathbf{e}_3$ khi và chỉ khi $x$ nằm phía trên $y$ trên một đường thẳng đứng. Như trong phép tính của @eq:oint-gauss, dấu của điểm đó là dấu của
$$ \det(-\mathbf{e}_3, -x', y') = \det(\mathbf{e}_3, x', y') = (x' \times y')_z . $$
Ở đây $K$ là đường cong phía trên, nên đây là dấu của điểm bắt chéo. Tại một nghịch ảnh của $\mathbf{e}_3$, đường cong $L$ ở phía trên, và dấu là dấu của $\det(\mathbf{e}_3, -x', y') = \det(\mathbf{e}_3, y', x') = (y' \times x')_z$. Đây lại là dấu của điểm bắt chéo. Bậc là tổng lấy theo các nghịch ảnh của mỗi giá trị chính quy.
:::

Các điểm bắt chéo của $K$ với chính $K$ không được tính. Một sơ đồ có một tiếp tuyến thẳng đứng, có một đỉnh nằm trên một cạnh khác, hoặc có ba đường cong đi qua một điểm thì không có các điểm bắt chéo rõ ràng. Với một đa giác, ta tránh điều này như trong @alg:mint-ray-parity: hướng $\mathbf{w} = (\varepsilon, \varepsilon^2, -1)$ là tốt với mọi $\varepsilon > 0$ đủ nhỏ, và ta chỉ cần các dấu.

Cho $ab$ là một cạnh của $K$ và $cd$ là một cạnh của $L$. Các hiệu $y - x$ với $x \in ab$ và $y \in cd$ lấp đầy một hình bình hành có các đỉnh
$$ \mathbf{p}_0 = c - a , \quad \mathbf{p}_1 = c - b , \quad \mathbf{p}_2 = d - b , \quad \mathbf{p}_3 = d - a , $$ {#eq:oint-parallelogram}
theo thứ tự ứng với định hướng của $ab \times cd$. Bậc của $\lambda$ là số hình bình hành loại này, đếm có dấu, mà tia từ $\mathbf{0}$ theo hướng $\mathbf{w}$ gặp.

::: algorithm alg:oint-linking (Số móc nối của hai đa giác)
Đầu vào: hai đa giác khép kín rời nhau $K$ và $L$ trong $\mathbb{R}^3$ với các đỉnh nguyên.

1. Với mỗi cạnh $ab$ của $K$ và mỗi cạnh $cd$ của $L$, tính $\mathbf{p}_0, \dots, \mathbf{p}_3$ và dấu $\sigma$ của $\det(\mathbf{p}_0, \mathbf{p}_1, \mathbf{p}_2)$.
2. Tính dấu của $\mathbf{w} \cdot (\mathbf{p}_i \times \mathbf{p}_{i+1})$ với $i = 0, 1, 2, 3$, trong đó $\mathbf{p}_4 = \mathbf{p}_0$. Với $\mathbf{n} = (n_1, n_2, n_3)$, dấu của $\mathbf{w} \cdot \mathbf{n}$ là dấu của số khác $0$ đầu tiên trong dãy $-n_3, n_1, n_2$.
3. Nếu cả bốn dấu đều là $\sigma$ và $\sigma \neq 0$, cộng $\sigma$ vào tổng.

Đầu ra: tổng này, bằng $\operatorname{lk}(K, L)$.
:::

*Tại sao thuật toán đúng.* Cho $\sigma \neq 0$. Khi đó hình bình hành nằm trong một mặt phẳng không chứa $\mathbf{0}$. Vậy không có $\mathbf{p}_i \times \mathbf{p}_{i+1}$ nào bằng $\mathbf{0}$, và dấu trong bước 2 là dấu đúng với mọi $\varepsilon > 0$ đủ nhỏ. Hình nón trên hình bình hành là tập các $\mathbf{v}$ mà bốn số $\mathbf{v} \cdot (\mathbf{p}_i \times \mathbf{p}_{i+1})$ có dấu $\sigma$ hoặc bằng $0$. Vậy bước 3 tìm được các hình bình hành mà tia gặp, và tia gặp chúng ở phần trong. Nếu $\sigma = 0$ thì mặt phẳng đó chứa $\mathbf{0}$, hoặc các cạnh $ab$ và $cd$ song song. Khi đó hình bình hành nằm trong một mặt phẳng đi qua $\mathbf{0}$, và $\mathbf{w}$ không nằm trong mặt phẳng này khi $\varepsilon$ đủ nhỏ. Một đa giác có các đỉnh, nhưng ta có thể làm tròn chúng trong những lân cận nhỏ. Việc này không làm thay đổi số móc nối và cũng không làm thay đổi các giao điểm với tia. Định hướng của hình bình hành khớp với định hướng của $\lambda$, vì $\det(\mathbf{p}_0, \mathbf{p}_1, \mathbf{p}_2) = \det(\mathbf{p}_0, a - b, d - c)$ chính là $\det(r, \partial_s r, \partial_t r)$.

```go file=examples/G9/index/linking.go region=linking
// down returns the sign of the product w.(p x q) for the direction
// w = (e, e*e, -1), for all small e > 0.
func down(p, q Vec) int {
    n := p.cross(q)
    switch {
    case n[2] != 0:
        return -sign(n[2])
    case n[0] != 0:
        return sign(n[0])
    }
    return sign(n[1])
}

// crossing returns the sign with which the segment ab passes over the
// segment cd, seen from above, and 0 if it does not pass over it.
func crossing(a, b, c, d Vec) int {
    p := [4]Vec{c.sub(a), c.sub(b), d.sub(b), d.sub(a)}
    s := sign(p[0].cross(p[1]).dot(p[2]))
    for i := range p {
        if down(p[i], p[(i+1)%4]) != s {
            return 0
        }
    }
    return s
}

// Linking returns the linking number of two disjoint closed polygons.
func Linking(k, l Polygon) (int, error) {
    if err := check(k, l); err != nil {
        return 0, err
    }
    sum := 0
    for i, a := range k {
        for j, c := range l {
            sum += crossing(a, k[(i+1)%len(k)], c, l[(j+1)%len(l)])
        }
    }
    return sum, nil
}
```

Hàm `check` kiểm tra rằng hai đa giác rời nhau và rằng các tọa độ không vượt quá $2^{19}$. Khi đó các hiệu không vượt quá $2^{20}$ và các định thức không vượt quá $6 \cdot 2^{60} < 2^{63}$, nên số nguyên 64 bit là đủ. Thời gian chạy tỉ lệ với tích của hai số cạnh. Lấy hai đường cong song song trên một mặt xuyến, chạy một vòng theo chiều dài và $n$ vòng theo chiều ngắn, như một đinh vít thuận tay phải. Phần kiểm thử của gói tìm được số móc nối $n$ với $n = 1, \dots, 10$, và tìm được $-n$ nếu một trong hai đường cong đổi hướng.

::: example ex:oint-whitehead (Vòng móc Whitehead)
Trong @fig:oint-crossings (c), ta đi theo $L$. Nó đi phía dưới $K$, phía trên $K$, phía trên $K$ rồi phía dưới $K$, với các dấu ghi trong hình. Hai điểm bắt chéo có $K$ ở phía trên mang các dấu $+1$ và $-1$, và hai điểm bắt chéo có $L$ ở phía trên cũng vậy. Vậy $\operatorname{lk}(K, L) = 0$. Với một đa giác ở vị trí này, chương trình cũng cho $0$. Nhưng không thể tách rời hai đường cong. Số móc nối không nhận ra điều này, và một chứng minh cần một bất biến tinh hơn bậc. Chúng tôi không trình bày chứng minh đó ở đây.
:::

*Tích phân.* Công thức hình thang cho @eq:oint-gauss là một phép kiểm tra thứ hai, với các số đã làm tròn. Với vòng móc Hopf trong @ex:oint-hopf-link, ta được:

| Số điểm trên mỗi đường cong | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- |
| Giá trị | $-1.016089793938$ | $-1.000061891856$ | $-1.000000000938$ | $-1.000000000000$ |

## Chỉ số của một trường đa thức

Cho $V = (P, Q)$ là một trường trong mặt phẳng với các hệ số nguyên, và cho $R$ là một hình chữ nhật có các đỉnh hữu tỉ. Nếu $V$ không có không điểm trên $\partial R$ thì theo @lem:oint-direction, số vòng quấn của $V$ dọc theo $\partial R$ là tổng các chỉ số của những không điểm trong $R$. Với một hình chữ nhật $R$ nhỏ quanh một không điểm, đó là chỉ số của không điểm này.

Để đếm số vòng, hãy theo dõi xem đường cong $V(\partial R)$ cắt nửa dương của trục $x$ thế nào, tức là nơi $P > 0$ và $Q = 0$. Đường cong đi lên qua nửa trục này nếu $Q$ đổi từ âm sang dương, và lần cắt này được tính là $+1$. Một lần đổi dấu theo chiều ngược lại được tính là $-1$. Vậy ta chia $\partial R$ thành các đoạn sao cho trên mỗi đoạn, $P$ hoặc $Q$ giữ nguyên một dấu. Khi đó
$$ 2 \cdot (\text{số vòng quấn}) = \sum_{\text{các đoạn có } P > 0} \bigl( \operatorname{sign} Q(\text{cuối}) - \operatorname{sign} Q(\text{đầu}) \bigr) . $$ {#eq:oint-half-turns}
Trên một dãy đoạn liên tiếp có $P > 0$, các số hạng ở giữa của tổng khử lẫn nhau. Ở hai đầu của dãy đoạn này, $Q$ khác $0$, vì đoạn kế tiếp ở đó là một đoạn mà trên đó $Q$ giữ nguyên một dấu.

*Khi nào một đa thức giữ nguyên một dấu trên một đoạn?* Hãy viết nó theo tham số $t \in [0, 1]$ dưới dạng $\sum_i b_i \binom{n}{i} t^i (1 - t)^{n-i}$. Nếu mọi hệ số $b_i$ đều dương thì đa thức dương. Thuật toán de Casteljau cho các hệ số ứng với hai nửa của đoạn, chỉ bằng các phép cộng và phép chia cho $2$. Khi ta chia đôi liên tiếp, các hệ số tiến gần đến các giá trị trên những đoạn nhỏ. Vậy nếu $V \neq \mathbf{0}$ trên $\partial R$ thì việc tìm kiếm kết thúc.

::: algorithm alg:oint-planar-index (Số vòng quấn của một trường đa thức)
Đầu vào: các đa thức $P$, $Q$ với hệ số nguyên, và một hình chữ nhật có các đỉnh hữu tỉ.

1. Với mỗi cạnh, theo chiều ngược chiều kim đồng hồ, tính các hệ số $b_i$ của $P$ và của $Q$ trên cạnh này dưới dạng phân số.
2. Nếu mọi $b_i$ của $P$ đều dương, trả về $\operatorname{sign} Q(1) - \operatorname{sign} Q(0)$. Nếu chúng đều âm, hoặc nếu mọi $b_i$ của $Q$ có cùng một dấu, trả về $0$.
3. Trong các trường hợp còn lại, chia đôi đoạn, áp dụng bước 2 cho cả hai nửa, rồi cộng các kết quả. Sau quá nhiều bước, báo rằng $V$ có một không điểm trên biên hoặc ở gần biên.

Đầu ra: một nửa của tổng lấy theo bốn cạnh.
:::

```go file=examples/G9/index/planar.go region=planar
// Winding returns the winding number of the field (p, q) along the boundary
// of the box, counterclockwise. If the field has finitely many zeros in the
// box and none on its boundary, this is the sum of their indices.
func Winding(p, q Poly, b Box) (int, error) {
    corners := [5][2]*big.Rat{{b.X0, b.Y0}, {b.X1, b.Y0}, {b.X1, b.Y1}, {b.X0, b.Y1}, {b.X0, b.Y0}}
    sum := 0
    for i := 0; i < 4; i++ {
        n := max(p.degree(), q.degree())
        s, err := halfTurns(p.side(corners[i], corners[i+1], n), q.side(corners[i], corners[i+1], n), 0)
        if err != nil {
            return 0, err
        }
        sum += s
    }
    return sum / 2, nil
}

// halfTurns adds the changes of the sign of q over the parts of a segment on
// which p is positive. The arguments are Bernstein coefficients.
func halfTurns(p, q []*big.Rat, depth int) (int, error) {
    if s := oneSign(p); s > 0 {
        return q[len(q)-1].Sign() - q[0].Sign(), nil
    } else if s < 0 || oneSign(q) != 0 {
        return 0, nil
    }
    if depth == MaxDepth {
        return 0, ErrZero
    }
    p0, p1 := halves(p)
    q0, q1 := halves(q)
    s0, err := halfTurns(p0, q0, depth+1)
    if err != nil {
        return 0, err
    }
    s1, err := halfTurns(p1, q1, depth+1)
    return s0 + s1, err
}

// oneSign returns 1 or -1 if all coefficients have this sign, and else 0.
func oneSign(c []*big.Rat) int {
    s := c[0].Sign()
    for _, x := range c {
        if x.Sign() != s {
            return 0
        }
    }
    return s
}

// halves is the algorithm of de Casteljau for the parameter 1/2.
func halves(c []*big.Rat) (left, right []*big.Rat) {
    n := len(c)
    row := append([]*big.Rat{}, c...)
    left, right = make([]*big.Rat, n), make([]*big.Rat, n)
    half := big.NewRat(1, 2)
    for k := 0; k < n; k++ {
        left[k], right[n-1-k] = row[0], row[n-1-k]
        for i := 0; i < n-1-k; i++ {
            m := new(big.Rat).Add(row[i], row[i+1])
            row[i] = m.Mul(m, half)
        }
    }
    return left, right
}
```

Với $z^k$ và $\bar{z}^k$, $k \leq 5$, phần kiểm thử của gói tìm được các chỉ số trong @ex:oint-powers, trên một hình chữ nhật không đối xứng. Nó cũng tìm được chỉ số $0$ của $(x^2, y)$.

::: example ex:oint-cubic (Chín không điểm)
Trường $(x^3 - x, \, y^3 - y)$ có chín không điểm $(x, y)$ với $x, y \in \{-1, 0, 1\}$. Đạo hàm là ma trận chéo với các phần tử $3x^2 - 1$ và $3y^2 - 1$. Vậy chỉ số là $1$ tại tâm và tại bốn đỉnh, và là $-1$ tại bốn điểm còn lại. Chương trình tìm được đúng chín số này từ các hình vuông nhỏ, và tổng của chúng là $1$. Trên biên của hình vuông $[-2, 2]^2$, trường hướng ra ngoài, và ở đó chương trình cũng tìm được số vòng quấn $1$.
:::

::: check chk:oint-computing
1. Đổi hướng của cả hai đường cong trong @fig:oint-crossings (a). Dấu mới là gì? Nếu bạn chỉ đổi một hướng, hoặc nhìn điểm bắt chéo từ bên dưới thì sao?
2. Tại sao số điểm bắt chéo giữa hai đường cong đóng trong một sơ đồ là số chẵn?
3. Trong bước 2 của @alg:oint-planar-index, cả $P$ và $Q$ đều dương trên một đoạn. Đoạn đó đóng góp bao nhiêu, và tại sao điều này đúng?
:::
