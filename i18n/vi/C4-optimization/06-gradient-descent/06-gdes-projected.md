---
title: "Gradient chiếu"
source: content/C4-optimization/06-gradient-descent/06-gdes-projected.md
source_hash: "26196f4d"
translator: agent
reviewed_by: ""
---

Nhiều bài toán đòi cực tiểu của $f$ trên một tập lồi đóng $C$, chẳng hạn một hình hộp hay một đơn hình. Một bước của phương pháp hạ gradient có thể đi ra khỏi $C$, và cách chữa đơn giản nhất là quay về điểm gần nhất của $C$. Các tốc độ của @sec:gdes-convex vẫn còn đúng sau thay đổi này.

## Phương pháp

Trong suốt mục này, $C \subseteq \mathbb{R}^n$ là đóng, lồi và khác rỗng, và $P_C$ là phép chiếu lên $C$ (@def:cvxs-projection), được đặc trưng bởi bất đẳng thức góc tù @eq:cvxs-obtuse của @thm:cvxs-projection.

::: definition def:gdes-projected-gradient (Phương pháp gradient chiếu)
Cho $f$ khả vi và $t > 0$. **Phương pháp gradient chiếu** bắt đầu tại $x_0 \in C$ và đặt
$$ x_{k+1} = P_C \big( x_k - t \nabla f(x_k) \big) , \qquad k = 0, 1, 2, \dots $$ {#eq:gdes-projected}
:::

::: lean def:gdes-projected-gradient
:::

A. Goldstein đề xuất phương pháp này năm 1964 [@goldstein1964], và E. Levitin cùng B. Polyak nghiên cứu nó năm 1966 [@levitin1966]. Khi $C = \mathbb{R}^n$ nó là phương pháp hạ gradient. Theo @prop:kkt-fixed-point, các điểm bất động của nó là các điểm thỏa điều kiện @eq:kkt-variational, nên với $f$ lồi chúng là các điểm cực tiểu của $f$ trên $C$.

::: algorithm alg:gdes-projected (Phương pháp gradient chiếu) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, phép chiếu $P_C$, một điểm đầu $x_0$, một bước $t > 0$ và một số bước $n$.
1. đặt $x = P_C(x_0)$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $g = \nabla f(x)$ và $y = x - t g$
4. | đặt $x^{+} = P_C(y)$ và ghi lại $f(x)$ và $\lVert x - x^{+} \rVert / t$
5. | đặt $x = x^{+}$
6. trả về $x$ và bản ghi
:::

Hàm `Projected` nhận phép chiếu dưới dạng một hàm Go, chẳng hạn một trong @alg:cvxs-project-box-ball hay @alg:cvxs-project-simplex. Bước là

```go file=examples/C4/gradient/gradient.go region=projected
for i := range x {
    y[i] = x[i] - t*g[i] // a step of gradient descent
}
xn := proj(y) // back to the nearest point of C
```

## Ánh xạ gradient

Tại một điểm cực tiểu trên biên của $C$, gradient không nhất thiết bằng không, nên $\lVert \nabla f(x_k) \rVert$ không đo được tiến độ. Bước đã chia tỉ lệ thì đo được.

::: definition def:gdes-gradient-mapping (Ánh xạ gradient)
Cho $f$ khả vi và $t > 0$. **Ánh xạ gradient** của $f$ trên $C$ là
$$ G_t(x) = \frac{1}{t} \Big( x - P_C \big( x - t \nabla f(x) \big) \Big) , \qquad x \in C . $$ {#eq:gdes-gradient-mapping}
:::

::: lean def:gdes-gradient-mapping
:::

Khi đó @eq:gdes-projected là $x_{k+1} = x_k - t \, G_t(x_k)$, và $G_t = \nabla f$ khi $C = \mathbb{R}^n$. Với $f$ lồi, $G_t(x) = 0$ khi và chỉ khi $x$ cực tiểu hóa $f$ trên $C$, và $\lVert G_t(x) \rVert \le \lVert \nabla f(x) \rVert$ theo @prop:cvxs-nonexpansive (@exr:gdes-mapping-zero). Bất đẳng thức tiếp theo thay cho @eq:gdes-basic.

::: proposition prop:gdes-gradient-mapping (Một bước của phương pháp gradient chiếu) {lean="none: Mathlib không có kết quả về ánh xạ gradient, và chứng minh cần một chuỗi cận dài"}
Cho $f$ lồi và L-trơn trên $\mathbb{R}^n$, $t = 1/L$, $x \in C$, $G = G_t(x)$ và $x^{+} = x - t G$. Khi đó với mọi $z \in C$
$$ f(x^{+}) \le f(z) + \langle G , x - z \rangle - \frac{t}{2} \lVert G \rVert^2 . $$ {#eq:gdes-key}
:::

::: proof
Đặt $g = \nabla f(x)$. Theo bổ đề giảm @eq:cvxf-descent, với $x^{+} - x = -tG$ và $L t^2 = t$,
$$ f(x^{+}) \le f(x) - t \langle g , G \rangle + \frac{t}{2} \lVert G \rVert^2 . $$
Cộng thêm cận lồi $f(x) \le f(z) + \langle g , x - z \rangle$ của @eq:cvxf-first-order. Vì $x - z - tG = x^{+} - z$,
$$ f(x^{+}) \le f(z) + \langle g , x^{+} - z \rangle + \frac{t}{2} \lVert G \rVert^2 . $$
Bây giờ $x^{+} = P_C(x - tg)$ và $(x - tg) - x^{+} = t (G - g)$, nên @eq:cvxs-obtuse cho $\langle g , x^{+} - z \rangle \le \langle G , x^{+} - z \rangle$ với $z \in C$. Thay điều này vào cận cuối và dùng $\langle G , x^{+} - z \rangle = \langle G , x - z \rangle - t \lVert G \rVert^2$.
:::

::: theorem thm:gdes-projected-rate (Tốc độ của phương pháp gradient chiếu) {lean="none: Mathlib không có tốc độ hội tụ cho phương pháp gradient chiếu"}
Cho $f$ lồi và L-trơn trên $\mathbb{R}^n$, và cho $x^*$ cực tiểu hóa $f$ trên $C$, với $f^* = f(x^*)$. Chạy phương pháp gradient chiếu với $t = 1/L$ từ $x_0 \in C$.

1. Các giá trị $f(x_k)$ không tăng, và với $k \ge 1$
$$ f(x_k) - f^* \le \frac{L \lVert x_0 - x^* \rVert^2}{2k} . $$
2. Nếu $f$ còn là $\mu$-lồi mạnh thì
$$ \lVert x_k - x^* \rVert^2 \le \Big( 1 - \frac{\mu}{L} \Big)^k \lVert x_0 - x^* \rVert^2 . $$
:::

::: proof
1. Áp dụng @eq:gdes-key tại $x = x_j$, để $x^{+} = x_{j+1}$ và $G = G_t(x_j)$. Với $z = x_j$ nó cho $f(x_{j+1}) \le f(x_j) - \frac{t}{2} \lVert G \rVert^2$, nên các giá trị không tăng. Với $z = x^*$ nó cho
$$ f(x_{j+1}) - f^* \le \langle G , x_j - x^* \rangle - \frac{t}{2} \lVert G \rVert^2 = \frac{L}{2} \Big( \lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2 \Big) , $$
theo khai triển bình phương với $x_j - tG = x_{j+1}$. Đây là @eq:gdes-basic. Cộng với $j = 0, \dots, k - 1$ như trong chứng minh của @thm:gdes-convex-rate: vế phải rút gọn còn không quá $\frac{L}{2} \lVert x_0 - x^* \rVert^2$, và vế trái ít nhất là $k \big( f(x_k) - f^* \big)$.
2. Tính lồi mạnh thêm $-\frac{\mu}{2} \lVert x - z \rVert^2$ vào @eq:gdes-key, và cùng phép tính với $z = x^*$ cho hệ số $1 - \mu/L$ (@exr:gdes-projected-rate-proof).
:::

Ràng buộc tốn một phép chiếu mỗi bước. `Projected` ghi lại $\lVert G_t(x_k) \rVert$ cho phép thử dừng của @sec:gdes-practice.

## Một ví dụ trên tam giác

Cho $C$ là tam giác $x \ge 0$, $y \ge 0$, $x + y \le 1$, và
$$ f(x, y) = \frac12 \big( (x - 1)^2 + 4 (y - 0.8)^2 \big) . $$
Ở đây $L = 4$ và $t = \frac14$. Điểm cực tiểu trên $C$ là $x^* = (0.36, 0.64)$, nơi gradient $(-0.64, -0.64)$ vuông góc với cạnh $x + y = 1$. Từ $x_0 = (0, 0)$, bước cho $y_0 = (0.25, 0.8)$, và phép chiếu đưa nó về $x_1 = (0.225, 0.775)$ trên cạnh, nơi các điểm lặp sau đó ở lại. Khi đó $x_2 \approx (0.3094, 0.6906)$ và $x_3 \approx (0.3410, 0.6590)$, và khoảng cách giá trị $f(x_k) - f^*$ là $1.524$, $0.0456$, $6.41 \cdot 10^{-3}$, $9.0 \cdot 10^{-4}$ với $k = 0, \dots, 3$ (`TestProjectedTriangle`). Dọc theo cạnh, $f$ có độ cong $\frac52$, nên khoảng cách đến $x^*$ co lại theo hệ số $1 - \frac52 t = \frac38$ ở mỗi bước, nhanh hơn hệ số của phần 2 (@fig:gdes-projected).

::: figure fig:gdes-projected {fig=c4-gdes-projected width=0.95}
Phương pháp gradient chiếu với $t = \frac14$ trên tam giác $C$. (a) Các tập mức của $f$; mức $f^*$ chạm $C$ tại $x^*$. Mũi tên nét đứt là bước từ $x_0$ đến $y_0$, và đoạn liền là phép chiếu về $x_1$. (b) Gần cạnh, mỗi bước rời cạnh đến $y_k$, và phép chiếu quay về theo một góc vuông.
:::

Với $f(x) = \frac12 \lVert Ax - b \rVert^2$ và $C = \{ x \ge 0 \}$, phương pháp này giải bài toán bình phương tối thiểu không âm chỉ bằng các phép nhân với $A$ và $A^{\mathsf T}$, trong khi mỗi bước của phương pháp Lawson và Hanson (@alg:cvxs-nnls-cone) phải giải một bài toán bình phương tối thiểu [@lawson1974].

## Phương pháp Frank-Wolfe

Khi phép chiếu đắt, một bài toán tuyến tính trên $C$ thường rẻ. Năm 1956, M. Frank và P. Wolfe đề xuất một phương pháp chỉ dùng các bài toán như vậy [@frank1956]. Với $C$ lồi compact, **phương pháp Frank-Wolfe**, còn gọi là phương pháp gradient có điều kiện, bắt đầu tại $x_0 \in C$ và đặt
$$ s_k \in \operatorname*{arg\,min}_{s \in C} \, \langle \nabla f(x_k) , s \rangle , \qquad x_{k+1} = x_k + \gamma_k (s_k - x_k) , \qquad \gamma_k = \frac{2}{k + 2} . $$ {#eq:gdes-frank-wolfe}
Điểm $x_{k+1}$ nằm trong $C$. Trên đơn hình chuẩn, $s_k$ là đỉnh $e_j$ ứng với thành phần nhỏ nhất của gradient.

::: algorithm alg:gdes-frank-wolfe (Phương pháp Frank-Wolfe trên đơn hình) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, một điểm đầu $x_0$ trong đơn hình chuẩn của $\mathbb{R}^n$ và một số bước $N$.
1. đặt $x = x_0$
2. với $k = 0, 1, \dots, N - 1$:
3. | đặt $g = \nabla f(x)$ và chọn $j$ với $g_j = \min_i g_i$
4. | đặt $\gamma = 2/(k + 2)$ và ghi lại khe $\langle g , x \rangle - g_j$
5. | đặt $x = (1 - \gamma) x + \gamma e_j$
6. trả về $x$ và bản ghi
:::

Hàm `FrankWolfe` của gói làm theo thuật toán:

```go file=examples/C4/gradient/gradient.go region=frank-wolfe
j := 0
for i := range g {
    if g[i] < g[j] {
        j = i // the vertex e_j minimizes <g, s> over the simplex
    }
}
gamma := 2 / float64(k+2)
gap := convex.Dot(g, x) - g[j] // <g, x − e_j>
for i := range x {
    x[i] *= 1 - gamma // x_{k+1} = (1 − γ) x_k + γ e_j
}
x[j] += gamma
```

Ở đây $x^*$ cực tiểu hóa $f$ trên $C$ và $f^* = f(x^*)$. Khe Frank-Wolfe $\langle \nabla f(x_k) , x_k - s_k \rangle$ không tốn thêm gì và, nhờ tính lồi và cách chọn $s_k$, chặn được sai số:
$$ f(x_k) - f^* \le \langle \nabla f(x_k) , x_k - x^* \rangle \le \langle \nabla f(x_k) , x_k - s_k \rangle . $$ {#eq:gdes-fw-gap}

::: proposition prop:gdes-frank-wolfe (Tốc độ của phương pháp Frank-Wolfe) {lean="none: Mathlib không có tốc độ hội tụ cho phương pháp Frank Wolfe"}
Cho $C$ compact và lồi với đường kính $D = \max_{x, y \in C} \lVert x - y \rVert$, cho $f$ lồi và L-trơn, và đặt $f^* = \min_C f$. Phương pháp Frank-Wolfe @eq:gdes-frank-wolfe thỏa, với $k \ge 1$,
$$ f(x_k) - f^* \le \frac{2 L D^2}{k + 2} . $$
:::

::: proof
Đặt $h_k = f(x_k) - f^*$. Theo bổ đề giảm @eq:cvxf-descent với $x_{k+1} - x_k = \gamma_k (s_k - x_k)$ và $\lVert s_k - x_k \rVert \le D$,
$$ f(x_{k+1}) \le f(x_k) - \gamma_k \langle \nabla f(x_k) , x_k - s_k \rangle + \frac{L D^2}{2} \gamma_k^2 . $$
Theo @eq:gdes-fw-gap, tích vô hướng ít nhất là $h_k$, nên $h_{k+1} \le (1 - \gamma_k) h_k + \frac{L D^2}{2} \gamma_k^2$. Với $k = 0$ bước là $\gamma_0 = 1$, nên $h_1 \le \frac{L D^2}{2} \le \frac{2 L D^2}{3}$. Nếu $h_k \le 2 L D^2/(k + 2)$ với một $k \ge 1$ nào đó, thì với $\gamma_k = 2/(k + 2)$
$$ h_{k+1} \le \frac{k}{k + 2} \cdot \frac{2 L D^2}{k + 2} + \frac{2 L D^2}{(k + 2)^2} = 2 L D^2 \, \frac{k + 1}{(k + 2)^2} \le \frac{2 L D^2}{k + 3} , $$
vì $(k + 1)(k + 3) = (k + 2)^2 - 1$. Quy nạp theo $k$ cho khẳng định.
:::

Tốc độ không tốt lên khi có tính lồi mạnh, nhưng mỗi bước rẻ [@beck2017]. `TestFrankWolfe` viết tam giác dưới dạng đơn hình của $\mathbb{R}^3$ và bắt đầu tại đỉnh $(0, 0)$. Bước đầu đi đến đỉnh $x_1 = (0, 1)$, rồi các điểm lặp nhảy dọc theo cạnh: $x_2 = (\frac23, \frac13)$, $x_3 = (\frac13, \frac23)$, $x_4 = (\frac35, \frac25)$. Với $L = 4$ và $D^2 = 2$, cận là $16/(k + 2)$. Sai số là $1.78 \cdot 10^{-3}$ tại $k = 3$ nhưng $0.144$ tại $k = 4$, nên nó không đơn điệu, và nó là $3.4 \cdot 10^{-4}$ tại $k = 100$ (@fig:gdes-frank-wolfe).

::: figure fig:gdes-frank-wolfe {fig=c4-gdes-frank-wolfe width=0.95}
Phương pháp Frank-Wolfe trên bài toán của @fig:gdes-projected. (a) Các điểm lặp nhảy dọc theo cạnh, lần lượt về phía hai đỉnh, và tiến dần đến $x^*$. Các bước nhảy được vẽ thành các cung ở hai bên cạnh để chúng không chồng lên nhau. (b) Trên thang lôgarit: sai số $f(x_k) - f^*$, khe Frank-Wolfe ở trên nó, và cận $16/(k + 2)$.
:::

::: check chk:gdes-projected
Cho $C = \{ x \in \mathbb{R} : x \ge 0 \}$ và $f(x) = \frac12 (x + 1)^2$, nên $L = 1$ và $t = 1$. Tìm điểm cực tiểu $x^*$ của $f$ trên $C$ và $f'(x^*)$. Tính ánh xạ gradient $G_1(x)$ tại $x = 0$ và tại $x = 2$, và so sánh nó với $f'(x)$.
:::
