---
title: Vẽ hình bằng máy tính
source: content/G2-classical-geometry/11-disc-half-plane/07-pdh-compute.md
source_hash: "c3587d61"
translator: agent
reviewed_by: ""
---

Các hình của chương này được vẽ từ một vài công thức: phép nghịch đảo qua một bộ ba, đường thẳng qua hai điểm và khoảng cách. Gói examples/G2/disc chứa các công thức đó bằng Go, cùng với gói examples/G2/hyper của Chương 10 cho hyperboloid. Các phép kiểm thử của nó kiểm tra rằng hyperboloid, đĩa và nửa mặt phẳng cho cùng các khoảng cách.

## Phép nghịch đảo qua một bộ ba

Một đường tròn suy rộng được lưu dưới dạng bộ ba $(A, B, C)$ của nó, nên đường tròn và đường thẳng không cần tách thành các trường hợp riêng. Công thức của @sec:pdh-inversion cho cùng lúc phép nghịch đảo và phép phản xạ.

::: algorithm alg:pdh-inversion (Phép nghịch đảo qua một đường tròn suy rộng)
1. cho bộ ba $(A, B, C)$ và một điểm $z$, đặt $w = \overline{z}$
2. tính mẫu số $A w + \overline{B}$; nếu nó bằng $0$, thì $z$ là tâm và ảnh là $\infty$
3. trả về $-(B w + C) / (A w + \overline{B})$
:::

```go file=examples/G2/disc/disc.go region=invert
// Invert returns the image of z under the inversion in g, or under the
// reflection in g when g is a line: z -> -(B conj(z) + C)/(A conj(z) + conj(B)).
// The centre of a circle goes to infinity, returned as cmplx.Inf().
func Invert(g GCircle, z complex128) complex128 {
    zc := cmplx.Conj(z)
    den := complex(g.A, 0)*zc + cmplx.Conj(g.B)
    if den == 0 {
        return cmplx.Inf()
    }
    return -(g.B*zc + complex(g.C, 0)) / den
}

// Value returns A|z|^2 + conj(B) z + B conj(z) + C, which is zero exactly on g.
func (g GCircle) Value(z complex128) float64 {
    return g.A*real(z*cmplx.Conj(z)) + 2*real(cmplx.Conj(g.B)*z) + g.C
}
```

Hàm Value cho vế trái $A|z|^2 + \overline{B} z + B \overline{z} + C$, mà các phép kiểm thử dùng để kiểm tra một điểm có nằm trên một đường tròn hay không. Chúng cũng kiểm tra rằng mỗi phép nghịch đảo là một phép đối hợp và nó giữ cố định mỗi đường tròn trực giao với đường tròn của nó (@thm:pdh-orthogonal-fixed).

## Đường thẳng qua hai điểm

Một đường thẳng của $\mathbb{D}$ có một bộ ba $(A, B, A)$, và điểm $z$ nằm trên nó khi
$$A (1 + |z|^2) + 2 \operatorname{Re} B \operatorname{Re} z + 2 \operatorname{Im} B \operatorname{Im} z = 0.$$
Điều này nói rằng vectơ $(A, \operatorname{Re} B, \operatorname{Im} B)$ trực giao với phép nâng $\lambda(z) = (1 + |z|^2, 2 \operatorname{Re} z, 2 \operatorname{Im} z)$. Vậy đường thẳng qua $z$ và $w$ đến từ một tích có hướng. Sai khác thừa số $1 - |z|^2$ và thứ tự các tọa độ, phép nâng là điểm $\sigma^{-1}(z)$ của hyperboloid, và tích có hướng là pháp vectơ $n$ của @prop:hyb-unique-line.

::: algorithm alg:pdh-geodesic (Đường thẳng qua hai điểm của đĩa)
1. cho hai điểm phân biệt $z$ và $w$ của $\mathbb{D}$, tính $c = \lambda(z) \times \lambda(w)$
2. trả về bộ ba $(c_1, c_2 + i c_3, c_1)$; nó là một đường kính khi $c_1 = 0$
3. để vẽ cung, lấy tâm $-B/A$ và bán kính $\sqrt{|B|^2 - A^2}/|A|$ khi $A \ne 0$, và lấy cung giữa hai điểm của đường tròn nằm trong $\mathbb{D}$
:::

```go file=examples/G2/disc/disc.go region=geodesic
// lift returns the vector (1 + |z|^2, 2 Re z, 2 Im z). A generalized circle
// with A = C passes through z when (A, Re B, Im B) is orthogonal to it.
func lift(z complex128) [3]float64 {
    return [3]float64{1 + real(z*cmplx.Conj(z)), 2 * real(z), 2 * imag(z)}
}

// Geodesic returns the line of the disc through the distinct points z and w:
// the generalized circle with A = C, orthogonal to the unit circle, whose
// vector (A, Re B, Im B) is the cross product of the lifts of z and w.
func Geodesic(z, w complex128) GCircle {
    u, v := lift(z), lift(w)
    c := hyper.Cross(hyper.Vec(u), hyper.Vec(v))
    return GCircle{c[0], complex(c[1], c[2]), c[0]}
}
```

Cùng công thức dùng được khi $z$ hoặc $w$ nằm trên đường tròn đơn vị, vì phép nâng của một điểm lý tưởng vẫn xác định. Các hình dùng nó để vẽ cả đường thẳng từ đầu mút này đến đầu mút kia.

