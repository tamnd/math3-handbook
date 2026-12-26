---
title: Ánh xạ tuyến tính trong đồ họa máy tính
source: content/A1-linear-algebra/06-linear-maps/07-graphics.md
source_hash: "1b299057"
translator: agent
reviewed_by: ""
---

Một chương trình vẽ cảnh ba chiều dời mỗi vật thể đến vị trí của nó, xoay cảnh cho hướng về phía camera, rồi chiếu cảnh lên màn hình. Các phép xoay và các phép thay đổi kích thước là ánh xạ tuyến tính. Các phép dời là phép tịnh tiến, vốn không tuyến tính, còn phép chiếu thì chia cho độ sâu, cũng không tuyến tính. Thế nhưng mọi card đồ họa đều thực hiện tất cả các bước này dưới dạng tích của các ma trận cỡ $4 \times 4$. Mục này trình bày ý tưởng làm nên điều đó: thêm một tọa độ. Chương 3 đã gặp ý tưởng này trong @exr:translation-trick.

## Tọa độ thuần nhất

::: definition def:homogeneous-coordinates (Tọa độ thuần nhất)
**Tọa độ thuần nhất** của một điểm $\mathbf{x} = (x_1, \dots, x_n)$ của $\mathbb{R}^n$ là $n + 1$ số $(x_1, \dots, x_n, 1)$. Tổng quát hơn, mỗi vectơ $(y_1, \dots, y_n, w)$ của $\mathbb{R}^{n+1}$ với $w \neq 0$ cho điểm $(y_1/w, \dots, y_n/w)$ của $\mathbb{R}^n$.
:::

::: lean def:homogeneous-coordinates
:::

Như vậy một điểm có nhiều bộ tọa độ thuần nhất: $(1, 2, 1)$, $(2, 4, 2)$ và $(-3, -6, -3)$ đều cho điểm $(1, 2)$ của mặt phẳng. Ta chia cho thành phần cuối để tìm điểm. Phép chiếu phối cảnh ở dưới sẽ tận dụng chính sự tự do này. Trong mặt phẳng, ta viết thành phần thêm vào là tọa độ thứ ba, còn trong không gian, là tọa độ thứ tư $w$.

Giờ đây phép tịnh tiến mặt phẳng theo $(a, b)$ trở thành một tích ma trận:
$$ \begin{bmatrix} 1 & 0 & a \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} x + a \\ y + b \\ 1 \end{bmatrix} . $$
Ma trận này là một ánh xạ tuyến tính của $\mathbb{R}^3$. Đó là một phép trượt giữ mỗi mặt phẳng nằm ngang $z = c$ và trượt nó đi $c(a, b)$. Trên mặt phẳng $z = 1$, nơi chứa các điểm của mặt phẳng, nó trượt đi $(a, b)$, như @fig:homogeneous-translation cho thấy. Một ánh xạ không tuyến tính trong $\mathbb{R}^2$ trở thành dấu vết của một ánh xạ tuyến tính của $\mathbb{R}^3$.

::: figure fig:homogeneous-translation {fig=a1-homogeneous-translation width=0.7}
Phép tịnh tiến như một ánh xạ tuyến tính. Mặt phẳng $z = 1$ chứa một bản sao của $\mathbb{R}^2$, với điểm $(x, y)$ nằm ở $(x, y, 1)$. Phép trượt của $\mathbb{R}^3$ với ma trận ở trên giữ cố định gốc tọa độ và mặt phẳng $z = 0$, và trượt mặt phẳng $z = 1$ đi $(a, b)$. Hình vuông trên mặt phẳng $z = 1$ di chuyển đến hình vuông đã tịnh tiến.
:::

Các vectơ có $w = 0$ cũng mang một ý nghĩa. Ma trận tịnh tiến biến $(x, y, 0)$ thành $(x, y, 0)$: phép tịnh tiến dời các điểm, nhưng không thay đổi các hướng. Vì vậy các chương trình đồ họa dùng $w = 1$ cho điểm và $w = 0$ cho hướng, chẳng hạn hướng của ánh sáng hay hướng pháp tuyến của một mặt.

## Ánh xạ afin

Một ánh xạ tuyến tính theo sau bởi một phép tịnh tiến, $\mathbf{v} \mapsto A\mathbf{v} + \mathbf{t}$, là một ánh xạ afin. Phép quay quanh một điểm khác gốc tọa độ, phép đối xứng qua đường thẳng không đi qua gốc tọa độ, và mọi chuyển động của vật rắn đều là ánh xạ afin. Trong tọa độ thuần nhất, tất cả chúng đều là ma trận.

