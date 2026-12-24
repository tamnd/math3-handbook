---
title: Đạo hàm ngoài
source: content/G4-manifolds/08-forms-on-manifolds/04-dfm-exterior-derivative.md
source_hash: "bc9a61b7"
translator: agent
reviewed_by: ""
---

Trên một tập mở của $\mathbb{R}^n$, N2 đã định nghĩa đạo hàm ngoài bằng công thức của nó theo tọa độ (@def:exterior-derivative):
$$ d\Big( \sum_I \omega_I \, dx^I \Big) = \sum_I d\omega_I \wedge dx^I = \sum_I \sum_{j=1}^n \frac{\partial \omega_I}{\partial x^j} \, dx^j \wedge dx^I . $$ {#eq:dfm-d-coordinates}
Trên $\mathbb{R}^3$ nó cho gradient, rot và độ phân kỳ. Trên một đa tạp, ta muốn dùng cùng công thức đó trong một bản đồ, và mục này chỉ ra rằng hai bản đồ cho cùng một kết quả, bằng một mô tả của $d$ không gọi tên bản đồ nào.

## Ba ví dụ trong $\mathbb{R}^3$

Lấy $f = x^2 y + z$. Khi đó
$$ df = 2xy \, dx + x^2 \, dy + dz , \qquad d(df) = (2x - 2x) \, dx \wedge dy = 0 , $$
vì các số hạng chứa $dx \wedge dz$ và $dy \wedge dz$ có hệ số $0$. Với dạng công $-y \, dx + x \, dy$ của trường quay, $d(-y \, dx + x \, dy) = -dy \wedge dx + dx \wedge dy = 2 \, dx \wedge dy$. Với dạng $\Phi = x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ của @eq:dfm-area-form-r3,
$$ d\Phi = dx \wedge dy \wedge dz + dy \wedge dz \wedge dx + dz \wedge dx \wedge dy = 3 \, dx \wedge dy \wedge dz . $$ {#eq:dfm-d-phi}
@fig:dfm-table đặt ba phép tính này vào một bảng cùng với các phép toán của giải tích vectơ.

::: figure fig:dfm-table {fig=g4-dfm-table width=1.0}
Đạo hàm ngoài trên $\mathbb{R}^3$. Hàng trên cùng là dãy $\Omega^0 \to \Omega^1 \to \Omega^2 \to \Omega^3$ của các dạng trên $\mathbb{R}^3$, với $d$ trên mỗi mũi tên và gradient, rot và độ phân kỳ bên dưới nó. Mỗi hàng bên dưới theo dõi một dạng dọc theo dãy. Hàng thứ nhất là hàm $x^2 y + z$, với $d$ của vi phân của nó bằng $0$. Hàng thứ hai là dạng công $-y \, dx + x \, dy$ của trường quay, với $d$ của nó bằng $2 \, dx \wedge dy$, dạng thông lượng của rot $(0, 0, 2)$. Hàng thứ ba là dạng thông lượng $x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ của trường vị trí, với $d$ của nó bằng $3 \, dx \wedge dy \wedge dz$.
:::

## Đạo hàm ngoài trên một đa tạp

Trên một đa tạp, $d$ được xác định bởi ba tính chất của nó.

::: theorem thm:dfm-exterior-derivative (Sự tồn tại và tính duy nhất của d) {lean="none: Mathlib chỉ có đạo hàm ngoài cho các dạng trên không gian định chuẩn"}
Cho $M$ là một đa tạp trơn. Có duy nhất các ánh xạ tuyến tính $d \colon \Omega^k(M) \to \Omega^{k+1}(M)$, với $k \ge 0$, sao cho:

1. với một hàm $f$, $df$ là vi phân của $f$;
2. với $\alpha \in \Omega^k(M)$ và $\beta \in \Omega^l(M)$, $d(\alpha \wedge \beta) = d\alpha \wedge \beta + (-1)^k \, \alpha \wedge d\beta$;
3. với một hàm $f$, $d(df) = 0$.

Trong mỗi bản đồ, $d$ được cho bởi @eq:dfm-d-coordinates.
:::

::: proof
Cho $d$ là một họ ánh xạ tuyến tính có ba tính chất trên. Trước hết, $d$ có tính địa phương: nếu $\omega = 0$ trên một tập mở $U$ thì $d\omega = 0$ trên $U$. Với $p \in U$, lấy một hàm bướu $\psi$ bằng $1$ gần $p$ và có giá nằm trong $U$ (@def:pou-bump). Khi đó $\psi \omega = 0$, nên $\omega = (1 - \psi) \omega$. Theo tính chất 2 với $k = 0$, $d\omega = d(1 - \psi) \wedge \omega + (1 - \psi) \, d\omega$. Cả hai số hạng đều triệt tiêu tại $p$, vì $\omega_p = 0$ và $\psi(p) = 1$.

Tiếp theo, $d$ tuân theo @eq:dfm-d-coordinates trong mỗi bản đồ $(U, (x^i))$. Cố định $p \in U$ và một hàm bướu $\psi$ như trên. Các hàm $\psi x^i$ và $\psi \omega_I$, mở rộng bằng $0$, là trơn trên $M$. Dạng $\tilde{\omega} = \sum_I (\psi \omega_I) \, d(\psi x^{i_1}) \wedge \dots \wedge d(\psi x^{i_k})$ bằng $\omega$ gần $p$, nên $d\omega = d\tilde{\omega}$ gần $p$. Theo các tính chất 2 và 3 và quy nạp theo $k$, $d\big( dg^1 \wedge \dots \wedge dg^k \big) = 0$ với các hàm $g^j$. Khi đó tính chất 2 cho $d\big( f \, dg^1 \wedge \dots \wedge dg^k \big) = df \wedge dg^1 \wedge \dots \wedge dg^k$. Gần $p$, $\psi = 1$, nên $(d\omega)_p = \sum_I (d\omega_I)_p \wedge dx^I|_p$. Điều này chứng minh tính duy nhất.

Về sự tồn tại, trong mỗi bản đồ hãy định nghĩa $d_U$ trên $\Omega(U)$ bằng @eq:dfm-d-coordinates. Nó có ba tính chất trên $U$, theo @eq:tgt-df-coordinates, quy tắc tích của N2 (@prop:df-d-product) và tính đối xứng của các đạo hàm riêng cấp hai. Với một bản đồ thứ hai $V$, cả $d_U$ và $d_V$ đều có ba tính chất trên $U \cap V$, nên chúng trùng nhau ở đó theo tính duy nhất, áp dụng cho đa tạp $U \cap V$. Vậy $(d\omega)_p = (d_U \omega)_p$ với một bản đồ bất kỳ $U$ tại $p$ là xác định tốt. Nó trơn, và nó có ba tính chất, vì có thể kiểm tra chúng trong các bản đồ.
:::

::: definition def:dfm-exterior-derivative (Đạo hàm ngoài) {lean="none: Mathlib chỉ có đạo hàm ngoài cho các dạng trên không gian định chuẩn"}
**Đạo hàm ngoài trên đa tạp** $M$ là họ các ánh xạ $d \colon \Omega^k(M) \to \Omega^{k+1}(M)$ của @thm:dfm-exterior-derivative.
:::

Quy tắc $d(df) = 0$ mở rộng cho mọi dạng.

::: theorem thm:dfm-dd-zero (d sau d bằng không) {lean="none: Mathlib chỉ có đạo hàm ngoài cho các dạng trên không gian định chuẩn"}
Với mọi $k$-dạng $\omega$ trên $M$, $d(d\omega) = 0$.
:::

::: proof
Làm việc trong một bản đồ, nơi $d\omega = \sum_I d\omega_I \wedge dx^I$. Theo tính chất 2, $d(d\omega) = \sum_I \big( d(d\omega_I) \wedge dx^I - d\omega_I \wedge d(dx^I) \big)$. Số hạng thứ nhất bằng $0$ theo tính chất 3. Với số hạng thứ hai, $d(dx^I) = 0$ theo tính chất 2 và $d(dx^i) = 0$.
:::

Trên $\mathbb{R}^n$, tính chất 3 là tính đối xứng $\partial_i \partial_j f = \partial_j \partial_i f$ của các đạo hàm cấp hai, như trong chứng minh của @thm:d-squared-zero.

## d giao hoán với kéo lùi

Có một lý do thứ hai khiến công thức không phụ thuộc vào bản đồ. Một phép đổi bản đồ là một vi phôi $\tau$ giữa các tập mở của $\mathbb{R}^n$, và các thành phần trong hai bản đồ liên hệ với nhau qua kéo lùi $\tau^*$. N2 đã chứng minh rằng kéo lùi giao hoán với $d$ (@thm:pullback-commutes-d), nên công thức trong một bản đồ kéo lùi thành công thức trong bản đồ kia. Điều tương tự đúng với mọi ánh xạ trơn giữa các đa tạp.

::: theorem thm:dfm-pullback-d (Kéo lùi giao hoán với d) {lean="none: Mathlib chỉ có đạo hàm ngoài cho các dạng trên không gian định chuẩn"}
Cho $F \colon M \to N$ là ánh xạ trơn và $\omega \in \Omega^k(N)$. Khi đó $F^*(d\omega) = d(F^*\omega)$.
:::

::: proof
Cả hai vế đều có tính địa phương, nên ta có thể làm việc trong các bản đồ, với $\omega = \sum_I \omega_I \, dy^I$. Theo @eq:dfm-pullback-coordinates, $F^*\omega = \sum_I (\omega_I \circ F) \, dF^{i_1} \wedge \dots \wedge dF^{i_k}$. Mỗi $dF^i$ là $d$ của một hàm, nên quy tắc tích và @thm:dfm-dd-zero cho
$$ d(F^*\omega) = \sum_I d(\omega_I \circ F) \wedge dF^{i_1} \wedge \dots \wedge dF^{i_k} = \sum_I F^*(d\omega_I) \wedge F^*(dy^I) = F^*(d\omega) , $$
theo các quy tắc 4 và 2 của @sec:dfm-pullback.
:::

Với phép bao hàm $\iota \colon S \to M$ của một đa tạp con, định lý nói rằng $d(\iota^*\omega) = \iota^*(d\omega)$: để lấy vi phân thu hẹp của một dạng, hãy lấy vi phân trước rồi thu hẹp sau. Chẳng hạn, dạng diện tích của $S^2$ là $\omega = \iota^*\Phi$, và $d\omega = \iota^*(3 \, dx \wedge dy \wedge dz)$ theo @eq:dfm-d-phi. Dạng này bằng $0$, vì trên một mặt không có $3$-dạng khác không nào.

## Gradient, rot và độ phân kỳ

Trên $\mathbb{R}^3$, một trường vectơ $\mathbf{F} = (F_1, F_2, F_3)$ cho một $1$-dạng và một $2$-dạng, là dạng công và dạng thông lượng của nó:
$$ \omega_{\mathbf{F}} = F_1 \, dx + F_2 \, dy + F_3 \, dz , \qquad \Phi_{\mathbf{F}} = F_1 \, dy \wedge dz + F_2 \, dz \wedge dx + F_3 \, dx \wedge dy . $$
Viết $\mathrm{vol} = dx \wedge dy \wedge dz$. Dạng $\Phi$ của @eq:dfm-area-form-r3 là dạng thông lượng của trường vị trí.

::: proposition prop:dfm-grad-curl-div (Gradient, rot và độ phân kỳ) {lean="none: thư viện này chưa phát biểu kết quả này"}
Với một hàm $f$ và một trường vectơ $\mathbf{F}$ trên một tập mở của $\mathbb{R}^3$,
$$ df = \omega_{\nabla f} , \qquad d\omega_{\mathbf{F}} = \Phi_{\operatorname{curl} \mathbf{F}} , \qquad d\Phi_{\mathbf{F}} = (\operatorname{div} \mathbf{F}) \, \mathrm{vol} . $$ {#eq:dfm-grad-curl-div}
Vậy $d \circ d = 0$ nói rằng $\operatorname{curl} \nabla f = 0$ và $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.
:::

::: proof
Ba công thức này là @eq:df-grad-curl-div của N2, suy từ @eq:dfm-d-coordinates. Khi đó $\Phi_{\operatorname{curl} \nabla f} = d\omega_{\nabla f} = d(df) = 0$, và $(\operatorname{div} \operatorname{curl} \mathbf{F}) \, \mathrm{vol} = d\Phi_{\operatorname{curl} \mathbf{F}} = d(d\omega_{\mathbf{F}}) = 0$, theo @thm:dfm-dd-zero.
:::

Bảng của @fig:dfm-table chính là mệnh đề này. N2 đã vẽ cùng dãy đó trong @fig:df-forms-table. Các dạng có nghĩa trên mọi đa tạp, còn các trường vectơ thì cần $\mathbb{R}^3$, với mêtric và định hướng của nó.

## Một công thức không dùng tọa độ

Giá trị của $d\omega$ trên hai trường vectơ có một công thức không chứa bản đồ nào.

::: proposition prop:dfm-invariant-formula (Công thức bất biến) {lean="none: phát biểu dùng đạo hàm ngoài trên đa tạp, mà thư viện này chưa định nghĩa"}
Với một $1$-dạng $\omega$ và các trường vectơ $X$ và $Y$ trên $M$,
$$ d\omega(X, Y) = X\big( \omega(Y) \big) - Y\big( \omega(X) \big) - \omega([X, Y]) . $$ {#eq:dfm-invariant-formula}
:::

::: proof
Cả hai vế đều cộng tính theo $\omega$ và có tính địa phương, và gần mỗi điểm, $\omega$ là một tổng các dạng $f \, dg$, với $g$ là một tọa độ. Vậy lấy $\omega = f \, dg$. Khi đó $d\omega = df \wedge dg$, và vế trái là $(Xf)(Yg) - (Yf)(Xg)$. Ở vế phải, $\omega(Y) = f \, Yg$ và $\omega(X) = f \, Xg$, nên vế phải là
$$ (Xf)(Yg) + f \, X(Yg) - (Yf)(Xg) - f \, Y(Xg) - f \, [X, Y]g . $$
Móc @eq:vff-bracket triệt tiêu hai số hạng chứa đạo hàm cấp hai của $g$.
:::

Hai số hạng cuối ở vế phải không $C^\infty(M)$-tuyến tính theo $X$, nhưng tổng của chúng thì có, nên cả vế phải cũng vậy. Với $\omega = d\theta$ trên $T^2$ và các trường hằng $X = \partial_\theta$ và $Y = \partial_\varphi$, cả ba số hạng đều bằng $0$. Với một $k$-dạng, cùng ý tưởng đó cho
$$ d\omega(X_0, \dots, X_k) = \sum_{i} (-1)^i X_i\big( \omega(\dots, \widehat{X_i}, \dots) \big) + \sum_{i < j} (-1)^{i+j} \omega([X_i, X_j], \dots, \widehat{X_i}, \dots, \widehat{X_j}, \dots) , $$ {#eq:dfm-invariant-general}
với cùng chứng minh trên các dạng $f \, dg^1 \wedge \dots \wedge dg^k$.

## Đạo hàm ngoài bằng máy tính

Trong cách biểu diễn của @alg:dfm-exterior-algebra, $d$ là một vòng lặp qua các số hạng và các tọa độ.

::: algorithm alg:dfm-d (Đạo hàm ngoài của các dạng đa thức)
Đầu vào: một $k$-dạng $\omega = \sum_I \omega_I \, dx^I$ trên $\mathbb{R}^n$ với các hệ số đa thức; một trường vectơ đa thức $X$.

1. Với $d\omega$: với mỗi số hạng $\omega_I \, dx^I$ và mỗi $i \notin I$, cộng $\pm \partial \omega_I / \partial x^i$ vào hệ số của $I \cup \{i\}$, với dấu của $dx^i \wedge dx^I$ lấy từ bước 1 của @alg:dfm-exterior-algebra.
2. Với $i_X \omega$: mỗi số hạng $\omega_I \, dx^{i_1} \wedge \dots \wedge dx^{i_k}$ cho các số hạng $(-1)^{r-1} \omega_I X^{i_r}$ của các tập $I \setminus \{i_r\}$, theo @eq:dfm-interior-covectors.
3. Với $\mathcal{L}_X \omega$: mỗi số hạng cho $(X\omega_I) \, dx^I$, cộng với các dạng trong đó thừa số $dx^{i_r}$ được thay bằng $dX^{i_r}$, theo quy tắc tích và $\mathcal{L}_X dx^i = dX^i$ (@prop:tlie-lie-d).

Đầu ra: $d\omega$, $i_X \omega$ và $\mathcal{L}_X \omega$.
:::

```go file=examples/G4/forms/forms.go region=d
// Diff returns the 1-form df = sum_i (∂f/∂x_i) dx_i on R^n.
func Diff(n int, f Poly) Form {
    out := NewForm(n, 1)
    for i := 0; i < n; i++ {
        out.Plus(1<<i, f.Deriv(i))
    }
    return out
}

// D returns dw = sum_I df_I ∧ dx^I, the exterior derivative in coordinates.
func (w Form) D() Form {
    out := NewForm(w.N, w.K+1)
    for I, f := range w.C {
        for i := 0; i < w.N; i++ {
            if s := wedgeSign(1<<i, I); s != 0 {
                out.Plus(I|1<<i, f.Deriv(i).Scale(int64(s)))
            }
        }
    }
    return out
}

// Interior returns i_X w for the field X with the components X[0], ..., X[n-1]: the term f dx^I with
// I = {i_1 < ... < i_k} gives sum_r (-1)^(r-1) f X^{i_r} dx^{I minus i_r}.
func (w Form) Interior(X []Poly) Form {
    out := NewForm(w.N, w.K-1)
    for I, f := range w.C {
        s := int64(1)
        for i := 0; i < w.N; i++ {
            if I&(1<<i) != 0 {
                out.Plus(I&^(1<<i), f.Mul(X[i]).Scale(s))
                s = -s
            }
        }
    }
    return out
}

// Lie returns L_X w from the product rule, without d i_X + i_X d: the term f dx^{i_1} ∧ ... ∧ dx^{i_k} gives
// (Xf) dx^I plus the sum over r of f dx^{i_1} ∧ ... ∧ dX^{i_r} ∧ ... ∧ dx^{i_k}, since L_X dx^i = d(X^i).
func (w Form) Lie(X []Poly) Form {
    out := NewForm(w.N, w.K)
    for I, f := range w.C {
        Xf := Poly{}
        for i := 0; i < w.N; i++ {
            Xf = Xf.Add(X[i].Mul(f.Deriv(i)))
        }
        out.Plus(I, Xf)
        for r := 0; r < w.N; r++ {
            if I&(1<<r) == 0 {
                continue
            }
            term := Fn(w.N, f)
            for i := 0; i < w.N; i++ {
                switch {
                case i == r:
                    term = term.Wedge(Diff(w.N, X[i]))
                case I&(1<<i) != 0:
                    term = term.Wedge(NewForm(w.N, 1).Plus(1<<i, Const(1)))
                }
            }
            out = out.Add(term)
        }
    }
    return out
}
```

Các phép tính số học là chính xác, nên các phép thử kiểm tra các đồng nhất thức, không phải các xấp xỉ. Trên $200$ dạng ngẫu nhiên trên $\mathbb{R}^4$ có bậc từ $0$ đến $3$, với các hệ số có bậc tới $4$, $d(d\omega)$ là dạng không. Trên $100$ cặp ngẫu nhiên, quy tắc tích của tính chất 2 đúng, kể cả dấu của nó. Trên $20$ ánh xạ đa thức ngẫu nhiên $F \colon \mathbb{R}^3 \to \mathbb{R}^4$, @thm:dfm-pullback-d đúng, và $F^*$ bảo toàn tích ngoài. Trên $30$ $1$-dạng ngẫu nhiên và các cặp trường trên $\mathbb{R}^3$, @eq:dfm-invariant-formula đúng. Một phép thử cũng xác nhận ba công thức của @prop:dfm-grad-curl-div với một trường ngẫu nhiên.

::: check chk:dfm-exterior-derivative
1. Tính $d(xy \, dz)$ và $d(d(xy \, dz))$ trên $\mathbb{R}^3$.
2. Cho $\omega = x \, dy$ trên $\mathbb{R}^2$, $X = \partial_x$ và $Y = x \, \partial_y$. Tính cả hai vế của @eq:dfm-invariant-formula.
3. Dùng @thm:dfm-pullback-d để tính $d$ của dạng $\eta = \iota^*(x \, dy)$ trên $S^1$ theo hai cách.
:::
