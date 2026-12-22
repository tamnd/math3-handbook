---
title: Holonomy
source: content/G3-curves-and-surfaces/09-local-gauss-bonnet/05-lgb-holonomy.md
source_hash: "b802d072"
translator: agent
reviewed_by: ""
---

Đứng tại cực bắc với một mũi tên chỉ dọc theo kinh tuyến $0^\circ$. Đi xuống theo kinh tuyến này đến xích đạo và giữ mũi tên song song, sao cho nó luôn chỉ về hướng nam. Đi về hướng đông dọc theo xích đạo đến kinh độ $90^\circ$: mũi tên vẫn chỉ về hướng nam, vuông góc với đường đi của bạn. Đi ngược lên cực: mũi tên chỉ về hướng nam, giờ ở ngay sau lưng bạn. Tại cực nó chỉ dọc theo kinh tuyến $90^\circ$, nên nó đã quay một góc vuông, dù bạn chưa bao giờ xoay nó. @fig:lgb-holonomy cho thấy chuyến đi. Góc $\pi/2$ là diện tích của tam giác mà chuyến đi vòng quanh, và mục này chứng minh rằng đó không phải là ngẫu nhiên.

::: figure fig:lgb-holonomy {fig=g3-lgb-holonomy width=0.7}
Một vectơ được dời bằng phép chuyển song song quanh tam giác trắc địa có các đỉnh tại cực bắc và tại các kinh độ $0^\circ$ và $90^\circ$ của xích đạo (các mũi tên đậm). Nó bắt đầu tại cực dọc theo kinh tuyến thứ nhất (mũi tên màu) và trở về dọc theo kinh tuyến thứ hai (mũi tên màu), đã quay một góc $\pi/2$, bằng diện tích của tam giác.
:::

## Góc holonomy

Chương 8 định nghĩa phép chuyển song song dọc theo một đường cong: với mỗi vectơ tiếp xúc $\mathbf{w}_0$ tại điểm đầu có đúng một trường song song $\mathbf{w}$ dọc theo đường cong với $\mathbf{w}(0) = \mathbf{w}_0$. Dọc theo một đa giác cong ta chuyển dọc theo lần lượt từng cạnh, và trên mỗi cạnh bắt đầu với vectơ mà cạnh trước nó kết thúc. Kết quả là một trường liên tục $\mathbf{w}$ dọc theo toàn bộ đường cong, song song trên mỗi cạnh.

Một trường song song giữ nguyên độ dài, vì $(\mathbf{w} \cdot \mathbf{w})' = 2\,\mathbf{w}' \cdot \mathbf{w} = 2\,\frac{D\mathbf{w}}{dt} \cdot \mathbf{w} = 0$, do $\mathbf{w}' - D\mathbf{w}/dt$ pháp tuyến với mặt. Nó cũng giữ nguyên góc: nếu $\mathbf{v}$ và $\mathbf{w}$ là các trường song song đơn vị dọc theo một cạnh và $\varphi$ là một góc từ $\mathbf{v}$ đến $\mathbf{w}$, thì $\varphi' = 0$ theo @thm:lgb-angle-derivative. Dọc theo một đa giác cong $\varphi$ liên tục, theo @thm:gpc-lifting, và là hằng trên mỗi cạnh, nên nó là hằng.

Bây giờ cho $\boldsymbol{\alpha} \colon [0, \ell] \to S$ là một đa giác cong đóng trên một mặt định hướng, với $\boldsymbol{\alpha}(0) = \boldsymbol{\alpha}(\ell) = \mathbf{p}$. Cho $\mathbf{v}$ là trường song song dọc theo nó với một vectơ đơn vị $\mathbf{v}(0)$. Cho $\Delta$ là một góc từ $\mathbf{v}(0)$ đến $\mathbf{v}(\ell)$ trong mặt phẳng tiếp xúc $T_{\mathbf{p}}S$, sao cho $\mathbf{v}(\ell)$ là $\mathbf{v}(0)$ quay một góc $\Delta$. Với một trường song song đơn vị thứ hai $\mathbf{w}$, góc từ $\mathbf{v}$ đến $\mathbf{w}$ là như nhau tại $0$ và tại $\ell$. Vậy $\mathbf{w}(\ell)$ là $\mathbf{w}(0)$ quay cùng góc $\Delta$. Vì phép chuyển song song giữ nguyên độ dài, điều này đúng với mọi vectơ tiếp xúc tại $\mathbf{p}$, dù độ dài của nó là bao nhiêu.

