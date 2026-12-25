---
title: Phân bố đối hợp
source: content/G4-manifolds/11-frobenius/02-frb-involutive.md
source_hash: "3d27a715"
translator: agent
reviewed_by: ""
---

Các mặt phẳng nằm ngang có khung $\partial/\partial x$, $\partial/\partial y$, và móc của hai trường này bằng $0$. Các mặt phẳng $\ker(dz - y \, dx)$ có khung $X$, $Y$ của @eq:frb-contact-frame. Theo @eq:vff-bracket-coordinates, $[X, Y] = DY \, X - DX \, Y = -\partial/\partial z$, vì $Y$ là hằng và $X$ tăng thêm $\partial/\partial z$ dọc theo $Y$. Móc chỉ ra khỏi các mặt phẳng. Mục này chỉ ra rằng đây chính là vật cản.

## Các đa tạp tích phân

::: definition def:frb-integral-manifold (Đa tạp tích phân)
Cho $\mathcal{D}$ là một phân bố trên $M$. Một **đa tạp tích phân** của $\mathcal{D}$ là một đa tạp con dìm $S \subseteq M$ (@def:sie-immersed-submanifold) với $T_pS = \mathcal{D}_p$ tại mỗi $p \in S$.
:::

::: lean def:frb-integral-manifold
:::

Ở đây $T_pS$ là ảnh của không gian tiếp xúc của $S$ qua vi phân của phép bao hàm. Các mặt phẳng $z = c$ là các đa tạp tích phân của $\ker dz$, và các mặt cầu tâm $0$ là các đa tạp tích phân của các mặt phẳng $p^\perp$. Với một trường đường thẳng, ảnh của các đường cong tích phân của một khung địa phương là các đa tạp tích phân.

::: definition def:frb-integrable (Phân bố khả tích)
Một phân bố $\mathcal{D}$ trên $M$ là một **phân bố khả tích** khi mỗi điểm của $M$ nằm trên một đa tạp tích phân của $\mathcal{D}$.
:::

::: lean def:frb-integrable
:::

::: definition def:frb-involutive (Phân bố đối hợp)
Một phân bố $\mathcal{D}$ trên $M$ là **đối hợp** khi với mỗi tập mở $U$ và hai trường bất kỳ $X$, $Y$ nằm trong $\mathcal{D}$ trên $U$, móc $[X, Y]$ nằm trong $\mathcal{D}$ trên $U$.
:::

::: lean def:frb-involutive
:::

Chỉ cần kiểm tra một khung địa phương $X_1, \dots, X_k$ gần mỗi điểm. Mỗi trường nằm trong $\mathcal{D}$ có dạng $\sum_i f^i X_i$ gần điểm đó. Theo phần 3 của @thm:vff-bracket-jacobi,
$$ [f X_i, g X_j] = fg \, [X_i, X_j] + f \, (X_i g) \, X_j - g \, (X_j f) \, X_i , $$
và hai số hạng cuối nằm trong $\mathcal{D}$. Vậy $\mathcal{D}$ là đối hợp khi mỗi $[X_i, X_j]$ nằm trong $\mathcal{D}$. Với các mặt phẳng $\ker(dz - y \, dx)$, móc $-\partial/\partial z$ không nằm trong đó, nên chúng không đối hợp. Với các mặt phẳng $p^\perp$, móc của các trường quay là các trường quay, theo @eq:vff-rotation-brackets, nên chúng đối hợp.

::: theorem thm:frb-integrable-involutive (Khả tích suy ra đối hợp) {lean="none: thư viện này có phân bố, đa tạp tích phân và phân bố đối hợp, nhưng không có kết quả này"}
Mỗi phân bố khả tích đều đối hợp.
:::

