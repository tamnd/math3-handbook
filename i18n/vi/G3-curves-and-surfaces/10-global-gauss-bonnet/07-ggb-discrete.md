---
title: Khối đa diện và lưới tam giác
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/07-ggb-discrete.md
source_hash: "ff95d934"
translator: agent
reviewed_by: ""
---

Một hình lập phương có tám góc, và tại mỗi góc có ba hình vuông gặp nhau. Các góc của chúng cộng lại bằng $\frac{3\pi}{2}$, nhỏ hơn một vòng trọn $\frac{\pi}{2}$. Chương 6 gọi góc bị thiếu này là khuyết góc (@def:gcv-angle-defect). Tám khuyết góc của hình lập phương cộng lại bằng $8 \cdot \frac{\pi}{2} = 4\pi$, độ cong toàn phần của một mặt cầu. Mười hai góc của một khối hai mươi mặt đều, nơi năm tam giác gặp nhau, mỗi góc có khuyết góc $2\pi - \frac{5\pi}{3} = \frac{\pi}{3}$, và lại có $12 \cdot \frac{\pi}{3} = 4\pi$. @fig:ggb-descartes cho thấy cả hai. Một khối đa diện mang độ cong của nó tại các góc, và tổng giống như đối với một mặt trơn.

::: figure fig:ggb-descartes {fig=g3-ggb-descartes width=1.0}
(a) Một hình lập phương với ba hình vuông tại một góc. (b) Ba hình vuông được trải phẳng: khe hở là khuyết góc $\frac{\pi}{2}$. (c) Một khối hai mươi mặt đều với năm tam giác tại một góc. (d) Năm tam giác được trải phẳng, với khe hở $\frac{\pi}{3}$. Trong cả hai trường hợp, các khuyết góc cộng lại bằng $4\pi$.
:::

## Định lý Descartes

Với một khối đa diện lồi, [[angle-defect|khuyết góc]] tại một đỉnh $\mathbf{v}$ là $2\pi$ trừ tổng các góc tại $\mathbf{v}$ của các mặt chứa $\mathbf{v}$. Các mặt là các đa giác lồi, không chỉ là tam giác. Với một lưới tam giác, đây là @def:gcv-angle-defect. Định lý tiếp theo, **định lý Descartes về khuyết góc**, là dạng cổ nhất của định lý Gauss-Bonnet.

::: theorem thm:ggb-descartes (Định lý Descartes)
Các khuyết góc của một khối đa diện lồi cộng lại bằng $4\pi$.
:::

::: proof
Một mặt có $n_f$ cạnh là một đa giác lồi, nên các góc của nó cộng lại bằng $(n_f - 2)\pi$. Cộng trên mọi mặt. Với $\sum_f n_f = 2E$, tổng của mọi góc của các mặt là $2\pi E - 2\pi F$. Các khuyết góc cộng lại bằng $2\pi V$ trừ tổng này, tức là $2\pi(V - E + F) = 4\pi$ theo @thm:ggb-euler-polyhedra.
:::

Định lý này cổ hơn công thức Euler. Nó nằm trong một bản thảo của Descartes từ khoảng năm 1630, chỉ được biết đến qua một bản chép tay mà Leibniz làm, và được công bố hai thế kỷ sau đó [@federico1982]. @exr:ggb-euler-from-descartes chạy chứng minh theo chiều ngược lại: một chứng minh trực tiếp của định lý Descartes cho một chứng minh của công thức Euler.

Các khuyết góc không nhất thiết dương. Một khối đa diện không lồi có thể có một góc tại đó các mặt có tổng góc lớn hơn $2\pi$, một góc yên ngựa với khuyết góc âm, như các góc ở mặt trong của lỗ của một khung tranh. Mỗi góc lồi của một khối đa diện lồi có khuyết góc dương, vì các góc của các mặt tại một góc lồi cộng lại nhỏ hơn $2\pi$.

## Định lý Gauss-Bonnet rời rạc

Một lưới đóng là một tập hữu hạn các tam giác trong $\mathbb{R}^3$, cho bởi các đỉnh của chúng, sao cho mỗi cạnh nằm trong đúng hai tam giác. Khuyết góc $D_i$ tại đỉnh $\mathbf{x}_i$ của nó là $2\pi$ trừ tổng các góc của các tam giác tại $\mathbf{x}_i$.

