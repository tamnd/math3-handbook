---
title: Độ cong và độ xoắn với một tham số bất kỳ
source: content/G3-curves-and-surfaces/01-space-curves/01-scv-any-parameter.md
source_hash: "f4cf8f68"
translator: agent
reviewed_by: ""
---

Cuốn N2 định nghĩa hệ khung Frenet, độ cong và độ xoắn cho một đường cong theo độ dài cung (@def:frenet-frame và @def:torsion). Phần lớn các đường cong không được cho theo độ dài cung. Đường đinh ốc là một ngoại lệ, và ngay cả với đường bậc ba xoắn $(t, t^2, t^3)$, độ dài cung là một tích phân không có dạng đóng. Vậy ta cần các công thức theo tham số mà đường cong có sẵn. Cuốn N2 đã tìm độ cong với một tham số bất kỳ (@prop:curvature-plane-formula) và để độ xoắn cho một bài tập. Mục này chứng minh cả hai công thức cùng lúc, cùng với hệ khung.

## Bối cảnh

Trong cuốn sách này, một đường cong là một ánh xạ $\boldsymbol{\gamma} : I \to \mathbb{R}^3$ trên một khoảng mở $I$, thuộc lớp $C^3$ trừ khi ta nói thêm, và [[regular-curve|chính quy]]: $\boldsymbol{\gamma}'(t) \ne \mathbf{0}$ với mọi $t$. Ta viết $v = \lVert \boldsymbol{\gamma}' \rVert$ cho tốc độ của nó. Theo @thm:arc-length-parametrization, độ dài cung $s(t) = \int_{t_0}^t v(u)\,du$ có đạo hàm $v > 0$, nên nó có hàm ngược, và $\boldsymbol{\beta}(s) = \boldsymbol{\gamma}(t(s))$ là một đường cong tốc độ đơn vị có cùng ảnh. Hệ khung, độ cong và độ xoắn của $\boldsymbol{\gamma}$ tại $t$ là của $\boldsymbol{\beta}$ tại $s(t)$. Dấu phẩy trên $\boldsymbol{\gamma}$ và trên các hàm số của $t$ chỉ đạo hàm theo $t$.

Quy tắc dây chuyền cho $d/dt = v\,d/ds$. Vậy các phương trình Frenet @eq:cur-frenet, khi viết theo $t$, mang thêm một thừa số $v$:
$$ \mathbf{T}' = v\kappa\mathbf{N} , \qquad \mathbf{N}' = -v\kappa\mathbf{T} + v\tau\mathbf{B} , \qquad \mathbf{B}' = -v\tau\mathbf{N} . $$ {#eq:scv-frenet-t}

## Các công thức

