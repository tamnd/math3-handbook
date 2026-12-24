---
title: Phương trình vi phân toàn phần
source: content/G4-manifolds/11-frobenius/05-frb-pde.md
source_hash: "426edba1"
translator: agent
reviewed_by: ""
---

Hãy tìm một hàm $u(x, y)$ với $u_x = yu$, $u_y = xu$ và $u(0, 0) = 1$. Dọc theo trục $x$ ta có $u_x = 0 \cdot u$, nên $u(x, 0) = 1$. Dọc theo đường thẳng qua $(x, 0)$ song song với trục $y$, $u_y = xu$ cho $u(x, y) = e^{xy}$. Hàm này cũng thỏa $u_x = y e^{xy} = yu$, nên nó là nghiệm của cả hai phương trình. Với các mặt phẳng của cấu trúc tiếp xúc, cùng phương pháp này đã thất bại trong @sec:frb-plane-fields: hai thứ tự cho các giá trị khác nhau. Mục này giải thích sự khác biệt đó.

## Điều kiện tương thích

Cho $f$ và $g$ là các hàm trơn trên một tập mở $W \subseteq \mathbb{R}^3$. Một phương trình vi phân toàn phần là hệ
$$ \frac{\partial u}{\partial x} = f(x, y, u) , \qquad \frac{\partial u}{\partial y} = g(x, y, u) . $$ {#eq:frb-total}
Một nghiệm qua $(x_0, y_0, u_0) \in W$ là một hàm trơn $u$ gần $(x_0, y_0)$ với $u(x_0, y_0) = u_0$ thỏa @eq:frb-total. Đồ thị của nó là một mặt có các mặt phẳng tiếp xúc là các mặt phẳng của
$$ \theta = du - f \, dx - g \, dy . $$
Ngược lại, một mặt tích phân của $\ker\theta$ là một đồ thị gần mỗi điểm của nó, vì $\partial/\partial u$ không nằm trong $\ker\theta$. Vậy các nghiệm chính là các mặt tích phân. Nếu $u$ là nghiệm của @eq:frb-total, thì quy tắc dây chuyền cho $u_{xy} = f_y + f_u u_y$ và $u_{yx} = g_x + g_u u_x$. Hai đại lượng này phải bằng nhau, nên
$$ f_y + f_u \, g = g_x + g_u \, f . $$ {#eq:frb-compatibility}

::: proposition prop:frb-total-equation (Phương trình toàn phần) {lean="none: chứng minh cần định lý Frobenius, mà Mathlib không có"}
Hệ @eq:frb-total có một nghiệm qua mỗi điểm của $W$ khi và chỉ khi @eq:frb-compatibility đúng trên $W$. Nghiệm qua một điểm là duy nhất gần điểm đó.
:::

::: proof
Nếu có một nghiệm qua $(x_0, y_0, u_0)$, phép tính ở trên cho @eq:frb-compatibility tại điểm đó. Ngược lại, tính toán với $df = f_x dx + f_y dy + f_u du$ và tương tự cho $g$:
$$ d\theta = -df \wedge dx - dg \wedge dy , \qquad \theta \wedge d\theta = \big( f_y + f_u g - g_x - g_u f \big) \, dx \wedge dy \wedge du . $$
Vậy @eq:frb-compatibility nói rằng $\theta \wedge d\theta = 0$, và $\ker\theta$ đối hợp theo @prop:frb-form-criterion. Theo @thm:frb-frobenius có một mặt tích phân qua mỗi điểm, và đó là đồ thị của một nghiệm.

Tính duy nhất: trên đoạn thẳng từ $(x_0, y_0)$ đến $(x, y_0)$, một nghiệm thỏa phương trình vi phân thường $u' = f(t, y_0, u)$, và trên đoạn thẳng từ $(x, y_0)$ đến $(x, y)$ nó thỏa $u' = g(x, t, u)$. Cả hai phương trình đều có nghiệm duy nhất với giá trị ban đầu cho trước, nên $u(x, y)$ được xác định.
:::

Chứng minh tính duy nhất cũng là một phương pháp: giải dọc theo $x$, rồi dọc theo $y$. Khi @eq:frb-compatibility không đúng, kết quả phụ thuộc vào thứ tự. Gói `examples/G4/frobenius` đi theo trường mặt phẳng theo cả hai thứ tự, với các dòng Runge-Kutta của Chương 5.

```go file=examples/G4/frobenius/frobenius.go region=surface
// Slope is the right side f(x, y, u) or g(x, y, u) of the total equation u_x = f, u_y = g.
type Slope func(x, y, u float64) float64

// lift returns the field (1, 0, f) or (0, 1, g) on R^3 whose integral curves run along x or along y and stay
// tangent to the plane field du = f dx + g dy.
func lift(h Slope, alongX bool) flow.Field {
    return func(p []float64) []float64 {
        v := h(p[0], p[1], p[2])
        if alongX {
            return []float64{1, 0, v}
        }
        return []float64{0, 1, v}
    }
}

// SolveXY returns u(a, b) from u(0, 0) = u0 by following the plane field first along the x-axis to (a, 0) and then
// along the line x = a to (a, b), with n Runge-Kutta steps on each leg.
func SolveXY(f, g Slope, u0, a, b float64, n int) float64 {
    p := flow.Flow(lift(f, true), []float64{0, 0, u0}, a, n)
    return flow.Flow(lift(g, false), p, b, n)[2]
}

// SolveYX returns u(a, b) by following the plane field first along the y-axis and then along the line y = b.
func SolveYX(f, g Slope, u0, a, b float64, n int) float64 {
    p := flow.Flow(lift(g, false), []float64{0, 0, u0}, b, n)
    return flow.Flow(lift(f, true), p, a, n)[2]
}
```

Với $u_x = yu$, $u_y = xu$, cả hai thứ tự đều cho $u(1, 0.5) = e^{0.5} \approx 1.6487$ chính xác đến $10^{-10}$, với $200$ bước trên mỗi chặng. Với các mặt phẳng của cấu trúc tiếp xúc, $z_x = y$ và $z_y = 0$, điều kiện trở thành $1 = 0$. Đi theo $x$ trước, chương trình cho $z(a, b) = 0$, còn đi theo $y$ trước nó cho $z(a, b) = ab$. @fig:frb-total-equation vẽ mặt nghiệm của ví dụ thứ nhất.

::: figure fig:frb-total-equation {fig=g4-frb-total-equation width=1.0}
Nghiệm $u = e^{xy}$ của $u_x = yu$, $u_y = xu$ qua $(0, 0, 1)$. (a) Mặt trên miền $\lvert x \rvert, \lvert y \rvert \le 1$, với các hình vuông nhỏ của các mặt phẳng $du = yu \, dx + xu \, dy$ tại vài điểm, chúng tiếp xúc với mặt. (b) Hai đường đi của phương pháp từ $(0, 0, 1)$ đến điểm nằm trên $(1, 0.5)$: theo $x$ rồi $y$, và theo $y$ rồi $x$. Cả hai đều kết thúc tại độ cao $e^{0.5}$.
:::

## Dạng khớp

Khi $f$ và $g$ không phụ thuộc vào $u$, hệ nói rằng $du = \omega$ với $1$-dạng $\omega = f \, dx + g \, dy$ trong mặt phẳng. Điều kiện @eq:frb-compatibility trở thành $f_y = g_x$, tức là $d\omega = 0$. Vậy @prop:frb-total-equation nói rằng một $1$-dạng đóng là khớp gần mỗi điểm. Trên một tập mở hình sao, bổ đề Poincaré (@thm:drc-poincare-lemma) cho nhiều hơn: một nghiệm trên toàn tập, là tích phân theo tia @eq:drc-ray-primitive. Trên $\mathbb{R}^2 \setminus \{0\}$, dạng góc là đóng và có các nguyên hàm địa phương, nhưng không có nguyên hàm toàn cục. Định lý Frobenius có tính địa phương, và việc chuyển từ địa phương sang toàn cục là chủ đề của Chương 10.

::: check chk:frb-pde
1. Hệ $u_x = u$, $u_y = x$ có tương thích không?
2. Hãy giải $u_x = 2x$, $u_y = 2y$ với $u(0, 0) = 0$ bằng tích phân theo tia.
3. Hãy giải $u_x = u$, $u_y = 0$ với $u(0, 0) = 2$ bằng phương pháp trong chứng minh.
:::
