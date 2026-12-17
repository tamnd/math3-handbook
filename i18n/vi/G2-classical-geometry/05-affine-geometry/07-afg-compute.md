---
title: Ánh xạ afin bằng máy tính
source: content/G2-classical-geometry/05-affine-geometry/07-afg-compute.md
source_hash: "c0725837"
translator: agent
reviewed_by: ""
---

Gói examples/G2/affine tính toán với các điểm của mặt phẳng có tọa độ hữu tỉ, bằng các phân số chính xác của `math/big` trong Go, nên việc kiểm tra một điểm có nằm trên một đường thẳng hay không không có sai số làm tròn. Các chương trình dựa trên tích chéo
$$ (B - A) \times (C - A) = (b_1 - a_1)(c_2 - a_2) - (b_2 - a_2)(c_1 - a_1) . $$
Nó bằng hai lần diện tích có dấu của tam giác $ABC$. Nó dương khi $A$, $B$, $C$ quay ngược chiều kim đồng hồ, và bằng không khi chúng nằm trên một đường thẳng.

## Tọa độ trọng tâm

Cho $X - A = \lambda_1 (B - A) + \lambda_2 (C - A)$. Lấy tích chéo của cả hai vế với $C - A$, và của $B - A$ với cả hai vế, ta được $\lambda_1$ và $\lambda_2$, vì $v \times v = 0$. Đây là quy tắc Cramer.

::: algorithm alg:afg-barycentric (Tọa độ trọng tâm)
1. $d \gets (B - A) \times (C - A)$; nếu $d = 0$, dừng: các điểm nằm trên một đường thẳng
2. $\lambda_1 \gets (X - A) \times (C - A) / d$
3. $\lambda_2 \gets (B - A) \times (X - A) / d$
4. trả về $(1 - \lambda_1 - \lambda_2, \ \lambda_1, \ \lambda_2)$
:::

```go file=examples/G2/affine/affine.go region=barycentric
// Barycentric returns the barycentric coordinates of x with respect to the
// triangle abc. It fails when a, b and c are collinear.
func Barycentric(x, a, b, c Point) ([3]*big.Rat, error) {
    d := cross(a, b, c)
    if d.Sign() == 0 {
        return [3]*big.Rat{}, errors.New("the three points are collinear")
    }
    l1 := new(big.Rat).Quo(cross(a, x, c), d)
    l2 := new(big.Rat).Quo(cross(a, b, x), d)
    l0 := sub(sub(big.NewRat(1, 1), l1), l2)
    return [3]*big.Rat{l0, l1, l2}, nil
}
```

Ở đây `cross(a, b, c)` là $(B - A) \times (C - A)$. Theo @thm:afg-maps-basis, hàm `AffineMap` của gói kết hợp ba điểm ảnh với tọa độ trọng tâm của $X$, và các phép kiểm thử kiểm tra nó trên @ex:afg-map-triangle.

## Bao lồi trong mặt phẳng

Bao lồi của hữu hạn điểm trong mặt phẳng là một đa giác lồi. [Thuật toán chuỗi đơn điệu của Andrew]{.idx} sắp xếp các điểm từ trái sang phải và dựng biên dưới và biên trên, mỗi biên trong một lượt [@andrew1979]. Một biên ngược chiều kim đồng hồ rẽ trái tại mỗi đỉnh, nên chương trình bỏ điểm cuối của đường đi chừng nào đường đi còn rẽ phải hoặc không rẽ.

::: algorithm alg:afg-hull (Bao lồi bằng chuỗi đơn điệu)
1. sắp xếp các điểm theo $x$, và các điểm có cùng $x$ theo $y$
2. với mỗi điểm $Q$ theo thứ tự này: chừng nào đường đi còn có hai điểm $U$, $V$ ở cuối với $(V - U) \times (Q - U) \le 0$, bỏ $V$; rồi thêm $Q$ vào đường đi. Đường đi là biên dưới
3. lặp lại bước 2 với các điểm theo thứ tự ngược lại, để được biên trên
4. trả về biên dưới bỏ điểm cuối, nối tiếp bởi biên trên bỏ điểm cuối
:::

```go file=examples/G2/affine/affine.go region=hull
// Hull returns the vertices of the convex hull of the points, counterclockwise
// from the point with the least x (and then the least y). A point inside an
// edge of the hull is not a vertex.
func Hull(pts []Point) []Point {
    p := slices.Clone(pts)
    slices.SortFunc(p, func(a, b Point) int {
        if c := a.X.Cmp(b.X); c != 0 {
            return c
        }
        return a.Y.Cmp(b.Y)
    })
    if len(p) < 3 {
        return p
    }
    lower := chain(p)
    slices.Reverse(p)
    upper := chain(p)
    return append(lower[:len(lower)-1], upper[:len(upper)-1]...)
}

// chain walks through the points in order and keeps a path that turns left
// at each of its inner vertices.
func chain(p []Point) []Point {
    var h []Point
    for _, q := range p {
        for len(h) >= 2 && cross(h[len(h)-2], h[len(h)-1], q).Sign() <= 0 {
            h = h[:len(h)-1]
        }
        h = append(h, q)
    }
    return h
}
```

Mỗi điểm vào mỗi đường đi một lần và ra khỏi nó nhiều nhất một lần, nên các lượt tốn thời gian tỉ lệ với số điểm $N$, và việc sắp xếp tốn thời gian tỉ lệ với $N \log N$. Một ánh xạ afin giữ nguyên bao lồi, và một phép kiểm thử kiểm tra rằng bao lồi của ảnh qua ánh xạ của @ex:afg-map-triangle là ảnh của bao lồi. @exr:afg-helly-discs kiểm tra định lý Helly trên các hình tròn ngẫu nhiên.

::: check chk:afg-compute
1. Tính $(B - A) \times (C - A)$ với $A = (0, 0)$, $B = (2, 1)$, $C = (1, 3)$. Các điểm có quay ngược chiều kim đồng hồ không?
2. Chạy @alg:afg-barycentric bằng tay với $X = (1, 1)$ và tam giác của câu 1.
3. Với các điểm $(0, 0)$, $(1, 0)$, $(2, 0)$, $(1, 1)$, @alg:afg-hull trả về những điểm nào, và theo thứ tự nào?
:::