::: theorem thm:ggb-discrete-gauss-bonnet (Định lý Gauss-Bonnet rời rạc)
Cho $M$ là một lưới đóng với $V$ đỉnh, $E$ cạnh và $F$ tam giác, và cho $D_1, \dots, D_V$ là các khuyết góc của nó. Khi đó
$$ \sum_{i=1}^{V} D_i = 2\pi(V - E + F) . $$ {#eq:ggb-discrete-gauss-bonnet}
:::

::: proof
Các góc của mỗi tam giác cộng lại bằng $\pi$, nên các góc tại mọi đỉnh cộng lại bằng $\pi F$, và $\sum_i D_i = 2\pi V - \pi F$. Mỗi tam giác có ba cạnh và mỗi cạnh nằm trong hai tam giác, nên $3F = 2E$, và $\pi F = 2\pi E - 2\pi F$. Do đó $\sum_i D_i = 2\pi V - 2\pi E + 2\pi F$.
:::

Chứng minh chỉ dài ba dòng, và nó không dùng giới hạn nào. Nó là bản song sinh rời rạc của chứng minh của @thm:ggb-gauss-bonnet-region: ở đó các góc cũng được xếp theo đỉnh, và phép đếm $3F = 2E_i + E_b$ làm nốt phần còn lại. Với các lưới của mặt của các khối đặc có $g$ lỗ dưới đây, phép đếm cho $\chi = 2 - 2g$, như với một mặt trơn giống $g$, và tổng là $4\pi(1 - g)$.

Định lý cho thấy một điều mà Chương 6 tìm thấy bằng thực nghiệm. Thương $D_i/A_i$ xấp xỉ $K$ tại một đỉnh chỉ trên các lưới có một mẫu đều đặn, nhưng tổng các $D_i$ là chính xác trên mọi lưới đóng, dù thô hay không đều đến đâu. Độ cong toàn phần của một mặt là một tính chất của hình dạng của nó như một tổng thể, và một lưới giữ được nó.

## Kiểm tra bằng máy tính

::: algorithm alg:ggb-discrete (Đặc trưng Euler và tổng khuyết góc của một lưới)
Đầu vào: một lưới, với các đỉnh $\mathbf{x}_i$ và các tam giác.

1. Với mỗi tam giác và mỗi cạnh $\{i, j\}$ trong ba cạnh của nó, viết với $i < j$, cộng $1$ vào một bộ đếm cho $\{i, j\}$.
2. Lưới là đóng nếu mọi bộ đếm bằng $2$. Số $E$ là số cạnh có bộ đếm.
3. Trả về $\chi = V - E + F$, và tổng các khuyết góc $D_i$ của @alg:gcv-discrete.
4. Với một lưới đóng, kiểm tra rằng $\lvert \sum_i D_i - 2\pi\chi \rvert$ bằng $0$ sai khác sai số làm tròn.
:::

Phép đếm ở bước 1 là một ánh xạ từ các cặp chỉ số vào các số nguyên. Mỗi cạnh được tìm thấy một lần từ mỗi tam giác trong hai tam giác của nó.

```go file=examples/G3/mesh/topology.go region=euler
// EdgeCounts returns each edge {i, j} of m, written with i < j, with the number of triangles that contain it.
func (m Mesh) EdgeCounts() map[[2]int]int {
    c := make(map[[2]int]int)
    for _, t := range m.T {
        for k := 0; k < 3; k++ {
            i, j := t[k], t[(k+1)%3]
            if i > j {
                i, j = j, i
            }
            c[[2]int{i, j}]++
        }
    }
    return c
}

// Closed reports whether every edge of m lies in exactly two triangles.
func (m Mesh) Closed() bool {
    for _, n := range m.EdgeCounts() {
        if n != 2 {
            return false
        }
    }
    return true
}

// EulerCharacteristic returns V - E + F for the vertices, edges and triangles of m.
func (m Mesh) EulerCharacteristic() int {
    return len(m.V) - len(m.EdgeCounts()) + len(m.T)
}

// DefectSum returns the sum of the angle defects of the vertices of m.
func (m Mesh) DefectSum() float64 {
    _, d, _ := m.Curvatures()
    s := 0.0
    for _, x := range d {
        s += x
    }
    return s
}
```

Để có các lưới kiểm thử cho mỗi giống, ta lấy mặt của một khối đặc làm từ các hình lập phương đơn vị. Khối đặc có ba hàng, mỗi hàng $2g + 1$ hình lập phương, và hàng giữa cứ cách một lại thiếu một hình lập phương, để lại $g$ lỗ vuông. Mỗi hình vuông trên mặt trở thành hai tam giác, được định hướng theo pháp tuyến ngoài.

```go file=examples/G3/mesh/topology.go region=genus
// Slab returns the closed mesh of the boundary of a solid made of unit cubes: the cells (i, j, 0) with
// 0 <= i < 3 and 0 <= j < 2g + 1, without the g cells (1, 2k + 1). The solid has g holes, so its boundary
// has the genus g. Each square of the boundary is cut into two triangles, oriented by the outer normal.
func Slab(g int) Mesh {
    full := func(i, j, k int) bool {
        if i < 0 || i >= 3 || j < 0 || j >= 2*g+1 || k != 0 {
            return false
        }
        return !(i == 1 && j%2 == 1)
    }
    var m Mesh
    index := make(map[[3]int]int)
    vertex := func(p [3]int) int {
        if n, ok := index[p]; ok {
            return n
        }
        index[p] = len(m.V)
        m.V = append(m.V, Vec{float64(p[0]), float64(p[1]), float64(p[2])})
        return index[p]
    }
    for i := 0; i < 3; i++ {
        for j := 0; j < 2*g+1; j++ {
            if !full(i, j, 0) {
                continue
            }
            cell := [3]int{i, j, 0}
            for a := 0; a < 3; a++ {
                for _, s := range []int{1, -1} {
                    nb := cell
                    nb[a] += s
                    if full(nb[0], nb[1], nb[2]) {
                        continue
                    }
                    // The face of the cell across the axis a, with b, c the next axes in cyclic order.
                    b, c := (a+1)%3, (a+2)%3
                    corner := func(db, dc int) int {
                        p := cell
                        if s > 0 {
                            p[a]++
                        }
                        p[b] += db
                        p[c] += dc
                        return vertex(p)
                    }
                    q := [4]int{corner(0, 0), corner(1, 0), corner(1, 1), corner(0, 1)}
                    if s < 0 {
                        q[1], q[3] = q[3], q[1]
                    }
                    m.T = append(m.T, [3]int{q[0], q[1], q[2]}, [3]int{q[0], q[2], q[3]})
                }
            }
        }
    }
    return m
}
```

Các bài kiểm thử của gói kiểm tra rằng mỗi lưới là đóng, rằng mỗi cạnh được hai tam giác của nó chạy qua một lần theo mỗi hướng, rằng $\chi = 2 - 2g$, và rằng các khuyết góc cộng lại bằng $2\pi\chi$. Kết quả:

| $g$ | $V$ | $E$ | $F$ | $\chi$ | $\sum_i D_i$ | $2\pi\chi$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 16 | 42 | 28 | 2 | 12.566370614359 | 12.566370614359 |
| 1 | 32 | 96 | 64 | 0 | 0.000000000000 | 0 |
| 2 | 48 | 150 | 100 | -2 | -12.566370614359 | -12.566370614359 |
| 3 | 64 | 204 | 136 | -4 | -25.132741228718 | -25.132741228718 |

Mỗi lỗ thêm $16$ đỉnh, $54$ cạnh và $36$ tam giác, và $16 - 54 + 36 = -2$. @fig:ggb-mesh-check cho thấy bốn lưới cùng các tổng của chúng. Các bài kiểm thử cũng kiểm tra các lưới mặt xuyến của Chương 6, ở đó $\chi = 0$ và các khuyết góc cộng lại bằng $0$ với cả hai kiểu đường chéo, và khối hai mươi mặt đều, với mười hai khuyết góc bằng $\frac{\pi}{3}$.

::: figure fig:ggb-mesh-check {fig=g3-ggb-mesh-check width=1.0}
Các lưới của mặt của các khối đặc làm từ các hình lập phương đơn vị với $g = 0, 1, 2, 3$ lỗ. Các góc có khuyết góc dương được đánh dấu bằng chấm sẫm, và các góc có khuyết góc âm bằng chấm nhạt. Dưới mỗi lưới là $V - E + F$ và tổng các khuyết góc của nó, $\chi = 2 - 2g$ và $2\pi\chi$.
:::

::: pitfall pit:ggb-mesh-not-closed
Định lý rời rạc cần mọi cạnh nằm trong đúng hai tam giác. Một lưới có một lỗ thủng, hoặc một lưới trong đó hai bản sao của một đỉnh không được gộp lại, phá vỡ phép đếm $3F = 2E$, và khi đó tổng các khuyết góc không cho biết điều gì. Nếu một tệp lưu mỗi tam giác cùng ba đỉnh riêng của nó, hãy gộp các đỉnh bằng nhau trước. Bước 2 của @alg:ggb-discrete phát hiện cả hai lỗi.
:::

::: check chk:ggb-discrete
1. Tìm khuyết góc tại một góc của một khối bát diện đều và của một khối mười hai mặt đều, có các mặt là các ngũ giác đều, và kiểm tra @thm:ggb-descartes.
2. Một lưới đóng chỉ có các đỉnh tại đó sáu tam giác gặp nhau, mỗi tam giác là một tam giác đều. Đặc trưng Euler của nó bằng bao nhiêu?
3. Vì sao mỗi lỗ của khối đặc trong bảng thêm $16$ đỉnh?
:::