::: proof
Cho $X$ và $Y$ nằm trong $\mathcal{D}$ trên $U$, cho $p \in U$, và cho $S$ là một đa tạp tích phân đi qua $p$ với phép bao hàm $\iota$. Theo định lý hạng (@thm:sie-rank-theorem), có các bản đồ $(V, (s^i))$ của $S$ tại $p$ và $(W, (x^i))$ của $M$ tại $p$ trong đó $\iota(s^1, \dots, s^k) = (s^1, \dots, s^k, 0, \dots, 0)$. Thu nhỏ chúng sao cho $\iota(V) \subseteq U \cap W$.

Trên $\iota(V)$, trường $X$ tiếp xúc với $S$, nên các thành phần $X^{k+1}, \dots, X^n$ của nó bằng $0$ ở đó. Vậy $\tilde{X} = \sum_{i \le k} X^i(s, 0) \, \partial/\partial s^i$ là một trường trơn trên $V$ với $d\iota(\tilde{X}) = X \circ \iota$. Tức là $\tilde{X}$ liên hệ $\iota$ với $X$, và tương tự có một $\tilde{Y}$ liên hệ $\iota$ với $Y$. Theo phần 4 của @thm:vff-bracket-jacobi, $[\tilde{X}, \tilde{Y}]$ liên hệ $\iota$ với $[X, Y]$. Vậy $[X, Y]_p = d\iota_p\big( [\tilde{X}, \tilde{Y}]_p \big) \in T_pS = \mathcal{D}_p$.
:::

Vậy các mặt phẳng $\ker(dz - y \, dx)$ không có đa tạp tích phân nào đi qua bất kỳ điểm nào, điều mà @sec:frb-plane-fields đã chứng minh bằng tay. @fig:frb-bracket-gap so sánh hai trường hợp bằng độ hở của bốn dòng của @prop:vff-bracket-gap. Với khung tiếp xúc, bốn dòng xuất phát từ $0$ cho đúng $(0, 0, -t^2) = t^2 [X, Y]$.

::: figure fig:frb-bracket-gap {fig=g4-frb-bracket-gap width=1.0}
Độ hở của bốn dòng. (a) Các trường quay $L_z$ và $L_x$ nằm trong các mặt phẳng $p^\perp$. Bốn dòng của chúng xuất phát từ một điểm của mặt cầu đơn vị thì ở lại trên mặt cầu, và độ hở gần như tiếp xúc với mặt cầu. (b) Các trường $X$ và $Y$ của @eq:frb-contact-frame. Các dòng của $X$, $Y$, $-X$, $-Y$ trong thời gian $t$ xuất phát từ $0$ kết thúc tại $(0, 0, -t^2)$, ngay bên dưới điểm xuất phát và nằm ngoài mọi mặt đi qua $0$ tiếp xúc với $X$ và $Y$.
:::

## Phép thử bằng các dạng

::: proposition prop:frb-form-criterion (Tiêu chuẩn bằng các dạng) {lean="none: phát biểu dùng đạo hàm ngoài trên đa tạp, mà thư viện này chưa định nghĩa"}
Cho $M$ có số chiều $n \ge 2$, và cho $\theta$ là một $1$-dạng trên $M$ không triệt tiêu ở đâu. Khi đó $\ker\theta$ là đối hợp khi và chỉ khi $\theta \wedge d\theta = 0$. Điều này đúng khi và chỉ khi, gần mỗi điểm, $d\theta = \beta \wedge \theta$ với một $1$-dạng $\beta$.
:::

::: proof
Cho $X$ và $Y$ nằm trong $\ker\theta$. Theo công thức bất biến @eq:dfm-invariant-formula,
$$ d\theta(X, Y) = X\big( \theta(Y) \big) - Y\big( \theta(X) \big) - \theta([X, Y]) = -\theta([X, Y]) . $$
Mỗi vectơ của $\ker\theta_p$ là giá trị tại $p$ của một trường nằm trong $\ker\theta$, một tổ hợp với hệ số hằng của khung @eq:frb-kernel-frame. Vậy $\ker\theta$ là đối hợp khi và chỉ khi $d\theta_p$ triệt tiêu trên $\ker\theta_p \times \ker\theta_p$ tại mỗi $p$.