::: proposition prop:affine-matrix (Ánh xạ afin dưới dạng ma trận)
Cho $A$ là ma trận cỡ $n \times n$ và $\mathbf{t}$ là một vectơ của $\mathbb{R}^n$, và cho $M$ là ma trận cỡ $(n + 1) \times (n + 1)$
$$ M = \begin{bmatrix} A & \mathbf{t} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix} . $$
Khi đó $M$ biến tọa độ thuần nhất của $\mathbf{v}$ thành tọa độ thuần nhất của $A\mathbf{v} + \mathbf{t}$. Với một ánh xạ afin thứ hai $\mathbf{v} \mapsto B\mathbf{v} + \mathbf{s}$ có ma trận $N$, tích $MN$ là ma trận của ánh xạ hợp $\mathbf{v} \mapsto A(B\mathbf{v} + \mathbf{s}) + \mathbf{t}$.
:::

::: proof
Ta nhân theo khối, như ở @sec:blocks. Thứ nhất,
$$ \begin{bmatrix} A & \mathbf{t} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix}\begin{bmatrix} \mathbf{v} \\ 1 \end{bmatrix} = \begin{bmatrix} A\mathbf{v} + \mathbf{t} \\ 1 \end{bmatrix} . $$
Thứ hai,
$$ \begin{bmatrix} A & \mathbf{t} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix}\begin{bmatrix} B & \mathbf{s} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix} = \begin{bmatrix} AB & A\mathbf{s} + \mathbf{t} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix} , $$
đây là ma trận của $\mathbf{v} \mapsto AB\mathbf{v} + (A\mathbf{s} + \mathbf{t}) = A(B\mathbf{v} + \mathbf{s}) + \mathbf{t}$.
:::

::: example ex:rotation-about-point (Phép quay quanh một điểm)
Tìm ma trận của phép quay mặt phẳng một góc $90^\circ$ ngược chiều kim đồng hồ quanh điểm $\mathbf{c} = (2, 1)$. Ta dời $\mathbf{c}$ về gốc tọa độ, quay, rồi dời nó trở lại. Với $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, ánh xạ là $\mathbf{v} \mapsto R(\mathbf{v} - \mathbf{c}) + \mathbf{c} = R\mathbf{v} + (\mathbf{c} - R\mathbf{c})$. Vì $R\mathbf{c} = (-1, 2)$, phần tịnh tiến là $(3, -1)$, và
$$ M = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & -2 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 3 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix} . $$
Để kiểm tra, $M(2, 1, 1) = (2, 1, 1)$: tâm quay không dịch chuyển.
:::

Tích được viết từ phải sang trái, theo thứ tự ngược với các bước, như với mọi phép hợp ánh xạ. Bước đầu tiên đứng ở bên phải.

## Quy trình của bộ kết xuất

Trong không gian, các ma trận có cỡ $4 \times 4$. Bộ kết xuất, tức phần chương trình vẽ một cảnh, đưa mỗi vật thể qua ba bước, như @fig:graphics-pipeline cho thấy. [Ma trận mô hình]{.idx} đặt vật thể vào thế giới, bằng một phép co giãn, một phép quay và một phép tịnh tiến. [Ma trận nhìn]{.idx} dời thế giới sao cho camera nằm ở gốc tọa độ và nhìn dọc theo chiều âm của trục $z$. [Ma trận chiếu]{.idx} ánh xạ khung nhìn lên màn hình.

::: figure fig:graphics-pipeline {fig=a1-graphics-pipeline width=0.95}
Các bước của bộ kết xuất. (a) Một hình lập phương trong tọa độ mô hình riêng của nó, với một đỉnh ở gốc tọa độ. (b) Ma trận mô hình đặt nó vào thế giới, và camera, vẽ bằng một chấm ở gốc của hệ tọa độ nhìn của nó, nhìn về phía nó; các tia đi từ các đỉnh đến camera. (c) Phép chiếu vẽ hình lập phương lên màn hình, ở đó mặt xa trông nhỏ hơn mặt gần.
:::

Một cảnh có thể có hàng triệu góc, gọi là các đỉnh. Theo @prop:affine-matrix và quy tắc phối cảnh dưới đây, mỗi bước là một ma trận cỡ $4 \times 4$, và cả chuỗi là một tích duy nhất. Bộ kết xuất lập $M = P\,V\,M_{\text{model}}$ một lần cho mỗi vật thể, rồi thực hiện một tích ma trận với vectơ cho mỗi đỉnh.

## Phối cảnh