::: definition def:lgb-holonomy (Góc holonomy)
Cho $\boldsymbol{\alpha}$ là một đa giác cong đóng trên một mặt định hướng, với $\boldsymbol{\alpha}(0) = \boldsymbol{\alpha}(\ell) = \mathbf{p}$. **Góc holonomy** của $\boldsymbol{\alpha}$ là số $\Delta$ sao cho phép chuyển song song dọc theo $\boldsymbol{\alpha}$ biến mỗi vectơ tiếp xúc tại $\mathbf{p}$ thành chính vectơ đó quay một góc $\Delta$ trong $T_{\mathbf{p}}S$. Nó được xác định sai khác một bội của $2\pi$.
:::

::: lean def:lgb-holonomy
:::

Trong mặt phẳng một trường song song là hằng, nên mọi đường cong đóng đều có góc holonomy $0$. Trên một mặt, góc holonomy đo mặt cách một mặt phẳng bao xa ở bên trong đường cong.

## Định lý holonomy

::: theorem thm:lgb-holonomy (Holonomy và độ cong)
Cho $R$ là một miền đơn của một mặt định hướng, và cho $\boldsymbol{\alpha}$ là biên định hướng dương của nó. Khi đó góc holonomy của $\boldsymbol{\alpha}$ là
$$ \Delta = \iint_R K\,dA \pmod{2\pi} . $$ {#eq:lgb-holonomy}
:::

::: proof
Cho $\mathbf{x} \colon U \to S$ là bản đồ dương và $D \subseteq U$ là miền của @def:lgb-simple-region, với hệ khung $\mathbf{e}_1$, $\mathbf{e}_2$ và các hàm $a$ và $b$ của @sec:lgb-angles. Cho $\mathbf{w}$ là một trường song song đơn vị dọc theo $\boldsymbol{\alpha}(s) = \mathbf{x}(u(s), v(s))$. Ánh xạ $s \mapsto (\mathbf{w} \cdot \mathbf{e}_1, \ \mathbf{w} \cdot \mathbf{e}_2)$ liên tục trên $[0, \ell]$, nên theo @thm:gpc-lifting nó có một hàm góc liên tục $\psi$. Trên mỗi cạnh $\psi$ khả vi, và $\psi' = -(au' + bv')$ theo @eq:lgb-parallel. Vậy
$$ \psi(\ell) - \psi(0) = -\oint_{\boldsymbol{\beta}} a\,du + b\,dv = \iint_R K\,dA , $$
trong đó bước thứ hai là định lý Green cùng với @eq:lgb-frame-curvature, như trong chứng minh của @thm:lgb-gauss-bonnet. Tại $s = 0$ và $s = \ell$ đường cong ở cùng một điểm $\mathbf{p}$, nơi hệ khung là như nhau. Vậy $\mathbf{w}(\ell)$ là $\mathbf{w}(0)$ quay một góc $\psi(\ell) - \psi(0)$.
:::

Chứng minh này ngắn hơn chứng minh của @thm:lgb-gauss-bonnet: nó không cần định lý quay tiếp tuyến, vì một trường song song, khác với tiếp tuyến của biên, không quay tại các đỉnh. Góc holonomy hoàn toàn không phụ thuộc vào các góc của đường cong.

Với chuyến đi ở đầu mục, tam giác là một phần tám mặt cầu đơn vị, có diện tích $\pi/2$, nên $\Delta = \pi/2$. Với vĩ tuyến $v = v_0$ của mặt cầu đơn vị, chạy về hướng đông, miền bên trái là chỏm cầu ở phía bắc nó, có diện tích $2\pi(1 - \sin v_0)$. Vậy $\Delta = 2\pi(1 - \sin v_0) = -2\pi\sin v_0 \pmod{2\pi}$, chính là góc quay mà @ex:lgb-latitude tìm ra từ hệ khung. Khi $v_0$ gần $\pi/2$, chỏm cầu nhỏ và $\Delta$ cũng vậy. Trên xích đạo góc quay bằng $0$, và bán cầu có diện tích $2\pi$.

## Con lắc Foucault

Năm 1851 Léon Foucault treo một quả cầu nặng vào một sợi dây dài ở Paris và thả cho nó dao động [@foucault1851]. Một con lắc loại này là một **con lắc Foucault**. Qua nhiều giờ, mặt phẳng dao động quay chậm so với sàn nhà, theo chiều kim đồng hồ khi nhìn từ trên xuống. Trái Đất quay bên dưới con lắc, và phép chuyển song song dọc theo một vĩ tuyến giải thích tốc độ quay.

::: proposition prop:lgb-foucault (Chuyển quanh một vĩ tuyến)
Cho $\mathbf{w}$ là một trường song song dọc theo vĩ tuyến $v = v_0$ của mặt cầu đơn vị, chạy một vòng về hướng đông. Góc của nó so với hướng đông $\mathbf{e}_1$ giảm với tốc độ không đổi $\sin v_0$ trên mỗi radian kinh độ, và sau một vòng nó đã giảm một lượng $2\pi\sin v_0$.
:::

::: proof
Đây là @eq:lgb-parallel với $a = \sin v_0$, $b = 0$ và $v' = 0$, như trong @ex:lgb-latitude: $\psi' = -\sin v_0 \, u'$.
:::

Trong mô hình, điểm treo di chuyển cùng Trái Đất dọc theo vĩ tuyến của nơi đó, một vòng trong một ngày thiên văn dài $23.93$ giờ. Hướng dao động của con lắc là một vectơ nằm ngang, tiếp xúc với mặt cầu. Các lực tác dụng lên quả cầu, trọng lực và lực kéo của sợi dây, nằm trong mặt phẳng thẳng đứng của dao động, nên không có gì xoay mặt phẳng này quanh phương thẳng đứng. Hướng của nó chỉ thay đổi đúng bằng mức phương thẳng đứng thay đổi, nghĩa là đạo hàm của nó pháp tuyến với mặt cầu: nó là một trường song song. Sàn nhà, với các hướng đông và bắc của nó, quay cùng Trái Đất. Vậy theo @prop:lgb-foucault mặt phẳng dao động quay theo chiều kim đồng hồ so với sàn nhà ở bán cầu bắc, một góc $360^\circ\sin v_0$ trong một ngày thiên văn. Tại cực bắc đây là một vòng trọn trong một ngày: ở đó Trái Đất quay bên dưới con lắc. Trên xích đạo mặt phẳng không quay. Ở giữa, một vòng trọn mất $23.93/\sin v_0$ giờ. @fig:lgb-foucault cho thấy góc quay trong một ngày ứng với mỗi vĩ độ, và @exr:lgb-paris yêu cầu các con số ở Paris.

::: figure fig:lgb-foucault {fig=g3-lgb-foucault width=1.0}
Con lắc Foucault. (a) Góc mà mặt phẳng dao động quay được trong một ngày thiên văn, $360^\circ \sin v_0$, theo vĩ độ $v_0$; dấu chấm đánh dấu Paris, ở $48.85^\circ$ bắc. Giá trị âm nghĩa là quay ngược chiều kim đồng hồ, ở bán cầu nam. (b) Số giờ cho một vòng trọn, $23.93/\lvert \sin v_0 \rvert$.
:::

## Holonomy bằng máy tính

Định lý holonomy có thể được kiểm tra bằng một chương trình dời một vectơ dọc theo một đường cong và so sánh góc quay với tích phân của $K$. Một trường tiếp xúc $\mathbf{w}$ dọc theo một đường cong $\boldsymbol{\alpha}(t)$ là song song khi $\mathbf{w}'$ pháp tuyến với mặt. Vì $\mathbf{w} \cdot \mathbf{N} = 0$, phần pháp tuyến của $\mathbf{w}'$ là $(\mathbf{w}' \cdot \mathbf{N})\mathbf{N} = -(\mathbf{w} \cdot \mathbf{N}')\mathbf{N}$, nên một trường song song là nghiệm của phương trình tuyến tính
$$ \mathbf{w}' = -(\mathbf{w} \cdot \mathbf{N}')\,\mathbf{N} , $$ {#eq:lgb-transport-ode}
trong đó $\mathbf{N}(t)$ là pháp tuyến đơn vị tại $\boldsymbol{\alpha}(t)$.

::: algorithm alg:lgb-holonomy (Holonomy của một đường cong đóng)
Đầu vào: một bản đồ $\mathbf{x}$, một đường cong đóng cho bởi các mảnh $t \mapsto (u(t), v(t))$, $0 \le t \le 1$, và một số bước $n$ trên mỗi mảnh.

1. Bắt đầu với $\mathbf{w} = \mathbf{x}_u/\lVert \mathbf{x}_u \rVert$ tại điểm đầu tiên.
2. Trên mỗi mảnh, thực hiện $n$ bước của phương pháp Runge-Kutta cổ điển cho @eq:lgb-transport-ode, với $\mathbf{N}'$ tính bằng sai phân trung tâm. Sau mỗi bước, bỏ đi phần pháp tuyến của $\mathbf{w}$ tại điểm mới và khôi phục độ dài của nó.
3. Trả về góc từ vectơ đầu tiên $\mathbf{w}_0$ đến vectơ cuối cùng $\mathbf{w}_1$, dưới dạng $\operatorname{atan2}(\mathbf{N} \cdot (\mathbf{w}_0 \times \mathbf{w}_1), \ \mathbf{w}_0 \cdot \mathbf{w}_1)$.
:::

::: lean alg:lgb-holonomy
:::

```go file=examples/G3/holonomy/holonomy.go region=transport
// normal returns the unit normal x_u x x_v / |x_u x x_v| of x at the point c(t) of the piece c.
func normal(x surface.Patch, c Piece, t, h float64) Vec {
    u, v := c(t)
    n, _, _ := surface.Normal(x, u, v, h, 0)
    return n
}

// rate returns w' = -<w, N'> N at the parameter t of the piece c, the equation of a parallel field along a curve
// on a surface: the derivative of a parallel field is normal to the surface. N' comes from central differences
// with the step h.
func rate(x surface.Patch, c Piece, t float64, w Vec, h float64) Vec {
    n := normal(x, c, t, h)
    dn := normal(x, c, t+h, h).Sub(normal(x, c, t-h, h)).Scale(1 / (2 * h))
    return n.Scale(-w.Dot(dn))
}

// Transport moves the tangent vector w along the pieces of a closed curve on x, with n steps of the classical
// Runge-Kutta method on each piece. After each step it takes away the normal part of w and restores the length,
// which the exact solution keeps. It returns the vector at the end of the last piece.
func Transport(x surface.Patch, pieces []Piece, w Vec, n int, h float64) Vec {
    length := w.Norm()
    dt := 1 / float64(n)
    for _, c := range pieces {
        for i := 0; i < n; i++ {
            t := float64(i) * dt
            k1 := rate(x, c, t, w, h)
            k2 := rate(x, c, t+dt/2, w.Add(k1.Scale(dt/2)), h)
            k3 := rate(x, c, t+dt/2, w.Add(k2.Scale(dt/2)), h)
            k4 := rate(x, c, t+dt, w.Add(k3.Scale(dt)), h)
            w = w.Add(k1.Add(k2.Scale(2)).Add(k3.Scale(2)).Add(k4).Scale(dt / 6))
            nn := normal(x, c, t+dt, h)
            w = w.Sub(nn.Scale(w.Dot(nn)))
            w = w.Scale(length / w.Norm())
        }
    }
    return w
}

// Holonomy returns the angle in (-pi, pi] by which parallel transport along the closed curve turns the unit
// vector x_u/|x_u| at its start, measured in the tangent plane with the orientation of x_u x x_v.
func Holonomy(x surface.Patch, pieces []Piece, n int, h float64) float64 {
    u, v := pieces[0](0)
    xu, _ := surface.Partials(x, u, v, h)
    w0 := xu.Scale(1 / xu.Norm())
    w1 := Transport(x, pieces, w0, n, h)
    nn := normal(x, pieces[0], 0, h)
    return math.Atan2(nn.Dot(w0.Cross(w1)), w0.Dot(w1))
}
```

Các bài kiểm thử chạy thuật toán trên các vĩ tuyến của mặt cầu đơn vị và trên các hình chữ nhật $[u_0, u_1] \times [v_0, v_1]$ trong bản đồ $\mathbf{x}(u, v) = ((2 + \cos v)\cos u, \ (2 + \cos v)\sin u, \ \sin v)$ của một mặt xuyến. Ở đó $K\,dA = \cos v\,du\,dv$, nên tích phân của $K$ trên ảnh của hình chữ nhật là $(u_1 - u_0)(\sin v_1 - \sin v_0)$. Với $300$ bước trên mỗi cạnh:

| hình chữ nhật | góc holonomy | $\iint K\,dA$ |
|:--|--:|--:|
| $[0, 1] \times [-0.5, 0.7]$ | $1.123643$ | $1.123643$ |
| $[0.3, 2.5] \times [1, 2.8]$ | $-1.114262$ | $-1.114262$ |
| $[1, 1.8] \times [2, 4]$ | $-1.332880$ | $-1.332880$ |
| $[0, 0.6] \times [-2, 2]$ | $1.091157$ | $1.091157$ |

Hai cột khớp nhau đến chín chữ số. Hình chữ nhật thứ ba nằm trên nửa trong của mặt xuyến, nơi $K < 0$, và vectơ quay theo chiều kim đồng hồ. Hình chữ nhật thứ hai vươn một chút sang nửa ngoài, và hình chữ nhật thứ tư trải qua cả hai nửa.

::: check chk:lgb-holonomy
1. Tìm góc holonomy của biên của chỏm cầu $z \ge \frac12$ của mặt cầu đơn vị.
2. Trên một mặt trụ, một vectơ được dời quanh một đường tròn $v = \text{const}$. Nó quay bao nhiêu? Vì sao @thm:lgb-holonomy không áp dụng được?
3. Ở đâu trên Trái Đất một con lắc Foucault mất hai ngày cho một vòng trọn?
:::
