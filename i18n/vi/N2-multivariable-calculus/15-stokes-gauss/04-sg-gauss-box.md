---
title: Định lý Gauss cho một hình hộp và cho các khối sơ cấp
source: content/N2-multivariable-calculus/15-stokes-gauss/04-sg-gauss-box.md
source_hash: "79945134"
translator: agent
reviewed_by: ""
---

Biên của một khối là một mặt kín, và ta cho nó pháp tuyến hướng ra ngoài. Thông lượng của một trường ra khỏi khối là tích phân của $\mathbf{F} \cdot \mathbf{n}$ trên biên. Định lý Gauss nói rằng thông lượng này bằng tích phân bội ba của độ phân kỳ. Chứng minh là chứng minh của định lý Green cho một hình chữ nhật, ở số chiều cao hơn một.

## Một hình hộp

Cho $Q = [a_1, b_1] \times [a_2, b_2] \times [a_3, b_3]$ là một hình hộp, và viết trường dưới dạng $\mathbf{F} = (F_1, F_2, F_3)$. Biên $\partial Q$ có sáu mặt, được vẽ trong @fig:sg-gauss-box. Trên mặt $x_1 = b_1$, pháp tuyến hướng ra ngoài là $\mathbf{e}_1$, và trên mặt $x_1 = a_1$, nó là $-\mathbf{e}_1$. Bốn mặt còn lại có các pháp tuyến $\pm \mathbf{e}_2$ và $\pm \mathbf{e}_3$.

::: figure fig:sg-gauss-box {fig=n2-gauss-box width=0.6}
Một hình hộp và sáu mặt của nó, với vectơ pháp tuyến đơn vị hướng ra ngoài tại tâm của mỗi mặt. Các pháp tuyến của hai mặt $x_1 = a_1$ và $x_1 = b_1$ là $-\mathbf{e}_1$ và $\mathbf{e}_1$, nên hai mặt này chỉ “thấy” tọa độ thứ nhất $F_1$ của trường. Một đoạn thẳng song song với trục $x_1$ đi vào hình hộp qua một trong hai mặt đó và đi ra qua mặt kia.
:::

