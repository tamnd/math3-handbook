---
title: "Đếm chính xác"
source: content/G9-differential-topology/03-intersection-mod-2/07-mint-computing.md
source_hash: "9400dfdf"
translator: agent
reviewed_by: ""
---

Máy tính lưu một mặt dưới dạng một danh sách các tam giác. Một điểm cho trước có nằm bên trong không? Tính chẵn lẻ của số giao điểm với một tia cho câu trả lời, nhưng một tia đi qua một cạnh hay một đỉnh làm hỏng phép đếm. Mục này làm cho phép đếm chính xác và cho thấy cách tránh các tia xấu mà không cần tìm kiếm.

## Một điểm và một lưới

Một *lưới* là một danh sách hữu hạn các tam giác trong $\mathbb{R}^3$, mỗi tam giác có ba đỉnh không thẳng hàng. Lưới là *đóng* nếu mỗi cạnh thuộc về một số chẵn tam giác. Hai cạnh chỉ được coi là bằng nhau nếu chúng có cùng hai đầu mút. Các tam giác có thể cắt nhau. Cho $\mathbf{y}$ là một điểm không nằm trên tam giác nào. Ta gọi một hướng $\mathbf{v}$ là *tốt* đối với $\mathbf{y}$ nếu tia $\mathbf{y} + s\mathbf{v}$, $s > 0$, không gặp cạnh nào. Các hướng xấu nằm trên hữu hạn mặt phẳng đi qua $\mathbf{0}$.

::: proposition prop:mint-mesh (Các tia tốt cho cùng kết quả) {lean="none: Mathlib không có lưới tam giác"}
Cho $\mathbf{y}$ là một điểm không nằm trên tam giác nào của một lưới đóng.

1. Xét một tia từ $\mathbf{y}$ theo một hướng tốt. Số tam giác mà tia này gặp có tính chẵn lẻ như nhau với mọi hướng tốt.
2. Cho lưới nhận được từ một ánh xạ liên tục $f \colon X \to \mathbb{R}^3$ của một mặt compact $X$ không có biên, với một phép tam giác phân trơn, sao cho $f$ là afin trên mỗi tam giác của $X$. Khi đó tính chẵn lẻ này là $W_2(f, \mathbf{y})$.
:::

::: proof
1. Cho $\mathbf{v}_0$ và $\mathbf{v}_1$ là các hướng tốt. Với mỗi hướng $\mathbf{w}$ và $i = 0, 1$, gọi $E_i$ là mặt phẳng đi qua $\mathbf{y}$ và chứa các hướng $\mathbf{v}_i$ và $\mathbf{w}$. Hầu hết mọi $\mathbf{w}$ đều tốt và có một tính chất thứ hai: $E_i$ không chứa đỉnh nào của lưới, trừ các đỉnh nằm trên đường thẳng $\mathbf{y} + \mathbb{R}\mathbf{v}_i$. Các đỉnh này nằm phía sau $\mathbf{y}$, vì $\mathbf{v}_i$ là hướng tốt. Trong $E_i$, quay tia từ $\mathbf{v}_i$ đến $\mathbf{w}$ qua góc nhỏ hơn $\pi$. Tia không gặp đỉnh nào. Nó chỉ gặp một cạnh tại những thời điểm riêng lẻ, và khi đó cạnh đi xuyên qua mặt phẳng $E_i$.

Xét một thời điểm như vậy và một tam giác $T$ có một cạnh gặp tia tại thời điểm đó. Nếu mặt phẳng của $T$ không chứa $\mathbf{y}$ thì $T \cap E_i$ là một đoạn thẳng bắt đầu tại cạnh này và rời khỏi tia về một phía. Vậy tia gặp $T$ ở một phía của thời điểm này mà không gặp ở phía kia, và $T$ có đúng một cạnh gặp tia. Nếu mặt phẳng của $T$ chứa $\mathbf{y}$ thì $T \cap E_i$ nằm trên tia và nối hai cạnh của $T$, còn các tia ngay trước và ngay sau đó không gặp $T$. Vậy theo modulo $2$, độ thay đổi là số các cặp gồm một cạnh gặp tia và một tam giác có cạnh đó. Số này là số chẵn, vì lưới là đóng.

2. Cho $\mathbf{v}$ là một hướng tốt. Ở gần mỗi điểm của $X$ có ảnh nằm trên tia, $f$ là afin và hoành với tia, vì tia không gặp tam giác nào có mặt phẳng chứa tia. Vậy hướng $u$ trong @def:mint-winding-number trơn ở gần $u^{-1}(\mathbf{v})$ và chính quy ở đó, và số điểm là số tam giác mà tia gặp.
:::