::: theorem thm:scv-any-parameter (Hệ khung, độ cong và độ xoắn với một tham số bất kỳ) {lean="none: Lean định nghĩa hệ khung, độ cong và độ xoắn bằng các công thức này, nên không chứng minh rằng chúng trùng với hệ khung, độ cong và độ xoắn theo tham số độ dài cung"}
Cho $\boldsymbol{\gamma}$ là một đường cong chính quy lớp $C^3$ với tốc độ $v$. Độ cong của nó dương tại $t$ khi và chỉ khi $\boldsymbol{\gamma}'(t) \times \boldsymbol{\gamma}''(t) \ne \mathbf{0}$. Tại một điểm như vậy
$$ \mathbf{T} = \frac{\boldsymbol{\gamma}'}{v} , \qquad \mathbf{B} = \frac{\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''}{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert} , \qquad \mathbf{N} = \mathbf{B} \times \mathbf{T} , $$ {#eq:scv-frame-any}
$$ \kappa = \frac{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert}{v^3} , \qquad \tau = \frac{\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''')}{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2} . $$ {#eq:scv-kappa-tau-any}
:::

::: proof
Vì $\boldsymbol{\gamma}' = v\mathbf{T}$, quy tắc đạo hàm của tích và @eq:scv-frenet-t cho
$$ \boldsymbol{\gamma}'' = v'\mathbf{T} + v\mathbf{T}' = v'\mathbf{T} + v^2\kappa\mathbf{N} . $$
Vậy $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = vv'\,\mathbf{T} \times \mathbf{T} + v^3\kappa\,\mathbf{T} \times \mathbf{N} = v^3\kappa\mathbf{B}$, vì $\mathbf{T} \times \mathbf{T} = \mathbf{0}$. Vectơ này bằng $\mathbf{0}$ đúng khi $\kappa = 0$, và nếu không thì độ dài của nó là $v^3\kappa$ và hướng của nó là $\mathbf{B}$. Điều đó cho $\kappa$, $\mathbf{B}$, và $\mathbf{N} = \mathbf{B} \times \mathbf{T}$, vì $\mathbf{T}, \mathbf{N}, \mathbf{B}$ là một cơ sở trực chuẩn dương. Ta lấy đạo hàm thêm một lần và lại dùng @eq:scv-frenet-t:
$$ \boldsymbol{\gamma}''' = (v'' - v^3\kappa^2)\mathbf{T} + \big(v v'\kappa + (v^2\kappa)'\big)\mathbf{N} + v^3\kappa\tau\,\mathbf{B} . $$
Định thức với các cột $\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}'''$ là tích hỗn tạp $(\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'') \cdot \boldsymbol{\gamma}'''$ (@prop:triple-product). Chỉ phần $\mathbf{B}$ của $\boldsymbol{\gamma}'''$ được tính, và tích bằng $v^3\kappa \cdot v^3\kappa\tau = v^6\kappa^2\tau$. Chia cho $\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2 = v^6\kappa^2$ ta được $\tau$.
:::

Chứng minh cũng giải thích hình dạng của các công thức. Vận tốc hướng dọc theo $\mathbf{T}$. Gia tốc $\boldsymbol{\gamma}''$ có một phần tiếp tuyến $v'\mathbf{T}$, chỉ làm thay đổi tốc độ, và một phần pháp tuyến $v^2\kappa\mathbf{N}$, là gia tốc hướng tâm của một chiếc ô tô đi qua một khúc cua bán kính $1/\kappa$ với tốc độ $v$. Mặt phẳng của $\boldsymbol{\gamma}'$ và $\boldsymbol{\gamma}''$ là mặt phẳng mà đường cong uốn trong đó, và chỉ đạo hàm cấp ba mới có thể rời khỏi nó.

## Ví dụ

::: example ex:scv-twisted-cubic (Đường bậc ba xoắn)
Với $\boldsymbol{\gamma}(t) = (t, t^2, t^3)$,
$$ \boldsymbol{\gamma}' = (1, 2t, 3t^2) , \qquad \boldsymbol{\gamma}'' = (0, 2, 6t) , \qquad \boldsymbol{\gamma}''' = (0, 0, 6) , \qquad \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (6t^2, -6t, 2) . $$
Vậy $\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2 = 4(9t^4 + 9t^2 + 1)$ và $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''') = 12$. Theo @thm:scv-any-parameter,
$$ \kappa(t) = \frac{2\sqrt{9t^4 + 9t^2 + 1}}{(1 + 4t^2 + 9t^4)^{3/2}} , \qquad \tau(t) = \frac{3}{9t^4 + 9t^2 + 1} . $$
Tại $t = 0$ hệ khung là cơ sở chính tắc, $\kappa = 2$ và $\tau = 3$. Độ xoắn dương ở mọi nơi, lớn nhất tại $t = 0$, và dần tới $0$ khi $|t| \to \infty$, nơi đường cong gần như phẳng. @fig:scv-twisted-cubic cho thấy đường cong cùng các bóng của nó trên các mặt phẳng tọa độ.
:::

::: figure fig:scv-twisted-cubic {fig=g3-scv-twisted-cubic width=0.6}
Đường bậc ba xoắn $(t, t^2, t^3)$ với $|t| \le 1.1$ và ba bóng của nó: parabol $y = x^2$ trên sàn, đường bậc ba $z = x^3$ trên tường sau và điểm lùi $z^2 = y^3$ trên tường bên. @sec:scv-canonical chứng tỏ rằng mọi đường cong với $\kappa > 0$ và $\tau \ne 0$ đều có ba bóng này gần mỗi điểm.
:::

::: example ex:scv-viviani (Đường cong Viviani)
Đường cong $\boldsymbol{\gamma}(t) = (1 + \cos t, \sin t, 2\sin(t/2))$, $0 \le t \le 4\pi$, của @fig:scv-opening nằm trên mặt cầu $x^2 + y^2 + z^2 = 4$, vì $(1 + \cos t)^2 + \sin^2 t = 2 + 2\cos t = 4 - 4\sin^2(t/2)$. Nó cũng nằm trên mặt trụ $(x - 1)^2 + y^2 = 1$, nên nó là giao của một mặt cầu và một mặt trụ tiếp xúc trong với mặt cầu đó. Các đạo hàm của nó là
$$ \begin{gathered} \boldsymbol{\gamma}' = (-\sin t, \cos t, \cos\tfrac{t}{2}) , \\ \boldsymbol{\gamma}'' = (-\cos t, -\sin t, -\tfrac12\sin\tfrac{t}{2}) , \\ \boldsymbol{\gamma}''' = (\sin t, -\cos t, -\tfrac14\cos\tfrac{t}{2}) . \end{gathered} $$
Một phép tính cho $v^2 = 1 + \cos^2(t/2) = (3 + \cos t)/2$, $\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2 = (13 + 3\cos t)/8$ và $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''') = \frac34\cos(t/2)$. Vậy
$$ \kappa(t) = \frac{\sqrt{13 + 3\cos t}}{(3 + \cos t)^{3/2}} , \qquad \tau(t) = \frac{6\cos(t/2)}{13 + 3\cos t} . $$
Tại $t = 0$, $\kappa = 1/2$ và $\tau = 3/8$. Độ cong không bao giờ nhỏ hơn $1/2$, độ cong của một đường tròn lớn của mặt cầu. @sec:scv-special chứng tỏ rằng điều này đúng với mọi đường cong trên một mặt cầu bán kính 2.
:::

Các con số trong những ví dụ này là những gì chương trình của @sec:scv-numeric kiểm tra đầu tiên. @alg:scv-frame là @thm:scv-any-parameter được viết thành các bước.

::: algorithm alg:scv-frame (Hệ khung Frenet từ ba đạo hàm)
Đầu vào: các đạo hàm $\mathbf{d}_1 = \boldsymbol{\gamma}'(t)$, $\mathbf{d}_2 = \boldsymbol{\gamma}''(t)$, $\mathbf{d}_3 = \boldsymbol{\gamma}'''(t)$ và một dung sai $\varepsilon > 0$.

1. Đặt $v = \lVert \mathbf{d}_1 \rVert$ và $\mathbf{c} = \mathbf{d}_1 \times \mathbf{d}_2$. Nếu $v \le \varepsilon$ hoặc $\lVert \mathbf{c} \rVert \le \varepsilon v^2$, dừng lại: hệ khung không xác định tại $t$.
2. Đặt $\mathbf{T} = \mathbf{d}_1/v$, $\mathbf{B} = \mathbf{c}/\lVert \mathbf{c} \rVert$ và $\mathbf{N} = \mathbf{B} \times \mathbf{T}$.
3. Đặt $\kappa = \lVert \mathbf{c} \rVert/v^3$ và $\tau = (\mathbf{c} \cdot \mathbf{d}_3)/\lVert \mathbf{c} \rVert^2$, và trả về $\mathbf{T}, \mathbf{N}, \mathbf{B}, \kappa, \tau$.
:::

::: lean alg:scv-frame
:::

```go file=examples/G3/frenet/frenet.go region=frame
// FrameOf returns the Frenet frame, the curvature and the torsion at a point where the curve has the derivatives
// d1, d2 and d3. The second result is false when d1 x d2 is 0 (to the tolerance eps), so that the frame is not
// defined there.
func FrameOf(d1, d2, d3 Vec, eps float64) (Frame, bool) {
    v := d1.Norm()
    c := d1.Cross(d2)
    cn := c.Norm()
    if v <= eps || cn <= eps*v*v {
        return Frame{}, false
    }
    t := d1.Scale(1 / v)
    b := c.Scale(1 / cn)
    n := b.Cross(t)
    kappa := cn / (v * v * v)
    tau := c.Dot(d3) / (cn * cn)
    return Frame{T: t, N: n, B: b, Kappa: kappa, Tau: tau}, true
}
```

Khi chỉ có bản thân đường cong được cho, dưới dạng một hàm số, các đạo hàm có thể lấy từ các sai phân trung tâm: $\boldsymbol{\gamma}'(t) \approx (\boldsymbol{\gamma}(t + h) - \boldsymbol{\gamma}(t - h))/(2h)$ và các thương tương tự cho đạo hàm cấp hai và cấp ba, mỗi thương có sai số cấp $h^2$. Hàm `Derivatives` của gói làm việc này. Với $h = 10^{-3}$, nó tìm được $\kappa$ và $\tau$ của đường bậc ba xoắn và của đường cong Viviani chính xác đến năm chữ số thập phân.

## Độ xoắn bằng không, và một lời cảnh báo

Tử số của $\tau$ bằng $0$ khi $\boldsymbol{\gamma}'$, $\boldsymbol{\gamma}''$ và $\boldsymbol{\gamma}'''$ nằm trong một mặt phẳng. Theo @prop:cur-torsion-zero-planar, một đường cong với $\kappa > 0$ và $\tau = 0$ ở mọi nơi thì nằm trong một mặt phẳng, và @exr:scv-planar-det yêu cầu chứng minh cùng phát biểu đó bằng định thức. Không thể bỏ điều kiện $\kappa > 0$.

::: example ex:scv-flat-pieces (Độ xoắn bằng không nhưng không phẳng)
Cho $\boldsymbol{\gamma}(t) = (t, e^{-1/t^2}, 0)$ với $t > 0$, $\boldsymbol{\gamma}(0) = \mathbf{0}$ và $\boldsymbol{\gamma}(t) = (t, 0, e^{-1/t^2})$ với $t < 0$. Hàm số $e^{-1/t^2}$, mở rộng bằng $0$ tại $t = 0$, có mọi đạo hàm bằng $0$ tại $0$. Vậy $\boldsymbol{\gamma}$ thuộc lớp $C^\infty$ và chính quy, và $\boldsymbol{\gamma}'' (0) = \mathbf{0}$. Với $t > 0$ đường cong nằm trong mặt phẳng $z = 0$, và với $t < 0$ nằm trong mặt phẳng $y = 0$. Vậy độ xoắn của nó bằng $0$ tại mọi $t \ne 0$, nhưng toàn bộ đường cong không nằm trong mặt phẳng nào. Hệ khung nhảy tại $t = 0$: $\mathbf{N}$ là $(0, 1, 0)$ ở một phía và $(0, 0, 1)$ ở phía kia.
:::

Vậy mọi định lý về hệ khung trong chương này đều giả thiết $\kappa > 0$. Một điểm với $\kappa = 0$ là một điểm uốn của đường cong, và tại đó hệ khung có thể không mở rộng liên tục được.

::: check chk:scv-any-parameter
1. Tìm $\kappa$ và $\tau$ của đường đinh ốc $(2\cos t, 2\sin t, t)$ từ @thm:scv-any-parameter, và so sánh với @ex:cur-helix-frenet.
2. Vì sao $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''$ không đổi hướng, nhưng đổi độ dài, khi đường cong được chạy với tốc độ gấp đôi, $t \mapsto \boldsymbol{\gamma}(2t)$?
3. Đường cong $(\cos t, \sin t, \cos 2t)$ nằm trên mặt trụ $x^2 + y^2 = 1$. Tìm độ xoắn của nó tại $t = \pi/4$.
:::