::: theorem thm:gauss-box (Định lý Gauss cho một hình hộp)
Cho $Q$ là một hình hộp trong $\mathbb{R}^3$, và cho $\mathbf{F}$ là một trường vectơ thuộc lớp $C^1$ trên một tập mở chứa $Q$. Khi đó
$$ \iint_{\partial Q} \mathbf{F} \cdot d\mathbf{S} = \iiint_Q \operatorname{div} \mathbf{F} \, dV , $$ {#eq:sg-gauss-box}
trong đó $\partial Q$ có pháp tuyến hướng ra ngoài.
:::

::: proof
Ta chứng minh rằng hai mặt có các pháp tuyến $\pm \mathbf{e}_1$ cho $\iiint_Q \partial F_1 / \partial x_1 \, dV$. Cùng lập luận cho hai cặp còn lại cho các tích phân của $\partial F_2 / \partial x_2$ và $\partial F_3 / \partial x_3$, và tổng là @eq:sg-gauss-box.

Trên mặt $x_1 = b_1$, ta có $\mathbf{F} \cdot \mathbf{n} = F_1$, và trên mặt $x_1 = a_1$, ta có $\mathbf{F} \cdot \mathbf{n} = -F_1$. Mỗi mặt là một hình chữ nhật $A = [a_2, b_2] \times [a_3, b_3]$ được dời trong không gian, với $dS = dx_2 \, dx_3$. Vậy hai mặt cho
$$ \iint_A \big( F_1(b_1, x_2, x_3) - F_1(a_1, x_2, x_3) \big) \, dx_2 \, dx_3 = \iint_A \int_{a_1}^{b_1} \frac{\partial F_1}{\partial x_1}(x_1, x_2, x_3) \, dx_1 \, dx_2 \, dx_3 , $$
theo định lý cơ bản của giải tích theo $x_1$ với $(x_2, x_3)$ cố định. Hàm $\partial F_1 / \partial x_1$ liên tục trên $Q$, nên định lý Fubini (@thm:fubini-box) biến tích phân lặp thành $\iiint_Q \partial F_1 / \partial x_1 \, dV$.
:::

::: lean thm:gauss-box
:::

Cùng chứng minh đó đúng cho một hình hộp trong $\mathbb{R}^n$, với $2n$ mặt. Với $n = 2$, đó là dạng thông lượng của định lý Green trên một hình chữ nhật (@prop:green-flux-form).

::: example ex:sg-cube-again (Hình lập phương của Chương 14)
Trong @ex:surf-cube-flux, trường $\mathbf{F}(\mathbf{x}) = \mathbf{x}$ có thông lượng 3 ra khỏi hình lập phương đơn vị. Độ phân kỳ của nó bằng 3, và hình lập phương có thể tích 1, nên @thm:gauss-box cho ngay 3. Với hình lập phương $[0, 2]^3$, nó cho $3 \cdot 8 = 24$, và với trường $(x^2, \ y^2, \ z^2)$ trên hình lập phương đơn vị, nó cho $\iiint (2x + 2y + 2z) \, dV = 3$.
:::

Bây giờ ta chứng minh @eq:sg-div-limit. Cho $Q_h$ là hình lập phương cạnh $h$ có tâm $\mathbf{p}$. Theo @thm:gauss-box, thông lượng ra khỏi $Q_h$ là $\iiint_{Q_h} \operatorname{div} \mathbf{F} \, dV$. Cho $\varepsilon > 0$. Độ phân kỳ liên tục, nên nó khác $\operatorname{div} \mathbf{F}(\mathbf{p})$ ít hơn $\varepsilon$ trên $Q_h$ khi $h$ nhỏ. Khi đó thông lượng khác $h^3 \operatorname{div} \mathbf{F}(\mathbf{p})$ không quá $h^3 \varepsilon$. Đây là @eq:sg-div-limit.

## Các khối sơ cấp

Một khối nằm giữa hai đồ thị là dạng tương tự trong không gian của miền sơ cấp của @def:elementary-region. Với định lý Gauss, ta cần một mô tả như vậy theo mỗi hướng trong ba hướng.

::: definition def:elementary-solid (Khối sơ cấp)
Một tập $E \subseteq \mathbb{R}^3$ là một **khối sơ cấp** nếu nó có dạng sau đối với mỗi tọa độ trong ba tọa độ. Đối với tọa độ $z$:
$$ E = \{ (x, y, z) : (x, y) \in D, \ \varphi(x, y) \le z \le \psi(x, y) \} , $$
trong đó $D$ là một miền sơ cấp của mặt phẳng $xy$, và $\varphi \le \psi$ là các hàm liên tục trên $D$, thuộc lớp $C^1$ trên phần trong của $D$. Đối với các tọa độ $x$ và $y$, điều tương tự đúng với vai trò của các chữ cái được đổi chỗ. Ngoài ra, biên của $E$ gồm hữu hạn mảnh mặt chính quy.
:::

::: lean def:elementary-solid
:::

Các hình hộp, tứ diện, hình cầu và khối trụ là các khối sơ cấp. Với hình cầu bán kính $a$, miền $D$ là hình tròn bán kính $a$, và $\psi = -\varphi = \sqrt{a^2 - x^2 - y^2}$. Hàm này không có đạo hàm trên đường tròn $x^2 + y^2 = a^2$, và đó là lý do định nghĩa chỉ đòi hỏi đạo hàm bên trong $D$. Một khối nón không phải là khối sơ cấp, vì đỉnh của nó là một điểm bên trong $D$ mà tại đó $\varphi$ không có đạo hàm. Biên của một khối sơ cấp có ba phần, được vẽ trong @fig:sg-gauss-elementary. Đó là mặt trên, đồ thị của $\psi$; mặt dưới, đồ thị của $\varphi$; và thành bên, tập các điểm $(x, y, z)$ với $(x, y)$ trên $\partial D$ và $\varphi \le z \le \psi$. Thành bên thẳng đứng, và nó có thể rỗng.

::: figure fig:sg-gauss-elementary {fig=n2-gauss-elementary width=0.75}
Một khối nằm giữa đồ thị của $\varphi$ ở dưới và đồ thị của $\psi$ ở trên, trên một hình tròn $D$ của mặt phẳng $xy$. Pháp tuyến hướng ra ngoài hướng lên ở mặt trên, hướng xuống ở mặt dưới, và hướng ngang ở thành bên thẳng đứng. Một đoạn thẳng đứng đi vào khối qua mặt dưới và đi ra qua mặt trên.
:::

::: theorem thm:gauss-elementary (Định lý Gauss cho một khối sơ cấp) {lean="none: chứng minh cần tích phân thông lượng trên các mặt cong của một khối sơ cấp, và chứng minh này dài"}
Cho $E$ là một khối sơ cấp, và cho $\mathbf{F}$ là một trường vectơ thuộc lớp $C^1$ trên một tập mở chứa $E$. Khi đó
$$ \iint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_E \operatorname{div} \mathbf{F} \, dV , $$ {#eq:sg-gauss}
trong đó $\partial E$ có pháp tuyến hướng ra ngoài.
:::

::: proof
Viết $\mathbf{F} = (P, Q, R)$. Ta chứng minh
$$ \iint_{\partial E} (0, 0, R) \cdot d\mathbf{S} = \iiint_E \frac{\partial R}{\partial z} \, dV $$ {#eq:sg-gauss-third}
với mô tả của $E$ theo hướng $z$. Các mô tả theo các hướng $x$ và $y$ cho các công thức tương tự với $P$ và $Q$, và tổng là @eq:sg-gauss.

Trên thành bên, pháp tuyến nằm ngang, nên $(0, 0, R) \cdot \mathbf{n} = 0$, và thành bên cho 0. Mặt trên là đồ thị của $\psi$ trên $D$, và pháp tuyến hướng ra ngoài của nó hướng lên. Theo @eq:surf-graph-flux với trường $(0, 0, R)$, mặt trên cho $\iint_D R(x, y, \psi(x, y)) \, dA$. Nếu $\psi$ chỉ có đạo hàm bên trong $D$, như với hình cầu, ta áp dụng @eq:surf-graph-flux cho các miền nhỏ hơn bên trong $D$ rồi cho chúng lớn dần đến $D$, như trong @ex:surf-hemisphere-graph. Hàm dưới dấu tích phân $R(x, y, \psi(x, y))$ liên tục trên $D$, nên giới hạn là cùng tích phân đó. Ta bỏ qua chi tiết của giới hạn này. Mặt dưới là đồ thị của $\varphi$, và pháp tuyến hướng ra ngoài của nó hướng xuống, ngược với pháp tuyến của mảnh đồ thị. Vậy mặt dưới cho $-\iint_D R(x, y, \varphi(x, y)) \, dA$. Gộp lại,
$$ \iint_{\partial E} (0, 0, R) \cdot d\mathbf{S} = \iint_D \big( R(x, y, \psi) - R(x, y, \varphi) \big) \, dA = \iint_D \int_{\varphi(x, y)}^{\psi(x, y)} \frac{\partial R}{\partial z} \, dz \, dA , $$
theo định lý cơ bản của giải tích theo $z$. Vế phải bằng $\iiint_E \partial R / \partial z \, dV$ theo định lý Fubini cho một khối nằm giữa hai đồ thị, @eq:mult-fubini-solid.
:::

## Các ví dụ

::: example ex:sg-gauss-cylinder (Một khối trụ)
Cho $E$ là khối trụ $x^2 + y^2 \le 4$, $0 \le z \le 3$, và $\mathbf{F} = (x^3, \ y^3, \ z^2)$. Thông lượng qua mặt cong và hai hình tròn cần ba tích phân. Với định lý Gauss, $\operatorname{div} \mathbf{F} = 3x^2 + 3y^2 + 2z$, và trong tọa độ trụ
$$ \iiint_E \operatorname{div} \mathbf{F} \, dV = \int_0^3 \int_0^{2\pi} \int_0^2 (3s^2 + 2z) \, s \, ds \, d\theta \, dz = \int_0^3 2\pi (12 + 4z) \, dz = 72\pi + 36\pi = 108\pi . $$
:::

Với $\mathbf{F} = (x, 0, 0)$, $(0, y, 0)$ hoặc $(0, 0, z)$, ta có $\operatorname{div} \mathbf{F} = 1$, và định lý cho thể tích của $E$ dưới dạng một thông lượng. Trung bình của ba trường là $\mathbf{x}/3$, nên
$$ \operatorname{vol}(E) = \frac{1}{3} \iint_{\partial E} \mathbf{x} \cdot \mathbf{n} \, dS . $$ {#eq:sg-volume-flux}
Với hình cầu bán kính $a$, $\mathbf{x} \cdot \mathbf{n} = a$ trên mặt cầu, và công thức cho $\frac{1}{3} a \cdot 4\pi a^2 = \frac{4}{3}\pi a^3$.

## Kiểm tra định lý bằng số

Hàm `FluxOut` của các ví dụ tính thông lượng ra khỏi một hình hộp theo từng mặt, bằng công thức trung điểm trên mỗi mặt. Hàm `DivIntegral` tính tích phân bội ba của độ phân kỳ bằng công thức trung điểm trên $m^3$ hình hộp nhỏ. Vòng lặp thông lượng ghép cặp hai mặt có các pháp tuyến $\pm \mathbf{e}_k$, như trong chứng minh của @thm:gauss-box:

```go file=examples/N2/boxflux/boxflux.go region=flux
sum := 0.0
for k := 0; k < 3; k++ {
    i, j := (k+1)%3, (k+2)%3 // the coordinates along the two faces
    hi, hj := (b[i]-a[i])/float64(m), (b[j]-a[j])/float64(m)
    for s := 0; s < m; s++ {
        for t := 0; t < m; t++ {
            var p, q [3]float64 // the matching points on the two faces
            p[i] = a[i] + (float64(s)+0.5)*hi
            p[j] = a[j] + (float64(t)+0.5)*hj
            q = p
            p[k], q[k] = b[k], a[k]
            sum += (F(p)[k] - F(q)[k]) * hi * hj
        }
    }
}
return sum
```

Với trường của @ex:sg-gauss-cylinder trên hình hộp $[0, 1] \times [0, 2] \times [0, 3]$, cả hai hàm cho $48$ sai khác một sai số của công thức trung điểm, sai số này giảm như $1/m^2$ (@exr:sg-box-compute).

::: check chk:sg-gauss
1. Dùng @thm:gauss-box để tính thông lượng của $\mathbf{F} = (xy, \ yz, \ zx)$ ra khỏi hình lập phương đơn vị $[0, 1]^3$.
2. Dùng @eq:sg-volume-flux để tính thể tích của tứ diện có các đỉnh $\mathbf{0}$, $\mathbf{e}_1$, $\mathbf{e}_2$ và $\mathbf{e}_3$. Vì sao $\mathbf{x} \cdot \mathbf{n} = 0$ trên ba mặt của nó?
:::
