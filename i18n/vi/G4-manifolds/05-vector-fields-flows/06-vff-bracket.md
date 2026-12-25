---
title: Móc Lie
source: content/G4-manifolds/05-vector-fields-flows/06-vff-bracket.md
source_hash: "316b8c04"
translator: agent
reviewed_by: ""
---

Theo @prop:vff-derivation, một trường trơn là một phép lấy đạo hàm của $C^\infty(M)$. Hai trường $X$ và $Y$ có thể hợp với nhau như các toán tử, $f \mapsto X(Yf)$, nhưng hợp này không phải là một trường: nó lấy đạo hàm cấp hai. Trên $\mathbb{R}^2$ cho $X = \partial/\partial x$ và $Y = x \, \partial/\partial y$. Khi đó
$$ X(Yf) = \frac{\partial}{\partial x}\Big( x \frac{\partial f}{\partial y} \Big) = \frac{\partial f}{\partial y} + x \frac{\partial^2 f}{\partial x \, \partial y} , \qquad Y(Xf) = x \frac{\partial^2 f}{\partial y \, \partial x} . $$
Các đạo hàm cấp hai triệt tiêu nhau trong hiệu, và $X(Yf) - Y(Xf) = \partial f/\partial y$. Đây lại là một trường.

::: definition def:vff-lie-bracket (Móc Lie)
Cho $X$ và $Y$ là các trường vectơ trơn trên $M$. **Móc Lie** $[X, Y]$ của chúng là toán tử trên $C^\infty(M)$ cho bởi
$$ [X, Y] f = X(Yf) - Y(Xf) . $$ {#eq:vff-bracket}
:::

::: lean def:vff-lie-bracket
:::

Toán tử $[X, Y]$ tuyến tính, và nó tuân theo quy tắc tích: khi ta khai triển $X(Y(fg)) - Y(X(fg))$, các số hạng có một đạo hàm trên mỗi thừa số triệt tiêu nhau từng cặp, như @exr:vff-bracket-derivation yêu cầu bạn kiểm tra. Vậy theo @prop:vff-derivation, $[X, Y]$ là một trường vectơ trơn, gọi là **móc Lie của các trường vectơ** $X$ và $Y$. Tại một điểm, $[X, Y]_p f = X_p(Yf) - Y_p(Xf)$.

::: proposition prop:vff-bracket-coordinates (Móc trong tọa độ) {lean="none: thư viện này chưa phát biểu kết quả này"}
Trong một bản đồ $(x^i)$ với $X = \sum_j X^j \, \partial/\partial x^j$ và $Y = \sum_j Y^j \, \partial/\partial x^j$,
$$ [X, Y] = \sum_{i=1}^n \sum_{j=1}^n \Big( X^j \frac{\partial Y^i}{\partial x^j} - Y^j \frac{\partial X^i}{\partial x^j} \Big) \frac{\partial}{\partial x^i} . $$ {#eq:vff-bracket-coordinates}
Với các trường trên một tập mở của $\mathbb{R}^n$, viết như các ánh xạ vào $\mathbb{R}^n$, công thức này là $[X, Y] = DY \, X - DX \, Y$.
:::

::: proof
Theo @eq:tgt-components, thành phần thứ $i$ của $[X, Y]$ là $[X, Y] x^i = X(Y^i) - Y(X^i)$, và $X(Y^i) = \sum_j X^j \, \partial Y^i/\partial x^j$.
:::

Với $X = \partial/\partial x$ và $Y = x \, \partial/\partial y$, chỉ còn lại số hạng $X^1 \, \partial Y^2/\partial x = 1$, nên $[X, Y] = \partial/\partial y$, như ta đã tìm ở trên. Các trường tọa độ có móc bằng $0$: $[\partial/\partial x^i, \partial/\partial x^j] f = \partial_i \partial_j \hat{f} - \partial_j \partial_i \hat{f} = 0$.

## Các quy tắc của móc

::: theorem thm:vff-bracket-jacobi (Các tính chất của móc)
Với các trường vectơ trơn $X$, $Y$, $Z$ trên $M$ và $f, g \in C^\infty(M)$:

1. Móc song tuyến tính trên $\mathbb{R}$, và $[Y, X] = -[X, Y]$.
2. **Đồng nhất thức Jacobi** đúng:
$$ [X, [Y, Z]] + [Y, [Z, X]] + [Z, [X, Y]] = 0 . $$ {#eq:vff-jacobi}
3. $[fX, gY] = fg \, [X, Y] + f \, (Xg) \, Y - g \, (Yf) \, X$.
4. Cho $F \colon M \to N$ là ánh xạ trơn. Nếu $X_1$ và $X_2$ liên hệ $F$ với $Y_1$ và $Y_2$ thì $[X_1, X_2]$ liên hệ $F$ với $[Y_1, Y_2]$.
:::

::: proof
1. Cả hai suy ra ngay từ @eq:vff-bracket.
2. Khai triển ba móc trên một hàm $h$. Móc thứ nhất là $XYZh - XZYh - YZXh + ZYXh$, trong đó $XYZh$ nghĩa là $X(Y(Zh))$. Hai móc kia có được bằng phép đổi vòng quanh $X \to Y \to Z \to X$:
$$ YZXh - YXZh - ZXYh + XZYh , \qquad ZXYh - ZYXh - XYZh + YXZh . $$
Mỗi thứ tự trong sáu thứ tự của $X$, $Y$, $Z$ xuất hiện hai lần, mỗi lần với một dấu, nên tổng bằng $0$.
3. Áp dụng $[fX, gY]$ vào $h$. Theo quy tắc tích, $fX(gYh) = fg \, XYh + f \, (Xg) \, Yh$, và $gY(fXh) = gf \, YXh + g \, (Yf) \, Xh$. Trừ hai đẳng thức.
4. Dùng @lem:vff-related-functions hai lần, $X_1 X_2 (f \circ F) = X_1 \big( (Y_2 f) \circ F \big) = (Y_1 Y_2 f) \circ F$. Trừ đi đẳng thức tương tự với $1$ và $2$ đổi chỗ cho nhau, và dùng @lem:vff-related-functions thêm một lần nữa.
:::

::: lean thm:vff-bracket-jacobi
:::

Với một vi phôi, mục 4 nói rằng $F_*[X, Y] = [F_*X, F_*Y]$. Vậy móc không phụ thuộc vào bản đồ, dù @eq:vff-bracket-coordinates dùng một bản đồ. Mục 3 cho thấy móc không tuyến tính trên $C^\infty(M)$: các đạo hàm của $f$ và $g$ tham gia vào. Một không gian vectơ với một phép nhân song tuyến tính phản đối xứng và tuân theo @eq:vff-jacobi là một đại số Lie. Vậy $\mathfrak{X}(M)$ là một đại số Lie với móc, có số chiều vô hạn khi $\dim M \ge 1$.

## Các trường quay của mặt cầu

Với $\mathbf{a} \in \mathbb{R}^3$, đặt $V_{\mathbf{a}}(\mathbf{x}) = \mathbf{a} \times \mathbf{x}$, [[cross-product|tích có hướng]] của A1. Nó là trường vận tốc của phép quay quanh trục $\mathbf{a}$, và nó tiếp xúc với $S^2$, vì $\mathbf{x} \cdot (\mathbf{a} \times \mathbf{x}) = 0$. Các trường của @ex:vff-sphere-rotation là $L_x = V_{\mathbf{e}_1} = (0, -z, y)$, $L_y = V_{\mathbf{e}_2} = (z, 0, -x)$ và $L_z = V_{\mathbf{e}_3} = (-y, x, 0)$.

::: proposition prop:vff-rotation-brackets (Móc của các trường quay) {lean="none: thư viện này chưa phát biểu kết quả này"}
Với $\mathbf{a}, \mathbf{b} \in \mathbb{R}^3$, $[V_{\mathbf{a}}, V_{\mathbf{b}}] = -V_{\mathbf{a} \times \mathbf{b}}$ trên $\mathbb{R}^3$ và trên $S^2$. Nói riêng
$$ [L_x, L_y] = -L_z , \qquad [L_y, L_z] = -L_x , \qquad [L_z, L_x] = -L_y . $$ {#eq:vff-rotation-brackets}
:::

::: proof
$V_{\mathbf{b}}$ tuyến tính, nên $DV_{\mathbf{b}} \, \mathbf{v} = \mathbf{b} \times \mathbf{v}$. Theo @prop:vff-bracket-coordinates,
$$ [V_{\mathbf{a}}, V_{\mathbf{b}}](\mathbf{x}) = \mathbf{b} \times (\mathbf{a} \times \mathbf{x}) - \mathbf{a} \times (\mathbf{b} \times \mathbf{x}) . $$
Tích có hướng tuân theo đồng nhất thức Jacobi của riêng nó, $\mathbf{a} \times (\mathbf{b} \times \mathbf{x}) + \mathbf{b} \times (\mathbf{x} \times \mathbf{a}) + \mathbf{x} \times (\mathbf{a} \times \mathbf{b}) = \mathbf{0}$, suy ra từ $\mathbf{a} \times (\mathbf{b} \times \mathbf{c}) = (\mathbf{a} \cdot \mathbf{c})\mathbf{b} - (\mathbf{a} \cdot \mathbf{b})\mathbf{c}$. Cùng với $\mathbf{x} \times \mathbf{a} = -\mathbf{a} \times \mathbf{x}$, nó cho $\mathbf{b} \times (\mathbf{a} \times \mathbf{x}) - \mathbf{a} \times (\mathbf{b} \times \mathbf{x}) = \mathbf{x} \times (\mathbf{a} \times \mathbf{b}) = -V_{\mathbf{a} \times \mathbf{b}}(\mathbf{x})$. Trên $S^2$, các trường liên hệ $\iota$ với các trường của $\mathbb{R}^3$, nên mục 4 của @thm:vff-bracket-jacobi chuyển kết quả sang.
:::

Vậy móc của các trường quay là tích có hướng của các trục của chúng, sai khác một dấu. Các trường $L_x$, $L_y$, $L_z$ sinh ra một đại số Lie số chiều $3$ bên trong $\mathfrak{X}(S^2)$, đó là đại số Lie của nhóm quay $SO(3)$. Chương 12 gặp lại nó và giải thích dấu này.

## Móc đo độ hở của các dòng

Đi dọc theo $X$ trong thời gian $t$, rồi dọc theo $Y$, rồi lùi lại dọc theo $X$, rồi lùi lại dọc theo $Y$. Nếu các dòng giao hoán, bạn sẽ trở về điểm xuất phát. Với $X = \partial/\partial x$ và $Y = x \, \partial/\partial y$ thì không. Từ $(x_0, y_0)$, bốn chặng đường dẫn tới
$$ (x_0 + t, \, y_0) , \quad (x_0 + t, \, y_0 + t(x_0 + t)) , \quad (x_0, \, y_0 + t(x_0 + t)) , \quad (x_0, \, y_0 + t(x_0 + t) - tx_0) , $$
và điểm cuối là $(x_0, y_0 + t^2)$. Độ hở là $t^2 \, \partial/\partial y = t^2 [X, Y]$, như hình (a) của @fig:vff-bracket-gap cho thấy.

::: proposition prop:vff-bracket-gap (Độ hở của bốn dòng) {lean="none: phát biểu dùng dòng cực đại của một trường vectơ, mà thư viện này chưa định nghĩa"}
Cho $X$ và $Y$ là các trường trơn trên $M$ với các dòng $\theta$ và $\psi$, và cho $p \in M$. Với $|t|$ nhỏ, điểm
$$ c(t) = \psi_{-t} \circ \theta_{-t} \circ \psi_t \circ \theta_t(p) $$
xác định, và trong một bản đồ tại $p$,
$$ \hat{c}(t) = \hat{p} + t^2 \, [X, Y]^\wedge(\hat{p}) + O(t^3) , $$ {#eq:vff-gap}
trong đó $\hat{p}$ và $[X, Y]^\wedge$ là điểm và các thành phần của móc trong bản đồ.
:::

::: proof
Cho $K$ là một lân cận compact của $p$. Theo @lem:vff-uniform-time cho cả hai trường và tính liên tục của các dòng, bốn điểm dưới đây xác định và nằm trong $K$ khi $|t|$ nhỏ. Làm việc trong bản đồ, và viết $\mathbf{a} = X(\hat{p})$, $\mathbf{b} = Y(\hat{p})$, $A = DX(\hat{p})$ và $B = DY(\hat{p})$, với các trường xem như các ánh xạ vào $\mathbb{R}^n$. Vì $\theta$ trơn, định lý Taylor theo $t$ cho
$$ \theta_t(\mathbf{x}) = \mathbf{x} + t \, X(\mathbf{x}) + \tfrac{t^2}{2} \, DX(\mathbf{x}) X(\mathbf{x}) + O(t^3) , $$
đều theo $\mathbf{x}$ gần $\hat{p}$, vì $\frac{d^2}{dt^2} \theta_t(\mathbf{x}) = DX(\theta_t(\mathbf{x})) \, X(\theta_t(\mathbf{x}))$. Điều tương tự đúng cho $\psi$ và $Y$. Mỗi điểm trong bốn điểm dưới đây là $\hat{p} + O(t)$, nên tại đó $X$ và $Y$ bằng $\mathbf{a}$ và $\mathbf{b}$ cộng với $A$ và $B$ áp dụng vào độ dời, cộng $O(t^2)$. Giữ các số hạng tới $t^2$:
$$ \begin{aligned} \mathbf{x}_1 = \theta_t(\hat{p}) &= \hat{p} + t\mathbf{a} + \tfrac{t^2}{2} A\mathbf{a} , \\ \mathbf{x}_2 = \psi_t(\mathbf{x}_1) &= \mathbf{x}_1 + t(\mathbf{b} + tB\mathbf{a}) + \tfrac{t^2}{2} B\mathbf{b} = \hat{p} + t(\mathbf{a} + \mathbf{b}) + t^2 \big( \tfrac12 A\mathbf{a} + B\mathbf{a} + \tfrac12 B\mathbf{b} \big) , \\ \mathbf{x}_3 = \theta_{-t}(\mathbf{x}_2) &= \mathbf{x}_2 - t\big( \mathbf{a} + tA(\mathbf{a} + \mathbf{b}) \big) + \tfrac{t^2}{2} A\mathbf{a} = \hat{p} + t\mathbf{b} + t^2 \big( B\mathbf{a} - A\mathbf{b} + \tfrac12 B\mathbf{b} \big) , \\ \mathbf{x}_4 = \psi_{-t}(\mathbf{x}_3) &= \mathbf{x}_3 - t(\mathbf{b} + tB\mathbf{b}) + \tfrac{t^2}{2} B\mathbf{b} = \hat{p} + t^2 (B\mathbf{a} - A\mathbf{b}) , \end{aligned} $$
mỗi đẳng thức sai khác $O(t^3)$. Theo @prop:vff-bracket-coordinates, $B\mathbf{a} - A\mathbf{b} = DY \, X - DX \, Y = [X, Y]^\wedge(\hat{p})$.
:::

Vậy móc là sai lệch cấp hai của các dòng. Các số hạng cấp một $t\mathbf{a}$ và $t\mathbf{b}$ triệt tiêu nhau với hai trường bất kỳ, và móc là phần còn lại. Với các trường $\partial/\partial x$ và $x \, \partial/\partial y$, số hạng sai số $O(t^3)$ triệt tiêu. Với các trường quay $L_x$ và $L_y$ thì không, và độ hở chỉ bằng $t^2 [L_x, L_y] = -t^2 L_z$ tới cấp hai. Hình (b) của @fig:vff-bracket-gap đo nó.

::: figure fig:vff-bracket-gap {fig=g4-vff-bracket-gap width=1.0}
(a) Bốn chặng dọc theo $X = \partial/\partial x$, $Y = x \, \partial/\partial y$, $-X$ và $-Y$ từ $p = (0.3, 0.2)$, mỗi chặng trong thời gian $t = 0.8$. Đường đi lệch khỏi $p$ một khoảng $(0, t^2) = (0, 0.64)$. (b) Với $L_x$ và $L_y$ tại $(0.3, -0.5, 0.7)$, độ dài của độ hở theo $t$ với $t = 0.2/2^k$, $k = 0, \dots, 5$, trên thang lôgarit. Các điểm nằm trên một đường thẳng có hệ số góc $2$.
:::

Độ hở cho một cách nhìn thứ hai về móc. Dòng $\theta_{-t}$ mang vectơ $Y$ tại $\theta_t(p)$ trở về điểm $p$. Đạo hàm của kết quả là móc.

::: proposition prop:vff-lie-derivative (Móc như một đạo hàm dọc theo dòng) {lean="none: phát biểu dùng dòng cực đại của một trường vectơ, mà thư viện này chưa định nghĩa"}
Cho $X$ và $Y$ là các trường trơn trên $M$, cho $\theta$ là dòng của $X$, và cho $p \in M$. Khi đó
$$ [X, Y]_p = \frac{d}{dt}\Big|_{t = 0} \, d(\theta_{-t})_{\theta_t(p)} \big( Y_{\theta_t(p)} \big) . $$ {#eq:vff-lie-derivative}
:::

::: proof
Các vectơ ở vế phải nằm trong $T_pM$, và trong một bản đồ chúng trơn theo $t$. Với ký hiệu của chứng minh trước, $D\theta_{-t}(\mathbf{x}) = I - t \, DX(\mathbf{x}) + O(t^2)$, vì $\frac{\partial}{\partial t} D\theta_t(\mathbf{x}) = DX(\theta_t(\mathbf{x})) \, D\theta_t(\mathbf{x})$. Tại $\mathbf{x} = \theta_t(\hat{p}) = \hat{p} + t\mathbf{a} + O(t^2)$ ta có $Y(\mathbf{x}) = \mathbf{b} + tB\mathbf{a} + O(t^2)$. Vậy vectơ đó là $(I - tA)(\mathbf{b} + tB\mathbf{a}) + O(t^2) = \mathbf{b} + t(B\mathbf{a} - A\mathbf{b}) + O(t^2)$, có đạo hàm tại $t = 0$ là $B\mathbf{a} - A\mathbf{b}$.
:::

## Các dòng giao hoán

Móc quyết định hai dòng có giao hoán hay không. Ta phát biểu điều này cho các trường đầy đủ; @exr:vff-commuting-local bỏ giả thiết này ở gần một điểm.

::: theorem thm:vff-commuting-flows (Các dòng giao hoán) {lean="none: phát biểu dùng dòng cực đại của một trường vectơ, mà thư viện này chưa định nghĩa"}
Cho $X$ và $Y$ là các trường trơn đầy đủ trên $M$ với các dòng $\theta$ và $\psi$. Các điều sau tương đương.

1. $[X, Y] = 0$.
2. Mỗi $\theta_t$ mang $Y$ thành chính nó: $(\theta_t)_* Y = Y$ với mọi $t$.
3. Các dòng giao hoán: $\theta_t \circ \psi_s = \psi_s \circ \theta_t$ với mọi $s, t$.
:::

::: proof
1 suy ra 2. Cố định $p$ và đặt $V(t) = d(\theta_{-t})_{\theta_t(p)}\big( Y_{\theta_t(p)} \big) \in T_pM$. Đặt $q = \theta_t(p)$. Theo luật nhóm và quy tắc dây chuyền, $V(t + h) = d(\theta_{-t})_q \Big( d(\theta_{-h})_{\theta_h(q)}\big( Y_{\theta_h(q)} \big) \Big)$. Ánh xạ tuyến tính $d(\theta_{-t})_q$ không phụ thuộc vào $h$, nên theo @eq:vff-lie-derivative tại $q$, $V'(t) = d(\theta_{-t})_q \big( [X, Y]_q \big) = 0$. Vậy $V(t) = V(0) = Y_p$. Theo @eq:vff-pushforward, $V(t)$ là giá trị của $(\theta_{-t})_* Y$ tại $p$, nên $(\theta_{-t})_* Y = Y$ với mọi $t$.

2 suy ra 1. Theo 2 và @eq:vff-pushforward, vectơ trong @eq:vff-lie-derivative là $\big( (\theta_{-t})_* Y \big)_p = Y_p$ với mọi $t$, nên đạo hàm $[X, Y]_p$ của nó bằng $0$.

2 suy ra 3. Theo 2, $Y$ liên hệ $\theta_t$ với chính nó. Theo @prop:vff-related-flows, $\theta_t$ mang dòng của $Y$ thành chính nó: $\theta_t \circ \psi_s = \psi_s \circ \theta_t$.

3 suy ra 2. Lấy đạo hàm $\theta_t(\psi_s(p)) = \psi_s(\theta_t(p))$ theo $s$ tại $s = 0$. Quy tắc dây chuyền cho $d(\theta_t)_p(Y_p) = Y_{\theta_t(p)}$.
:::

Với $\partial/\partial x$ và $\partial/\partial y$, các dòng là các phép tịnh tiến, và chúng giao hoán. Với $\partial/\partial x$ và $x \, \partial/\partial y$ thì không, và với các phép quay quanh hai trục của $\mathbb{R}^3$ cũng không. Quay một cuốn sách một phần tư vòng quanh một trục rồi quanh một trục khác cho một vị trí khác với khi làm theo thứ tự ngược lại.

## Tính một móc

Móc có thể tính từ @eq:vff-bracket-coordinates bằng đạo hàm số, và kiểm tra bằng độ hở của @prop:vff-bracket-gap.

::: algorithm alg:vff-bracket (Một móc và độ hở của các dòng)
Đầu vào: các trường trơn $X$ và $Y$ trên một tập mở của $\mathbb{R}^n$, một điểm $\mathbf{x}$, một bước $h$ và một thời gian $t$.

1. Tính $DY(\mathbf{x}) X(\mathbf{x})$ và $DX(\mathbf{x}) Y(\mathbf{x})$ bằng sai phân trung tâm với bước $h$, và trả về hiệu của chúng làm $[X, Y](\mathbf{x})$.
2. Đi theo $X$, $Y$, $-X$ và $-Y$ từ $\mathbf{x}$, mỗi lần trong thời gian $t$, bằng @alg:vff-flow, và trả về điểm cuối trừ $\mathbf{x}$ làm độ hở.

Đầu ra: $[X, Y](\mathbf{x})$, với sai số cấp $h^2$, và độ hở, bằng $t^2 [X, Y](\mathbf{x}) + O(t^3)$.
:::

```go file=examples/G4/flow/flow.go region=bracket
// Bracket returns the Lie bracket [X, Y](x) = DY(x) X(x) - DX(x) Y(x) in coordinates, with the derivatives of the
// fields along X(x) and Y(x) by central differences with the step h.
func Bracket(X, Y Field, x []float64, h float64) []float64 {
    dyx := directional(Y, x, X(x), h)
    dxy := directional(X, x, Y(x), h)
    out := make([]float64, len(x))
    for i := range x {
        out[i] = dyx[i] - dxy[i]
    }
    return out
}

// directional returns DF(x) v = (F(x + hv) - F(x - hv))/(2h) for a field F.
func directional(F Field, x, v []float64, h float64) []float64 {
    p, m := F(axpy(x, h, v)), F(axpy(x, -h, v))
    out := make([]float64, len(x))
    for i := range x {
        out[i] = (p[i] - m[i]) / (2 * h)
    }
    return out
}

// Gap returns the point reached from x by following X, Y, -X and -Y for the time t each, minus x: the gap
// theta^Y_{-t} theta^X_{-t} theta^Y_t theta^X_t (x) - x, which is t^2 [X, Y](x) + O(t^3). Each flow takes n steps.
func Gap(X, Y Field, x []float64, t float64, n int) []float64 {
    y := Flow(X, x, t, n)
    y = Flow(Y, y, t, n)
    y = Flow(X, y, -t, n)
    y = Flow(Y, y, -t, n)
    return axpy(y, -1, x)
}
```

Các phép thử kiểm tra rằng $[\partial/\partial x, x \, \partial/\partial y] = \partial/\partial y$ tại $(0.4, -1.2)$, và $[L_x, L_y] = -L_z$ tại $(0.3, -0.5, 0.7)$, cả hai với sai số $10^{-9}$. Độ hở của $\partial/\partial x$ và $x \, \partial/\partial y$ tại gốc tọa độ với $t = 0.3$ là $(0, 0.09)$ với sai số $10^{-12}$, như đã tính ở trên. Với $L_x$ và $L_y$ tại $(0.3, -0.5, 0.7)$, với $50$ bước cho mỗi dòng, sai số $\lvert \mathrm{gap}/t^2 - [L_x, L_y] \rvert$ là

| $t$ | $0.2$ | $0.1$ | $0.05$ | $0.025$ |
| --- | --- | --- | --- | --- |
| sai số | $0.090874$ | $0.047944$ | $0.024611$ | $0.012465$ |

Nó giảm một nửa cùng với $t$, như số hạng $O(t^3)$ của @eq:vff-gap dự đoán.

::: check chk:vff-bracket
1. Tính $[x \, \partial/\partial y, \ y \, \partial/\partial x]$ trên $\mathbb{R}^2$.
2. Tính $[\partial/\partial x, \ e^x \, \partial/\partial y]$, và độ hở của bốn dòng từ gốc tọa độ.
3. Dùng @eq:vff-rotation-brackets để tìm $[L_x, [L_x, L_y]]$, và kiểm tra đồng nhất thức Jacobi cho $L_x$, $L_y$ và $L_z$.
:::
