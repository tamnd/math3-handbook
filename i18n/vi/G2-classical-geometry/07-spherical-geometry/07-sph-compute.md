---
title: Giải tam giác cầu bằng máy tính
source: content/G2-classical-geometry/07-spherical-geometry/07-sph-compute.md
source_hash: "2b5d5589"
translator: agent
reviewed_by: ""
---

Gói examples/G2/sphere tính các cạnh, các góc và diện tích của một tam giác từ các đỉnh của nó, và tính phép chiếu nổi. Các phép thử của nó kiểm tra tam giác một phần tám, các định lý của @sec:sph-trigonometry, và các tam giác nhỏ.

## Khoảng cách không dùng arccos

Công thức $d(x, y) = \arccos \langle x, y \rangle$ là chính xác, nhưng nó mất độ chính xác với các điểm nằm gần nhau. Với $d$ nhỏ, tích trong là $\cos d \approx 1 - d^2/2$. Gần $1$, các số kiểu float64 cách nhau khoảng $10^{-16}$, nên $d^2$ có sai số khoảng $10^{-16}$, và $d$ có sai số khoảng $10^{-8}$. Trên Trái Đất, đó là $6$ cm, và hai điểm cách nhau $1$ mm nhận khoảng cách $0$.

Với các vectơ đơn vị, $|x \times y| = \sin d$ và $\langle x, y \rangle = \cos d$, nên $d$ là góc của điểm $(\langle x, y \rangle, |x \times y|)$ của mặt phẳng. Hàm atan2 tính góc này với đầy đủ độ chính xác với mỗi $d$ trong $[0, \pi]$. Góc tại một đỉnh dùng cùng hàm đó với các pháp tuyến của @sec:sph-trigonometry.

::: algorithm alg:sph-solve (Giải một tam giác từ các đỉnh của nó)
1. với mỗi cạnh, tính độ dài của nó bằng atan2 của độ dài tích có hướng và tích trong của hai đỉnh của cạnh
2. với mỗi đỉnh $C$ với các đỉnh còn lại $A$ và $B$, tính các pháp tuyến $C \times A$ và $C \times B$
3. tính góc tại $C$ bằng atan2 của độ dài tích có hướng và tích trong của hai pháp tuyến
:::

```go file=examples/G2/sphere/sphere.go region=solve
// Dist returns the spherical distance arccos <x, y> of two points. It uses
// atan2, which keeps its precision for points that are close together.
func Dist(x, y Vec) float64 {
    return math.Atan2(Norm(Cross(x, y)), Dot(x, y))
}

// Angle returns the angle at the vertex c of the triangle abc: the angle
// between the planes through 0, c, a and through 0, c, b.
func Angle(a, b, c Vec) float64 {
    n1, n2 := Cross(c, a), Cross(c, b)
    return math.Atan2(Norm(Cross(n1, n2)), Dot(n1, n2))
}
```

Với tam giác một phần tám, hàm Solve của gói trả về ba cạnh và ba góc đều bằng $\pi/2$, với sai số $10^{-12}$. Với một tam giác không có đối xứng, phép thử kiểm tra @thm:sph-law-cosines, @thm:sph-dual-law-cosines và @thm:sph-law-sines với sai số $10^{-12}$.

::: example ex:sph-london-tokyo (Từ Luân Đôn đến Tokyo)
Luân Đôn có vĩ độ $51.5074^\circ$ N và kinh độ $0.1278^\circ$ W, và Tokyo có $35.6762^\circ$ N và $139.6503^\circ$ E. Điểm có vĩ độ $\varphi$ và kinh độ $\lambda$ là $(\cos \varphi \cos \lambda, \cos \varphi \sin \lambda, \sin \varphi)$. Chương trình cho tích trong $0.0704$ và khoảng cách $1.5003$, tức là $85.96^\circ$. Trên một mặt cầu bán kính $6371$ km, đó là $9559$ km.

Tuyến đường theo đường tròn lớn rời Luân Đôn với góc phương vị $31.7^\circ$ và lên tới vĩ độ $70.9^\circ$ N. Một con tàu giữ nguyên một hướng la bàn thì đi theo một đường tà hành. Từ Luân Đôn đến Tokyo, đường tà hành dài $11294$ km, dài hơn đường tròn lớn $18$ phần trăm. @fig:sph-navigation vẽ cả hai tuyến đường.
:::

::: figure fig:sph-navigation {fig=g2-sph-navigation width=0.5}
Các tuyến đường từ Luân Đôn đến Tokyo trên một quả địa cầu nhìn từ phía trên bắc Á. Tuyến đường theo đường tròn lớn, có màu, dài $9559$ km và lên tới vĩ độ $70.9^\circ$ N. Đường tà hành, màu đen, giữ nguyên một hướng la bàn và dài $11294$ km.
:::

## Diện tích của một tam giác

Để thử @thm:sph-girard, gói cũng tính diện tích mà không dùng định lý đó. Nó cắt tam giác $k$ lần, mỗi lần thành bốn, và cộng diện tích của $4^k$ tam giác phẳng trong $\mathbb{R}^3$ có cùng các đỉnh.

::: algorithm alg:sph-area (Diện tích của một tam giác theo hai cách)
1. theo Girard: cộng ba góc từ @alg:sph-solve và trừ đi $\pi$
2. bằng cách cắt: nếu $k = 0$, trả về một nửa độ dài của $(B - A) \times (C - A)$
3. nếu không, cắt tam giác thành bốn bằng các trung điểm của các cạnh, được đẩy ra mặt cầu, và trả về tổng của bốn diện tích với $k - 1$
:::

```go file=examples/G2/sphere/sphere.go region=area
// FlatArea cuts the triangle ABC k times into four, with the midpoints of the
// sides pushed out to the sphere, and returns the sum of the areas of the
// 4^k flat triangles with the same corners.
func FlatArea(A, B, C Vec, k int) float64 {
    if k == 0 {
        return Norm(Cross(Vec{B[0] - A[0], B[1] - A[1], B[2] - A[2]},
            Vec{C[0] - A[0], C[1] - A[1], C[2] - A[2]})) / 2
    }
    mid := func(u, v Vec) Vec { return Unit(Vec{u[0] + v[0], u[1] + v[1], u[2] + v[2]}) }
    ab, bc, ca := mid(A, B), mid(B, C), mid(C, A)
    return FlatArea(A, ab, ca, k-1) + FlatArea(ab, B, bc, k-1) +
        FlatArea(ca, bc, C, k-1) + FlatArea(ab, bc, ca, k-1)
}
```

Với tam giác một phần tám, các diện tích phẳng với $k = 0, 1, \dots, 5$ là
$$0.8660, \quad 1.3022, \quad 1.4944, \quad 1.5510, \quad 1.5658, \quad 1.5695,$$
và định lý Girard cho $\pi/2 = 1.5708$. Sai số giảm khoảng $4$ lần sau mỗi bước. Phép thử kiểm tra điều này với $k$ tới $7$.

::: check chk:sph-compute
1. Vì sao chương trình không tính góc tại $C$ bằng $\arccos$ của tích trong của các vectơ tiếp xúc?
2. Hai thành phố nằm trên xích đạo tại các kinh độ $0^\circ$ và $90^\circ$ E. Tìm khoảng cách theo đường tròn lớn và khoảng cách theo đường tà hành trên một mặt cầu bán kính $6371$ km.
3. Tam giác một phần tám được cắt một lần bằng @alg:sph-area. Chứng minh rằng tam giác phẳng ở giữa là tam giác đều, và tìm cạnh của nó.
:::