Phần còn lại là đại số tuyến tính tại một điểm. Chọn một cơ sở $e_1, \dots, e_n$ của $T_pM$ với $e_1, \dots, e_{n-1}$ nằm trong $\ker\theta_p$, và cho $e^1, \dots, e^n$ là cơ sở đối ngẫu, được co giãn sao cho $\theta_p = e^n$. Viết
$$ d\theta_p = \sum_{i < j < n} c_{ij} \, e^i \wedge e^j + \sum_{i < n} b_i \, e^i \wedge e^n . $$
Khi đó $d\theta_p$ triệt tiêu trên $\ker\theta_p$ đúng khi mọi $c_{ij} = 0$. Ngoài ra $\theta_p \wedge d\theta_p = \sum_{i < j < n} c_{ij} \, e^n \wedge e^i \wedge e^j$, và các $3$-đối vectơ này độc lập. Vậy $\theta \wedge d\theta = 0$ tại $p$ đúng khi mọi $c_{ij} = 0$. Khi đó $d\theta = \beta \wedge \theta$ với $\beta = \sum b_i e^i$, và dùng một khung địa phương thay cho một cơ sở thì $\beta$ trơn. Ngược lại, $d\theta = \beta \wedge \theta$ cho $\theta \wedge d\theta = 0$.
:::

Trên một đa tạp $3$ chiều, $\theta \wedge d\theta$ là một bội của một dạng thể tích trong một bản đồ, nên phép thử là một phương trình.

::: definition def:frb-contact-form (Dạng tiếp xúc) {lean="none: định nghĩa dùng đạo hàm ngoài trên đa tạp, mà thư viện này chưa định nghĩa"}
Một $1$-dạng $\theta$ trên một đa tạp $3$ chiều là một **dạng tiếp xúc** khi $\theta \wedge d\theta \ne 0$ tại mỗi điểm. Khi đó trường mặt phẳng $\ker\theta$ của nó là một **cấu trúc tiếp xúc**.
:::

Theo chứng minh của @prop:frb-form-criterion, một cấu trúc tiếp xúc xa tính đối hợp nhất có thể, vì $d\theta(X, Y) = -\theta([X, Y])$ tại mỗi điểm. Không có hai trường nào trong $\ker\theta$ có móc nằm trong $\ker\theta$ tại một điểm mà ở đó chúng độc lập. Trên một đa tạp có số chiều $2m + 1$, điều kiện là $\theta \wedge (d\theta)^m \ne 0$.

::: proposition prop:frb-contact (Các mặt phẳng của cấu trúc tiếp xúc) {lean="none: thư viện này chưa phát biểu kết quả này"}
$1$-dạng $\theta = dz - y \, dx$ trên $\mathbb{R}^3$ là một dạng tiếp xúc, với $\theta \wedge d\theta = dx \wedge dy \wedge dz$. Vậy $\ker\theta$ không đối hợp, và không có mặt nào tiếp xúc với nó gần bất kỳ điểm nào. Trường mặt phẳng $\mathcal{H}$ của @ex:frb-four-fields trên $S^3$ cũng không đối hợp.
:::

::: proof
$d\theta = -dy \wedge dx = dx \wedge dy$. Khi đó $\theta \wedge d\theta = dz \wedge dx \wedge dy - y \, dx \wedge dx \wedge dy = dx \wedge dy \wedge dz$, vì chuyển $dz$ qua hai nhân tử không làm đổi dấu. @prop:frb-form-criterion và @thm:frb-integrable-involutive cho phần còn lại đối với $\ker\theta$.

Trên $S^3$, các trường $X_2 = A\mathbf{x}$ và $X_3 = B\mathbf{x}$ là tuyến tính, với $A$ và $B$ là ma trận của phép nhân bên trái với $j$ và với $k$. Với các trường tuyến tính, $[A\mathbf{x}, B\mathbf{x}] = (BA - AB)\mathbf{x}$, theo @eq:vff-bracket-coordinates. Ở đây $BA - AB$ là phép nhân với $kj - jk = -2i$. Vậy $[X_2, X_3] = -2X_1$, trường này trực giao với $\mathcal{H}$.
:::

