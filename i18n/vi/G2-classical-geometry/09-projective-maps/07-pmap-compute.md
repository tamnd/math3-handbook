---
title: Ánh xạ xạ ảnh bằng máy tính
source: content/G2-classical-geometry/09-projective-maps/07-pmap-compute.md
source_hash: "333c8b4e"
translator: agent
reviewed_by: ""
---

Gói examples/G2/projective của Chương 8 tính đường thẳng nối và giao điểm trên $\mathbb{F}_p$. Mục này thêm vào đó ba thứ: ánh xạ xạ ảnh đưa bốn điểm đến bốn điểm, tỉ số kép, và một phép kiểm tra định lý Pascal. Mỗi phép tính đều chính xác, và không phép tính nào cần phép chia cho đến bước cuối.

## Ánh xạ của bốn điểm

Chứng minh của @thm:pmap-frame cho các bước sau. Ma trận của một ánh xạ xạ ảnh chỉ được xác định sai khác một thừa số, nên chương trình có thể dùng định thức thay cho thương.

::: algorithm alg:pmap-four-points (Ánh xạ xạ ảnh của bốn điểm)
1. cho một mục tiêu $q_0, q_1, q_2, q_3$, tính $d = |q_0\, q_1\, q_2|$, và $a$, $b$, $c$ là cùng định thức đó với $q_3$ thay cho $q_0$, $q_1$ hoặc $q_2$
2. nếu một trong các số $d$, $a$, $b$, $c$ bằng $0$, báo rằng ba trong các điểm nằm trên một đường thẳng
3. cho $Q$ là ma trận có các cột $a q_0$, $b q_1$, $c q_2$
4. để đưa một mục tiêu $p_0, \dots, p_3$ đến $q_0, \dots, q_3$, dựng $P$ từ các $p_i$ theo cùng cách, và trả về $Q \operatorname{adj}(P)$
:::

Theo quy tắc Cramer, $d q_3 = a q_0 + b q_1 + c q_2$. Vậy $Q$ biến $e_1$, $e_2$, $e_3$ thành các bội của $q_0$, $q_1$, $q_2$, và biến $(1, 1, 1)$ thành $d q_3$. Ma trận phụ hợp thỏa mãn $P \operatorname{adj}(P) = (\det P) I$, nên $\operatorname{adj}(P)$ là một bội của $P^{-1}$ và không cần phép nghịch đảo. Các cột của nó là tích có hướng của các cặp hàng của $P$.

```go file=examples/G2/projective/maps.go region=four-points
// FromFrame returns a matrix that maps the standard frame [1:0:0], [0:1:0],
// [0:0:1], [1:1:1] to the points q[0], q[1], q[2], q[3]. It returns false
// when three of the four points are collinear.
func (pl Plane) FromFrame(q [4]Vec) (Mat, bool) {
    // Write q[3] = (a q[0] + b q[1] + c q[2]) / d by Cramer's rule.
    d := pl.Det(Mat{q[0], q[1], q[2]})
    a := pl.Det(Mat{q[3], q[1], q[2]})
    b := pl.Det(Mat{q[0], q[3], q[2]})
    c := pl.Det(Mat{q[0], q[1], q[3]})
    if d == 0 || a == 0 || b == 0 || c == 0 {
        return Mat{}, false
    }
    // The columns are a q[0], b q[1] and c q[2].
    var m Mat
    for i := 0; i < 3; i++ {
        m[i] = [3]int{pl.mod(a * q[0][i]), pl.mod(b * q[1][i]), pl.mod(c * q[2][i])}
    }
    return m, true
}

// FourPoints returns the matrix of the projective map that sends p[i] to
// q[i] for i = 0, 1, 2, 3. It returns false unless both lists are frames.
func (pl Plane) FourPoints(p, q [4]Vec) (Mat, bool) {
    a, okA := pl.FromFrame(p)
    b, okB := pl.FromFrame(q)
    if !okA || !okB {
        return Mat{}, false
    }
    return pl.Mul(b, pl.Adj(a)), true
}
```

Cùng các bước đó trên float64 nắn thẳng một bức ảnh. Chương trình của @fig:pmap-opening đưa bốn góc của sàn nhà đến bốn góc nhìn thấy trong bức ảnh. Nghịch đảo của ánh xạ này đưa mỗi điểm của bức ảnh trở về sàn nhà, và như vậy nó biến bức ảnh thành một bản vẽ mặt bằng với các viên gạch vuông. Bạn thử việc này trong @exr:pmap-rectify.

## Tỉ số kép

Với bốn điểm của một đường thẳng, chương trình cần các định thức $|x\, y|$ của @def:pmap-cross-ratio trong một cơ sở nào đó của đường thẳng. Nó không chọn cơ sở.