Đặt mắt ở gốc tọa độ, nhìn dọc theo chiều âm của trục $z$, và đặt màn hình trong mặt phẳng $z = -d$, cách mắt một khoảng $d$ về phía trước. Tia đi từ mắt đến một điểm $(x, y, z)$ với $z < 0$ cắt màn hình tại điểm
$$ \left( \frac{d\,x}{-z},\ \frac{d\,y}{-z} \right) , $$ {#eq:perspective}
theo tam giác đồng dạng: điểm nằm ở độ sâu $-z$, màn hình ở độ sâu $d$, nên mọi khoảng cách co lại theo tỉ số $d/(-z)$. @fig:perspective vẽ điều này nhìn từ bên cạnh. Ánh xạ này chia cho $z$, nên nó không tuyến tính và cũng không afin: một vật ở xa trông nhỏ. Nhưng trong tọa độ thuần nhất, phép chia không tốn gì. Ma trận
$$ P = \begin{bmatrix} d & 0 & 0 & 0 \\ 0 & d & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & -1 & 0 \end{bmatrix} $$
biến $(x, y, z, 1)$ thành $(d\,x,\ d\,y,\ 1,\ -z)$. Vectơ này có $w = -z$, và chia cho $w$ ta được điểm $\bigl(d\,x/(-z),\ d\,y/(-z),\ 1/(-z)\bigr)$. Hai thành phần đầu của nó chính là @eq:perspective. Thành phần thứ ba $1/(-z)$ lớn hơn với các điểm gần mắt hơn, nên bộ kết xuất có thể dùng nó để quyết định mặt nào che khuất mặt nào.

::: figure fig:perspective {fig=a1-perspective width=0.95}
Phép chiếu phối cảnh. (a) Hình nhìn từ bên cạnh: mắt ở gốc tọa độ, màn hình ở độ sâu $d$. Hai điểm ở độ sâu 2 và 4 có cùng độ cao được chiếu thành các độ cao theo tỉ lệ $2 : 1$. (b) Lưới của một sàn nhà phía dưới mắt. Các đường chạy ra xa mắt song song trong không gian, nhưng ảnh của chúng gặp nhau tại một điểm của màn hình, gọi là điểm tụ.
:::

Chẳng hạn, với $d = 2$, điểm $(1, 2, -4)$ biến thành $(2, 4, 1, 4)$, tức điểm $(0.5, 1)$ của màn hình. Các điểm $(1, 2, -4 - t)$ ở xa hơn biến thành $\bigl(2/(4 + t),\ 4/(4 + t)\bigr)$, dần tới $(0, 0)$ khi $t$ tăng.

Điều này giải thích các điểm tụ trong một bức vẽ. Một đường thẳng $\mathbf{p} + t\mathbf{u}$ trong không gian có tọa độ thuần nhất $(\mathbf{p} + t\mathbf{u}, 1)$, và cùng điểm đó cũng được cho bởi $(\mathbf{p}/t + \mathbf{u},\ 1/t)$. Khi $t$ tăng, bộ này dần tới $(\mathbf{u}, 0)$, tức hướng của đường thẳng. Vậy mọi đường thẳng có hướng $\mathbf{u}$ đều có ảnh dần tới cùng một điểm, là hình chiếu của $(\mathbf{u}, 0)$. Với $\mathbf{u} = (0, 0, -1)$, đó là tâm màn hình, như trong @fig:perspective.

## Thuật toán

::: algorithm alg:graphics-pipeline (Chiếu một cảnh)
1. với mỗi vật thể, lập ma trận mô hình $M_{\text{model}}$ của nó dưới dạng tích của các phép co giãn, phép quay và phép tịnh tiến
2. lập ma trận nhìn $V$ của camera và ma trận chiếu $P$
3. lập tích $M = P\,V\,M_{\text{model}}$
4. với mỗi đỉnh $\mathbf{p}$ của vật thể, đặt $\mathbf{q} = M(\mathbf{p}, 1)$
5. | nếu $q_w \le 0$, bỏ qua $\mathbf{p}$: nó nằm sau mắt
6. | vẽ điểm $(q_x/q_w,\ q_y/q_w)$ của màn hình
:::

Trong Go, một điểm nhận tọa độ cuối bằng 1, còn phép tịnh tiến và ánh xạ tuyến tính trở thành ma trận cỡ $4 \times 4$:

```go file=examples/A1/graphics/transform.go region=homogeneous
// Point returns the homogeneous coordinates (x, y, z, 1) of a point.
func Point(x, y, z float64) Vec4 { return Vec4{x, y, z, 1} }

// Translate returns the matrix of the translation by (a, b, c): the
// identity with the vector of the translation in its last column.
func Translate(a, b, c float64) Mat4 {
    m := Identity()
    m[0][3], m[1][3], m[2][3] = a, b, c
    return m
}

// Linear returns the matrix that applies the 3 by 3 matrix l to the
// first three coordinates and keeps w.
func Linear(l [3][3]float64) Mat4 {
    m := Identity()
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            m[i][j] = l[i][j]
        }
    }
    return m
}

// Apply returns the product m p.
func (m Mat4) Apply(p Vec4) Vec4 {
    var q Vec4
    for i := 0; i < 4; i++ {
        for j := 0; j < 4; j++ {
            q[i] += m[i][j] * p[j]
        }
    }
    return q
}

```

Hàm `Compose` nhận các bước theo thứ tự chúng tác động và nhân mỗi bước mới vào bên trái:

```go file=examples/A1/graphics/transform.go region=compose
// Mul returns the product ab, the matrix of the map "first b, then a".
func Mul(a, b Mat4) Mat4 {
    var c Mat4
    for i := 0; i < 4; i++ {
        for k := 0; k < 4; k++ {
            for j := 0; j < 4; j++ {
                c[i][j] += a[i][k] * b[k][j]
            }
        }
    }
    return c
}

// Compose returns one matrix for the steps in the order in which they
// act: Compose(model, view, proj) is the product proj view model.
func Compose(steps ...Mat4) Mat4 {
    c := Identity()
    for _, s := range steps {
        c = Mul(s, c) // the new step acts after the steps before it
    }
    return c
}

```

Ma trận camera và phép chia cho $w$ của bước 5 và bước 6:

```go file=examples/A1/graphics/transform.go region=project
// Perspective returns the matrix of a camera at the origin that looks
// along the negative z-axis at the screen z = -d. It sends (x, y, z, 1)
// to (d x, d y, 1, -z), so the division by w = -z gives the point
// (d x / (-z), d y / (-z)) of the screen, and 1/(-z) for the depth.
func Perspective(d float64) Mat4 {
    return Mat4{{d, 0, 0, 0}, {0, d, 0, 0}, {0, 0, 0, 1}, {0, 0, -1, 0}}
}

// Project divides by w and returns the point (x/w, y/w) of the screen.
// It returns false for w <= 0: such a point lies behind the camera, or it
// is a direction, which has no place on the screen.
func Project(p Vec4) (x, y float64, ok bool) {
    if p[3] <= 0 {
        return 0, 0, false
    }
    return p[0] / p[3], p[1] / p[3], true
}

```

Các bộ kết xuất thực tế dùng một ma trận chiếu có thêm hai số, độ sâu gần nhất và xa nhất mà chúng vẽ, và chúng co giãn độ sâu về một khoảng cố định. Dạng của nó giống $P$ ở đây: hàng cuối chép $-z$ vào $w$. Các phép thử của tệp kiểm tra ví dụ ở trên, điểm tụ và thứ tự các bước.

::: pitfall pit:transform-order
Thứ tự các thừa số có ý nghĩa. Quay quanh gốc tọa độ rồi tịnh tiến không giống với tịnh tiến rồi quay: cách thứ hai đưa vật thể đi vòng quanh gốc tọa độ trên một đường tròn. Hãy viết tích với bước đầu tiên ở bên phải, hoặc dùng một hàm như `Compose` nhận các bước theo đúng thứ tự của chúng.
:::

::: pitfall pit:w-zero
Phép chia cho $w$ không phải là một tích ma trận, nên nó đến sau cùng, sau mọi phép nhân. Một điểm có $w = 0$ là một hướng và không có chỗ trên màn hình. Một điểm có $w < 0$ sau phép chiếu nằm sau mắt. Chia cho $w$ vẫn cho nó một điểm trên màn hình, nhưng là điểm sai, nên bộ kết xuất phải loại bỏ nó trước.
:::

Thư viện Lean của cuốn sách này viết tọa độ thuần nhất với kiểu chỉ số `Fin n ⊕ Unit`, để tọa độ thêm vào có chỉ số riêng của nó, và lập ma trận của @prop:affine-matrix từ bốn khối bằng `Matrix.fromBlocks` của Mathlib. Khi đó hai khẳng định của mệnh đề được suy ra từ các quy tắc nhân ma trận khối.

::: lean prop:affine-matrix
:::

::: check chk:graphics
1. Viết ma trận cỡ $3 \times 3$ của phép tịnh tiến mặt phẳng theo $(-1, 3)$, và áp dụng nó cho điểm $(2, 2)$.
2. Tìm ma trận của phép quay mặt phẳng một góc $180^\circ$ quanh điểm $(1, 1)$.
3. Với $d = 1$, điểm $(3, 0, -6)$ hiện lên ở đâu trên màn hình? Còn điểm $(3, 0, -12)$ thì sao?
:::