Phép thử là số học chính xác đối với dữ liệu đa thức, và gói `examples/G4/frobenius` chạy nó với các dạng của Chương 8.

::: algorithm alg:frb-involutive (Tính đối hợp của một trường mặt phẳng trên $\mathbb{R}^3$)
Đầu vào: một $1$-dạng $\theta$ trên $\mathbb{R}^3$ với hệ số đa thức và không triệt tiêu ở đâu; hoặc hai trường đa thức $X$, $Y$ độc lập trên một tập mở trù mật.

1. Với dạng, tính $d\theta$ và $\theta \wedge d\theta$ với hệ số nguyên chính xác.
2. Với các trường, tính $[X, Y] = DY \, X - DX \, Y$ và đa thức $\det(X, Y, [X, Y])$.

Đầu ra: đối hợp khi $\theta \wedge d\theta = 0$, hoặc khi định thức là đa thức không.
:::

```go file=examples/G4/frobenius/frobenius.go region=involutive
// PField is a vector field on R^n with polynomial components.
type PField []forms.Poly

// Bracket returns the Lie bracket [X, Y] = DY X - DX Y of two polynomial fields, with exact integer arithmetic.
func Bracket(X, Y PField) PField {
    out := make(PField, len(X))
    for i := range X {
        s := forms.Poly{}
        for j := range X {
            s = s.Add(Y[i].Deriv(j).Mul(X[j]))
            s = s.Add(X[i].Deriv(j).Mul(Y[j]).Scale(-1))
        }
        out[i] = s
    }
    return out
}

// Det3 returns the determinant of the 3 x 3 matrix with the columns X, Y and Z, a polynomial on R^3.
func Det3(X, Y, Z PField) forms.Poly {
    term := func(a, b, c forms.Poly) forms.Poly { return a.Mul(b).Mul(c) }
    d := term(X[0], Y[1], Z[2]).Add(term(Y[0], Z[1], X[2])).Add(term(Z[0], X[1], Y[2]))
    d = d.Add(term(Z[0], Y[1], X[2]).Scale(-1)).Add(term(X[0], Z[1], Y[2]).Scale(-1))
    return d.Add(term(Y[0], X[1], Z[2]).Scale(-1))
}

// FieldsInvolutive reports whether the plane field spanned by X and Y on R^3 is involutive: [X, Y] lies in the
// span of X and Y wherever they are independent, which for polynomials means that det(X, Y, [X, Y]) is 0.
func FieldsInvolutive(X, Y PField) bool {
    return len(Det3(X, Y, Bracket(X, Y))) == 0
}

// ThetaDTheta returns the 3-form theta ∧ d theta of a 1-form theta on R^3.
func ThetaDTheta(theta forms.Form) forms.Form {
    return theta.Wedge(theta.D())
}

// FormInvolutive reports whether the plane field ker theta of a nowhere zero 1-form theta on R^3 is involutive,
// by the criterion theta ∧ d theta = 0.
func FormInvolutive(theta forms.Form) bool {
    return len(ThetaDTheta(theta).C) == 0
}
```

Các phép thử xác nhận $\theta \wedge d\theta = dx \wedge dy \wedge dz$ với $\theta = dz - y \, dx$, và $[X, Y] = -\partial/\partial z$ với khung của nó. Các trường $(-y, x, 0)$ và $(-z, 0, x)$, tiếp xúc với các mặt cầu, vượt qua phép thử.

::: check chk:frb-involutive
1. Phân bố sinh bởi $\partial/\partial x$ và $\partial/\partial y + x \, \partial/\partial z$ trên $\mathbb{R}^3$ có đối hợp không?
2. Tính $\theta \wedge d\theta$ với $\theta = dz - x \, dy$.
3. Cho $f$ không triệt tiêu ở đâu. Chứng minh rằng $\theta = f \, dz$ thỏa mãn $\theta \wedge d\theta = 0$, và giải thích điều này mà không cần tính.
:::