## Phép lát

Phép lát $\{p, q\}$ được dựng từ một viên lát bằng các phép phản xạ qua các cạnh, như chứng minh của @thm:pdh-tilings dựng nó. Chương trình không biết định lý của Poincaré. Nó chỉ loại bỏ các viên lát lặp lại, mà nó tìm ra nhờ tâm của chúng.

::: algorithm alg:pdh-tiling (Phép lát bằng các phép phản xạ)
1. cho $p$ và $q$ với $1/p + 1/q < 1/2$, tính $R$ với $\cosh R = \cot(\pi/p) \cot(\pi/q)$ và đặt viên lát đầu tiên tại $0$ với các đỉnh $\tanh(R/2) e^{2\pi i k/p}$
2. cho lớp biên là danh sách các viên lát có độ sâu $k$, bắt đầu với viên lát đầu tiên
3. với mỗi viên lát của lớp biên và mỗi cạnh của nó, tính đường thẳng của cạnh bằng @alg:pdh-geodesic và nghịch đảo tâm của viên lát qua đường thẳng đó
4. nếu không có viên lát nào có tâm cách ảnh không quá $10^{-6}$, thêm viên lát đã nghịch đảo vào danh sách và vào lớp biên tiếp theo
5. lặp lại từ bước 3 với lớp biên tiếp theo, $k + 1$ lần cho độ sâu $k + 1$
:::

```go file=examples/G2/disc/disc.go region=tiling
// A Tile is a regular polygon of the tiling: its vertices and its centre.
type Tile struct {
    V      []complex128
    Centre complex128
}

// Tiling builds the tiling {p, q} of the disc, with 1/p + 1/q < 1/2, to the
// given depth. The first tile has its centre at 0. A tile of depth k + 1 is
// the reflection of a tile of depth k in one of its sides. Counts[k] is the
// number of tiles of depth at most k.
func Tiling(p, q, depth int) (tiles []Tile, counts []int) {
    coshR := 1 / (math.Tan(math.Pi/float64(p)) * math.Tan(math.Pi/float64(q)))
    rho := math.Tanh(math.Acosh(coshR) / 2) // the vertices in the disc
    first := Tile{Centre: 0}
    for k := range p {
        first.V = append(first.V, cmplx.Rect(rho, 2*math.Pi*float64(k)/float64(p)))
    }
    tiles = []Tile{first}
    counts = []int{1}
    front := tiles
    for range depth {
        var next []Tile
        for _, t := range front {
            for k := range p {
                side := Geodesic(t.V[k], t.V[(k+1)%p])
                c := Invert(side, t.Centre)
                if seen(tiles, c) {
                    continue
                }
                n := Tile{Centre: c}
                for _, v := range t.V {
                    n.V = append(n.V, Invert(side, v))
                }
                tiles = append(tiles, n)
                next = append(next, n)
            }
        }
        front = next
        counts = append(counts, len(tiles))
    }
    return tiles, counts
}

// seen reports whether a tile of the list has its centre at c.
func seen(tiles []Tile, c complex128) bool {
    for _, t := range tiles {
        if DistDisc(t.Centre, c) < 1e-6 {
            return true
        }
    }
    return false
}
```

Với $\{7, 3\}$ chương trình tìm được $1$, $8$, $29$, $85$, $232$ và $617$ viên lát ứng với các độ sâu $0$ đến $5$. Các lớp có $7$, $21$, $56$, $147$ và $385$ viên lát, tức là $7$ lần các số Fibonacci $1$, $3$, $8$, $21$, $55$. Mỗi lớp gấp khoảng $2.6$ lần lớp trước nó, và đó là sự tăng theo hàm mũ của @prop:pdh-circumference nhìn thấy trong các viên lát. Phép kiểm thử kiểm tra các số đếm này, và kiểm tra rằng mọi cạnh của mọi viên lát có cùng độ dài hyperbolic. Việc kiểm tra một viên lát lặp lại so sánh mỗi tâm mới với mọi viên lát, nên chi phí tăng như bình phương số viên lát; với vài nghìn viên lát việc này vẫn nhanh.

Các tâm gần đường tròn đơn vị cần được xử lý cẩn thận. Với hai điểm có $|z| = 1 - \varepsilon$, công thức của @prop:pdh-distance-disc tính khoảng cách hyperbolic từ $1 - |z|^2 \approx 2\varepsilon$, và một sai số làm tròn $10^{-16}$ trong $|z|^2$ là một sai số tương đối $10^{-16}/\varepsilon$ ở đó. Ở độ sâu $5$ các tâm có $\varepsilon$ lớn hơn $10^{-3}$, nên phép thử tìm viên lát lặp lại là an toàn. Với các phép lát đến độ sâu lớn, một chương trình nên lưu các viên lát dưới dạng các ma trận của $\mathrm{O}^+(2,1)$, như trong Chương 10, và chỉ chiếu khi vẽ.

::: check chk:pdh-compute
1. Tìm đường thẳng của $\mathbb{D}$ qua $0$ và $1/2$ bằng @alg:pdh-geodesic.
2. Tìm đường thẳng của $\mathbb{D}$ qua $1/2$ và $i/2$ bằng @alg:pdh-geodesic, và cho biết tâm và bán kính của nó.
:::
