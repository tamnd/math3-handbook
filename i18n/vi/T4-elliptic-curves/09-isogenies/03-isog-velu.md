---
title: "Công thức Vélu"
source: content/T4-elliptic-curves/09-isogenies/03-isog-velu.md
source_hash: "b2351129"
translator: agent
reviewed_by: ""
---

Mọi nhóm con hữu hạn đều là hạt nhân của một đẳng giống, với các công thức tường minh.

## Thương theo các nhóm con hữu hạn

Cho $G$ là một nhóm con hữu hạn của $E(\overline{K})$. Để có một hàm là hằng trên các lớp kề $P + G$, ta cộng các giá trị của $x$ trên lớp kề:
$$ X(P) = x(P) + \sum_{T \in G,\ T \neq O} \bigl(x(P + T) - x(T)\bigr) . $$ {#eq:isog-velu-sum}
Các hằng số $x(T)$ làm cho khai triển của nó gần $O$ bắt đầu giống như khai triển của $x$. Các công thức cộng biến nó thành một hàm hữu tỉ của $x(P)$, và điều này cho định lý tiếp theo của Vélu [@velu1971].

::: theorem thm:isog-velu (Công thức Vélu)
Cho $E$ là đường cong @eq:isog-curve và $G$ là một nhóm con hữu hạn của $E(\overline{K})$. Cho $S$ chứa đúng một điểm từ mỗi cặp $\{Q, -Q\}$ với $Q \in G$, $Q \neq O$. Với $Q = (x_Q, y_Q) \in S$, đặt
$$ g_Q = f'(x_Q) , \qquad v_Q = \begin{cases} g_Q & \text{if } 2Q = O , \\ 2g_Q & \text{otherwise} , \end{cases} \qquad u_Q = 4f(x_Q) , $$
và đặt $v = \sum_{Q \in S} v_Q$ và $w = \sum_{Q \in S}(u_Q + x_Qv_Q)$. Khi đó
$$ E' : \ y^2 = x^3 + a_2x^2 + (a_4 - 5v)x + (a_6 - 4a_2v - 7w) $$ {#eq:isog-velu-curve}
là một đường cong eliptic, và $\phi(x, y) = (X, \ y\,X')$, trong đó $X'$ là đạo hàm của
$$ X = x + \sum_{Q \in S}\Bigl(\frac{v_Q}{x - x_Q} + \frac{u_Q}{(x - x_Q)^2}\Bigr) , $$ {#eq:isog-velu-map}
là một đẳng giống tách được $E \to E'$ có hạt nhân $G$ và bậc $\#G$. Nếu $\prod_{Q \in S}(x - x_Q)$ có các hệ số trong $K$ thì $E'$ và $\phi$ được định nghĩa trên $K$.
:::

Ta không chứng minh định lý này; xem [@velu1971] hoặc [@washington2008, Section 12.3]. Nói vắn tắt, @eq:isog-velu-map bằng @eq:isog-velu-sum, nên nó là hằng trên các lớp kề của $G$, với các cực điểm tại các điểm của $G$. @exr:isog-velu1971 làm trường hợp cấp 2. Các công thức cho $v$ và $w$ gộp lại là **công thức Vélu**, và $E'$ được viết là $E/G$.

Bậc có thể đọc ra từ @eq:isog-velu-map. Nếu $t$ điểm của $G$ có cấp 2 và $\#G = 1 + t + 2m$, thì mẫu số của $X$ có bậc $t + 2m$ và tử số có bậc lớn hơn một đơn vị. Chúng nguyên tố cùng nhau, vì $v_Q = f'(x_Q) \neq 0$ khi $2Q = O$ và $u_Q = 4y_Q^2 \neq 0$ trong trường hợp còn lại. Vì tọa độ thứ hai là $y\,X'$, ta có $s = X'$ và $c_\phi = 1$ trong @lem:isog-differential. Cho $K$ là trường hoàn thiện, hoặc cho các điểm của $G$ có tọa độ tách được trên $K$. Khi đó điều kiện về $K$ được thỏa mãn khi mọi tự đẳng cấu của $\overline{K}$ trên $K$ ánh xạ $G$ vào chính nó.

::: algorithm alg:isog-velu (Công thức Vélu)
Đầu vào: $a_2, a_4, a_6$; các tọa độ thứ nhất $x_Q$ của một tập $S$ như trong @thm:isog-velu, mỗi tọa độ được đánh dấu là có cấp 2 hay không.
1. $v \gets 0$; $w \gets 0$
2. với mỗi $x_Q$:
3. | $g \gets 3x_Q^2 + 2a_2x_Q + a_4$; $v_Q \gets g$ nếu có cấp 2, ngược lại $2g$; $u_Q \gets 4f(x_Q)$
4. | $v \gets v + v_Q$; $w \gets w + u_Q + x_Qv_Q$
5. trả về $a_2$, $a_4 - 5v$, $a_6 - 4a_2v - 7w$
:::

Gói `examples/T4/isogeny` làm việc trên $\mathbb{Q}$ và $\mathbb{F}_p$. Một hạt nhân là một danh sách các tọa độ thứ nhất kèm một cờ cho cấp 2.

```go file=examples/T4/isogeny/velu.go region=velu
// Velu returns the curve E/G: with v = sum v_Q and w = sum (u_Q + x_Q v_Q),
// it is y^2 = x^3 + a2 x^2 + (a4 - 5v) x + (a6 - 4 a2 v - 7w).
func Velu[E any](c *ellcurve.Curve[E], k Kernel[E]) (*ellcurve.Curve[E], error) {
    F := c.F
    if !F.Equal(c.A1, F.Zero()) || !F.Equal(c.A3, F.Zero()) {
        return nil, ErrForm
    }
    vs, us := terms(c, k)
    v, w := F.Zero(), F.Zero()
    for i := range vs {
        v = F.Add(v, vs[i])
        w = F.Add(w, F.Add(us[i], F.Mul(k.X[i], vs[i])))
    }
    A4 := F.Sub(c.A4, F.Mul(F.Int(5), v))
    A6 := F.Sub(F.Sub(c.A6, F.Mul(F.Mul(F.Int(4), c.A2), v)), F.Mul(F.Int(7), w))
    return ellcurve.New(F, F.Zero(), c.A2, F.Zero(), A4, A6), nil
}

```

## Các ví dụ

Với $y^2 = x^3 - x$ và $G = \{O, (0, 0)\}$ ta có $g = f'(0) = -1$, $v = -1$, $u = 0$ và $w = 0$. Vậy $E'$ là $y^2 = x^3 + 4x$, và $X = x - 1/x$ là ánh xạ của @fig:isog-opening. Nếu dùng $(1, 0)$ thay vào đó thì $v = f'(1) = 2$ và $w = 2$, cho ta $y^2 = x^3 - 11x - 14$. Với $(-1, 0)$ ta được $y^2 = x^3 - 11x + 14$. Đây là các đường cong của @fig:isog-kernel, và `TestTwoIsogenyX3MinusX` kiểm tra cả ba.

Đẳng giống bậc 2 của Chương 4 là một trường hợp của công thức Vélu, sau một phép tịnh tiến $x$.

::: proposition prop:isog-two-isogeny (Đẳng giống bậc 2 của Chương 4)
Cho $E : y^2 = x^3 + ax^2 + bx$ với $b(a^2 - 4b) \neq 0$, và $T = (0, 0)$. Công thức Vélu cho $\{O, T\}$ cho $y^2 = (x + a)(x^2 - 4b)$, và phép tịnh tiến $x \mapsto x - a$ đưa nó về $\bar{E}$. Ánh xạ $\phi$ của @prop:mord-two-isogeny là đẳng giống Vélu theo sau bởi phép tịnh tiến này. Nó là một đẳng giống tách được bậc 2 có hạt nhân $\{O, T\}$.
:::

::: proof
Ở đây $g = f'(0) = b$, nên $v = b$, $u = 0$ và $w = 0$. Khi đó $a_4 - 5v = -4b$ và $a_6 - 4a_2v - 7w = -4ab$, cho ta $y^2 = x^3 + ax^2 - 4bx - 4ab = (x + a)(x^2 - 4b)$. Phép tịnh tiến $x \mapsto x - a$ biến đa thức bậc ba này thành $x(x^2 - 2ax + a^2 - 4b)$, đa thức bậc ba của $\bar{E}$. Ánh xạ Vélu có $X = x + b/x$. Ánh xạ của Chương 4 có tọa độ thứ nhất
$$ \frac{y^2}{x^2} = \frac{x^2 + ax + b}{x} = X + a , $$
và tọa độ thứ hai $y(x^2 - b)/x^2 = y\,X'$. Vậy nó là đẳng giống Vélu theo sau bởi phép tịnh tiến, và @thm:isog-velu cho bậc và hạt nhân của nó.
:::

Trên $y^2 = x^3 + 1$ ta có $\psi_3 = 3x(x^3 + 4)$, và $x_Q = 0$ cho $G = \{O, (0, 1), (0, -1)\}$. Ở đây $g = 0$, $v = 0$, $u = 4$ và $w = 4$. Vậy $E'$ là $y^2 = x^3 - 27$, với
$$ \phi(x, y) = \Bigl(x + \frac{4}{x^2}, \ y\Bigl(1 - \frac{8}{x^3}\Bigr)\Bigr) . $$
Nhóm xoắn hữu tỉ của $E$ là nhóm cyclic cấp 6, sinh bởi $P = (2, 3)$, với $2P = (0, 1)$, $3P = (-1, 0)$ và $4P = (0, -1)$. Lớp kề $P + G = \{(2, 3), (-1, 0), (2, -3)\}$ đi tới điểm $(3, 0)$ cấp 2 trên $E'$ (@fig:isog-velu).

::: figure fig:isog-velu {fig=t4-isog-velu width=0.95}
Đẳng giống bậc 3 từ $y^2 = x^3 + 1$ (bên trái) tới $y^2 = x^3 - 27$ (bên phải), với hạt nhân $G = \{O, (0, 1), (0, -1)\}$. Hai vòng tròn rỗng là các điểm của $G$ khác $O$; chúng đi tới $O'$. Ba chấm đặc là lớp kề $\{(2, 3), (-1, 0), (2, -3)\}$, và ba mũi tên đưa chúng tới cùng một điểm $(3, 0)$.
:::

Trên một trường hữu hạn, các điểm của $G$ không nhất thiết hữu tỉ. Lấy $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, có 9 điểm. Modulo 5,
$$ \psi_3 = 3(x - 1)(x - 2)(x^2 + 3x + 4) , $$
và nhân tử bậc hai có biệt thức $9 - 16 \equiv 3$, không phải số chính phương, nên các nghiệm của nó nằm trong $\mathbb{F}_{25}$. Có hai nhóm con cấp 3 được định nghĩa trên $\mathbb{F}_5$.

1. Với $x_Q = 2$, các điểm $(2, \pm1)$ là hữu tỉ. Ở đây $v = 1$ và $w = 1$, nên $E'$ là $y^2 = x^3 + x + 4$, có 9 điểm. Ảnh của $E(\mathbb{F}_5)$ có $9/3 = 3$ điểm.
2. Với $x_Q = 1$ ta cần $y^2 = 3$, phương trình này không có nghiệm trong $\mathbb{F}_5$. Nhóm con vẫn được định nghĩa trên $\mathbb{F}_5$. Ở đây $v = 3$ và $w = 0$, nên $E'$ chính là $E$. Đẳng giống Vélu là một tự đồng cấu bậc 3, và nó là một song ánh trên $E(\mathbb{F}_5)$.

Mục 9.5 tìm thấy cả hai ánh xạ bên trong vành tự đồng cấu của $E$.

## Đồ thị các đẳng giống bậc 2

Trên $\mathbb{F}_p$, một đường cong $y^2 = f(x)$ có một đẳng giống bậc 2 trên $\mathbb{F}_p$ ứng với mỗi nghiệm của $f$ trong $\mathbb{F}_p$. Nối $j(E)$ với $j(E/G)$ cho mỗi đẳng giống như vậy, ta được một đồ thị trên các bất biến j.

::: algorithm alg:isog-graph (Thành phần của một đường cong trong đồ thị đẳng giống bậc 2)
Đầu vào: một đường cong $E$ trên $\mathbb{F}_p$, $p$ là một số nguyên tố lẻ.
1. đánh dấu $j(E)$; đưa $E$ vào một hàng đợi
2. khi hàng đợi còn khác rỗng:
3. | lấy một đường cong $C$ ra khỏi hàng đợi
4. | với mỗi nghiệm $e \in \mathbb{F}_p$ của đa thức bậc ba của $C$:
5. | | $C' \gets$ @alg:isog-velu cho $\{O, (e, 0)\}$; thêm cạnh từ $j(C)$ tới $j(C')$
6. | | nếu $j(C')$ chưa được đánh dấu: đánh dấu nó, và đưa $C'$ vào hàng đợi
7. trả về các đỉnh đã đánh dấu và các cạnh
:::

Với $y^2 = x^3 + 2x + 3$ trên $\mathbb{F}_{101}$, có 96 điểm, đa thức bậc ba có nghiệm duy nhất $100$. Hàm `TwoGraph` tìm được 12 đỉnh (@fig:isog-graph). Mỗi cạnh được tìm thấy từ cả hai đầu, như @sec:isog-dual dự đoán. Mọi đường cong tìm được đều có 96 điểm, theo @exr:isog-isogenous-count.

::: figure fig:isog-graph {fig=t4-isog-graph width=0.85}
Thành phần của $y^2 = x^3 + 2x + 3$ trong đồ thị các đẳng giống bậc 2 trên $\mathbb{F}_{101}$, với 12 đỉnh được ghi nhãn bằng bất biến j. Ba đỉnh trên cùng, 28, 30 và 65, tạo thành một tam giác. Bên dưới chúng treo 27, 98 và 60, mỗi đỉnh dưới một đỉnh, và bên dưới các đỉnh đó treo sáu lá 45, 68, 22, 74, 39 và 62, mỗi đỉnh hai lá. Đường cong $y^2 = x^3 + 2x + 3$ là lá 74.
:::

Một đồ thị có hình dạng này là một *núi lửa*: một chu trình ở trên cùng, gọi là miệng núi lửa, với các cây ở bên dưới. Độ sâu và kích thước của miệng núi lửa đến từ các vành tự đồng cấu của các đường cong, điều mà ta không bàn đến. Ở đây vết là $a = 6$, và $a^2 - 4p = -368 = -16 \cdot 23$.

::: check chk:isog-velu
1. Hãy áp dụng @alg:isog-velu cho $y^2 = x^3 + x$ và $G = \{O, (0, 0)\}$. Bạn được đường cong nào?
2. Trong @thm:isog-velu với $G = E[2]$, $\deg \phi$ bằng bao nhiêu, và $\phi$ so với $[2]$ thế nào?
3. Vì sao một đường cong trên $\mathbb{F}_p$ có $\#E(\mathbb{F}_p)$ lẻ không có đẳng giống bậc 2 nào được định nghĩa trên $\mathbb{F}_p$ thuộc loại mà @alg:isog-graph tìm ra?
:::