Tập mà trên đó tính chẵn lẻ là $1$ gọi là *phần bên trong* của một lưới đóng. @fig:mint-ray cho thấy một tia tốt và một tia xấu đối với một đa giác trong mặt phẳng.

::: figure fig:mint-ray {fig=g9-mint-ray width=0.8}
Một đa giác và một điểm $\mathbf{y}$ ở bên trong. Tia tốt gặp ba cạnh. Tia nằm ngang đi qua hai đỉnh, và nếu ta đếm các cạnh đóng mà nó gặp thì tính chẵn lẻ là sai. Tia nét đứt nhận được khi đẩy tia nằm ngang đi một góc nhỏ.
:::

Làm sao để tìm một hướng tốt? Lấy $\mathbf{v}(\varepsilon) = (1, \varepsilon, \varepsilon^2)$. Một cạnh có hai đầu $\mathbf{y} + \mathbf{a}$ và $\mathbf{y} + \mathbf{b}$ chỉ có thể làm hỏng tia nếu $\det(\mathbf{a}, \mathbf{b}, \mathbf{v}(\varepsilon)) = 0$. Với $\mathbf{n} = \mathbf{a} \times \mathbf{b}$, định thức này là
$$ \det(\mathbf{a}, \mathbf{b}, \mathbf{v}(\varepsilon)) = n_0 + n_1\varepsilon + n_2\varepsilon^2 . $$ {#eq:mint-push}
Nếu $\mathbf{n} \neq \mathbf{0}$, định thức khác $0$ với mọi $\varepsilon > 0$ đủ nhỏ, và dấu của nó là dấu của $n_i$ đầu tiên khác $0$. Nếu $\mathbf{n} = \mathbf{0}$, cạnh nằm trên một đường thẳng đi qua $\mathbf{y}$, và với $\varepsilon > 0$ đủ nhỏ, tia không nằm trên đường thẳng này. Vậy $\mathbf{v}(\varepsilon)$ là hướng tốt với mọi $\varepsilon > 0$ đủ nhỏ, và ta không bao giờ cần một giá trị cụ thể của $\varepsilon$.

::: algorithm alg:mint-ray-parity (Điểm có nằm bên trong không?)
Đầu vào: một lưới đóng và một điểm $\mathbf{y}$, mọi tọa độ là số nguyên.

1. Với mỗi tam giác, tịnh tiến để $\mathbf{y}$ về $\mathbf{0}$. Gọi $\mathbf{a}, \mathbf{b}, \mathbf{c}$ là các đỉnh. Nếu $\mathbf{0}$ nằm trong tam giác, hãy dừng: điểm nằm trên lưới.
2. Gọi $d$ là dấu của $\det(\mathbf{a}, \mathbf{b}, \mathbf{c})$. Nếu $d = 0$, tia không cắt tam giác.
3. Tính các dấu của @eq:mint-push cho $(\mathbf{a}, \mathbf{b})$, $(\mathbf{b}, \mathbf{c})$ và $(\mathbf{c}, \mathbf{a})$. Tia cắt tam giác khi và chỉ khi cả ba dấu đều là $d$.
4. Điểm nằm bên trong khi và chỉ khi số tam giác bị cắt là số lẻ.
:::

Bước 3 là quy tắc Cramer. Nếu $d \neq 0$ và $\mathbf{v} = \alpha\mathbf{a} + \beta\mathbf{b} + \gamma\mathbf{c}$ thì $\det(\mathbf{a}, \mathbf{b}, \mathbf{v}) = \gamma\det(\mathbf{a}, \mathbf{b}, \mathbf{c})$, tương tự với hai cặp còn lại, và tia gặp tam giác khi và chỉ khi $\alpha, \beta, \gamma > 0$. Thời gian chạy tuyến tính theo số tam giác. Với các tọa độ không vượt quá $2^{19}$, các hiệu không vượt quá $2^{20}$ và các định thức không vượt quá $6 \cdot 2^{60} < 2^{63}$, nên số nguyên 64 bit là đủ và không có gì bị làm tròn.

```go file=examples/G9/intersection/mesh.go region=ray
// side returns the sign of det(a, b, v) for the direction v = (1, e, e*e),
// for all small e > 0. With n = a x b the determinant is n0 + n1 e + n2 e e,
// so the first coordinate of n that is not 0 decides.
func side(a, b Vec) int {
    for _, x := range a.cross(b) {
        if x != 0 {
            return sign(x)
        }
    }
    return 0
}

// crossed reports whether the ray from the origin in the direction
// (1, e, e*e) crosses the triangle abc, for all small e > 0.
func crossed(a, b, c Vec) bool {
    d := sign(a.cross(b).dot(c))
    return d != 0 && side(a, b) == d && side(b, c) == d && side(c, a) == d
}

// Inside returns the number modulo 2 of the triangles that the ray from y
// crosses. For a closed mesh this is the winding number modulo 2 at y.
func (m Mesh) Inside(y Vec) (bool, error) {
    odd := false
    for _, t := range m {
        if !(y.fits() && t[0].fits() && t[1].fits() && t[2].fits()) {
            return false, ErrSize
        }
        a, b, c := t[0].sub(y), t[1].sub(y), t[2].sub(y)
        if onTriangle(a, b, c) {
            return false, ErrOnMesh
        }
        if crossed(a, b, c) {
            odd = !odd
        }
    }
    return odd, nil
}
```

Phần kiểm thử của gói so sánh chương trình với câu trả lời chính xác cho một hình lập phương và cho một vành vuông gồm tám hình lập phương, vốn là một mặt xuyến, tại $1000$ điểm. Các tọa độ là các số nguyên nhỏ, nên nhiều tia theo hướng $(1, 0, 0)$ đi qua các cạnh và các đỉnh.

## Hai vòng trên mặt xuyến

Phép đẩy đó cũng dùng được để xác định các giao điểm của hai đa giác đóng trên $T^2 = \mathbb{R}^2/\mathbb{Z}^2$.

::: algorithm alg:mint-torus-parity (Các giao điểm trên mặt xuyến)
Đầu vào: hai đa giác đóng $P$ và $Q$ trên mặt xuyến, cho bởi các đỉnh trong mặt phẳng, trong đó đỉnh cuối là đỉnh đầu cộng với lớp $(a, b)$ hoặc $(c, d)$.

1. Với mỗi cạnh của $P$ và mỗi cạnh của $Q$, liệt kê các phép tịnh tiến theo $\mathbb{Z}^2$ mà sau đó hai cạnh có thể gặp nhau.
2. Đẩy cạnh của $Q$ đi $(\varepsilon, \varepsilon^2)$. Đếm một giao điểm nếu với mọi $\varepsilon > 0$ đủ nhỏ, hai đầu của mỗi cạnh nằm ở hai phía khác nhau của đường thẳng chứa cạnh kia.
3. Tính chẵn lẻ của kết quả đếm là $I_2(P, Q)$.
:::

Với $\varepsilon > 0$ đủ nhỏ, sau phép đẩy không có đỉnh nào của đa giác này nằm trên đa giác kia, nên mọi giao điểm đều hoành. Một đa giác là một ánh xạ trơn sau khi ta đổi tham số sao cho chuyển động chậm dần và dừng lại tại mỗi đỉnh, và phép đẩy là một đồng luân. Vậy kết quả đếm có cùng tính chẵn lẻ với @eq:mint-two-maps, và theo @prop:mint-torus-loops, đó là $ad - bc$ modulo $2$.

```go file=examples/G9/intersection/torus.go region=torus
// turn returns the sign of det(d, w + k t) for t = (e, e*e) and all small
// e > 0. The determinant is d0 w1 - d1 w0 - k d1 e + k d0 e e.
func turn(d, w Point, k int64) int {
    for _, x := range []int64{d[0]*w[1] - d[1]*w[0], -k * d[1], k * d[0]} {
        if x != 0 {
            return sign(x)
        }
    }
    return 0
}

// meet reports whether the segment pq crosses the segment rs, moved by
// (e, e*e), for all small e > 0.
func meet(p, q, r, s Point) bool {
    d, f := minus(q, p), minus(s, r)
    return turn(d, minus(r, p), 1) != turn(d, minus(s, p), 1) &&
        turn(f, minus(p, r), -1) != turn(f, minus(q, r), -1)
}
```

Phần kiểm thử của gói đếm các giao điểm của các vòng thẳng thuộc bốn lớp trong @ex:mint-torus và tìm thấy $1, 1, 1, 1, 2, 1$, đúng các con số trong bảng. Với $200$ cặp đa giác đóng ngẫu nhiên, số giao điểm lớn hơn, và tính chẵn lẻ lần nào cũng là tính chẵn lẻ của $ad - bc$, đúng như @prop:mint-torus-loops nói.

::: check chk:mint-computing
1. @alg:mint-ray-parity trả lời gì cho một hình lập phương không có mặt trên?
2. Hai hình lập phương trùng nhau nằm trong cùng một danh sách lưới. Những điểm nào nằm bên trong?
3. Hãy tính dấu của @eq:mint-push với $\mathbf{a} = (1, 0, 0)$ và $\mathbf{b} = (2, 0, 1)$.
:::