::: algorithm alg:pmap-cross-ratio (Tỉ số kép của bốn điểm)
1. cho các điểm $a$, $b$, $c$, $d$ của một đường thẳng, tính $n = a \times b$, và chọn $k$ với $n_k \ne 0$
2. với các điểm $x$, $y$ của đường thẳng, dùng $(x \times y)_k$ thay cho $|x\, y|$
3. trả về $(c \times a)_k\, (d \times b)_k$ nhân với nghịch đảo của $(c \times b)_k\, (d \times a)_k$ theo môđun $p$
:::

Với $x$ và $y$ trong mặt phẳng $W$ của đường thẳng, $x \times y$ trực giao với $W$. Vậy $x \times y = |x\, y|\, m$ với một vectơ cố định $m \ne 0$, phụ thuộc vào cơ sở. Thừa số $m_k$ xuất hiện hai lần ở trên và hai lần ở dưới, nên nó triệt tiêu.

```go file=examples/G2/projective/maps.go region=cross-ratio
// CrossRatio returns (A, B; C, D) for four points on one line, with A, B, C
// distinct and D different from A. For points x, y of the line, the cross
// product x × y is |x y| n for one fixed vector n, so the coordinate k of the
// cross product with n[k] != 0 gives the determinants up to one factor.
func (pl Plane) CrossRatio(a, b, c, d Vec) int {
    n := pl.Cross(a, b)
    k := 0
    for n[k] == 0 {
        k++
    }
    det := func(x, y Vec) int { return pl.Cross(x, y)[k] }
    num := det(c, a) * det(d, b)
    den := det(c, b) * det(d, a)
    return pl.mod(pl.mod(num) * pl.inv(den))
}
```

## Định lý Pascal

Các điểm $[s^2 : st : t^2]$ của @prop:pmap-conic-parametrization cho cả $p + 1$ điểm của cônic $xz = y^2$. Mỗi cạnh của một hình lục giác là một tích có hướng, và mỗi giao điểm của hai cạnh đối nhau là thêm một tích có hướng nữa.

```go file=examples/G2/projective/maps.go region=pascal
// Pascal checks Pascal's theorem for the hexagon a[0], ..., a[5]. The side
// i joins a[i] and a[i+1]. It returns true when the three points where
// opposite sides meet are collinear.
func (pl Plane) Pascal(a [6]Vec) bool {
    side := func(i int) Vec { return pl.Cross(a[i], a[(i+1)%6]) }
    x := pl.Cross(side(0), side(3))
    y := pl.Cross(side(1), side(4))
    z := pl.Cross(side(2), side(5))
    return pl.Collinear(x, y, z)
}
```

## Các phép kiểm thử

Các phép kiểm thử kiểm tra chương trình theo các định lý của chương này.

- Với $p = 2$, $3$ và $5$, phép kiểm thử chạy qua mọi danh sách gồm bốn điểm. Bước 2 của @alg:pmap-four-points loại bỏ một danh sách khi và chỉ khi nó không phải là một mục tiêu. Số mục tiêu là $168$, $5616$ và $372000$, tức là $p^3(p^3 - 1)(p^2 - 1)$, cấp của $\mathrm{PGL}_3(\mathbb{F}_p)$. Mỗi mục tiêu là ảnh của mục tiêu chuẩn.
- Với $p = 101$, nó đưa $1000$ mục tiêu ngẫu nhiên đến các mục tiêu ngẫu nhiên và kiểm tra các ảnh.
- Với $p = 13$, nó lấy $2000$ bộ bốn điểm ngẫu nhiên trên một đường thẳng. Nó kiểm tra rằng một ánh xạ xạ ảnh ngẫu nhiên giữ nguyên tỉ số kép, và kiểm tra các quy tắc $x \mapsto 1/x$ và $x \mapsto 1 - x$ của @thm:pmap-six-values. Nó kiểm tra rằng tứ đỉnh toàn phần của một mục tiêu ngẫu nhiên cho một hàng điểm điều hòa, như trong @prop:pmap-complete-quadrilateral.
- Với $p = 7$ và $11$, nó kiểm tra định lý Pascal trên mọi hình lục giác có thứ tự gồm các điểm phân biệt của cônic: $20160$ và $665280$ hình lục giác.

::: check chk:pmap-compute
1. Trên $\mathbb{F}_5$, dùng @alg:pmap-four-points để đưa mục tiêu chuẩn đến $[1:1:0]$, $[0:1:1]$, $[1:0:1]$, $[1:1:1]$.
2. Trên $\mathbb{F}_7$, tính tỉ số kép của $[0:1]$, $[1:0]$, $[1:1]$, $[3:1]$ trên đường thẳng $\mathbf{P}^1$.
3. Vì sao phép kiểm thử Pascal không thể dùng $p = 3$? Với $p = 5$ nó sẽ kiểm tra bao nhiêu hình lục giác?
:::
