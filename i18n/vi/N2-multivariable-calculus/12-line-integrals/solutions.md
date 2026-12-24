---
title: Lời giải
source: content/N2-multivariable-calculus/12-line-integrals/solutions.md
source_hash: "e6a42de4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:li-fields
1. Các mũi tên nằm ngang. Phía trên trục $x$ chúng hướng sang phải, phía dưới thì hướng sang trái, và trên trục $x$ chúng bằng $\mathbf{0}$. Độ dài của chúng là $|y|$. Các đường dòng là nghiệm của $x' = y$ và $y' = 0$, nên $y = y_0$ và $x = x_0 + y_0 t$. Mỗi đường thẳng nằm ngang được chạy với tốc độ $|y_0|$, và mỗi điểm của trục là một đường dòng hằng.
2. $\boldsymbol{\gamma}'(t) = (e^t, 2e^{2t}) = (x, 2y)$ tại $\boldsymbol{\gamma}(t)$. Vì $e^{2t} = (e^t)^2$, vết nằm trên parabol $y = x^2$, và nó là nửa parabol có $x > 0$.
3. Trường hằng $(1, \frac12)$ là gradient của $x + \frac{y}{2}$, và trường bán kính là gradient của $\frac12(x^2 + y^2)$. Trường $(x, -y)$ là gradient của $\frac12(x^2 - y^2)$. Trường quay không phải là một gradient (@ex:li-test).
:::

::: answer chk:li-integrals
1. $\boldsymbol{\gamma}(t) = (3t, 4t)$ với $0 \le t \le 1$ có tốc độ 5, nên tích phân bằng $\int_0^1 3t \cdot 5 \, dt = \frac{15}{2}$.
2. Với $(\cos t, \sin t)$, hàm dưới dấu tích phân là $\sin t \cdot (-\sin t) - \cos t \cdot \cos t = -1$, nên tích phân bằng $-2\pi$.
3. $\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = (\cos t, \sin t, t) \cdot (-\sin t, \cos t, 1) = t$, nên công bằng $\int_0^{2\pi} t \, dt = 2\pi^2$.
:::

::: answer chk:li-reparametrization
1. Đoạn thẳng từ $(1, 1)$ đến $(0, 0)$ là đường cong ngược chiều, nên tích phân bằng $-\frac56$.
2. Có. Tích phân đường theo độ dài cung không phụ thuộc vào chiều đi (phần 3 của @thm:line-integral-reparametrization). Cả hai đều bằng $\int_0^1 (1 - t)^2 \sqrt2 \, dt = \frac{\sqrt2}{3}$.
3. Cho $\boldsymbol{\gamma}$ xác định trên $[a, b]$, và cho nó bắt đầu lại từ $\boldsymbol{\gamma}(c)$. Đường cong mới chạy dọc theo $\boldsymbol{\gamma}$ trên $[c, b]$ rồi dọc theo $\boldsymbol{\gamma}$ trên $[a, c]$. Theo @prop:li-rules, tích phân của nó là tổng của cùng hai phần đó theo thứ tự ngược lại.
:::

::: answer chk:li-gradient
1. $y \, dx + x \, dy$ là $\nabla(xy) \cdot d\mathbf{r}$, nên tích phân bằng $3 \cdot 4 - 1 \cdot 2 = 10$.
2. Đường tròn là đường cong đóng, nên công bằng 0.
3. $\partial P / \partial y = c$ và $\partial Q / \partial x = 1$, nên để có một trường gradient thì cần $c = 1$. Với $c = 1$, hàm $\frac{x^3}{3} + xy$ là một hàm thế.
:::

::: answer chk:li-conservative
1. $\partial P / \partial y = e^y = \partial Q / \partial x$, nên trường là trường đóng. Mặt phẳng là hình sao, nên trường bảo toàn theo @thm:poincare-lemma. Lấy tích phân $e^y$ theo $x$ để được $x e^y + g(y)$, rồi so sánh đạo hàm $\partial / \partial y$ của nó với $x e^y + 1$: $g' = 1$. Vậy $f(x, y) = x e^y + y$.
2. Không. $\partial P / \partial y = x^2$ và $\partial Q / \partial x = y^2$ khác nhau, nên trường không đóng, và theo @prop:li-conservative-closed nó không bảo toàn.
3. Nó là tập lồi, nên nó là hình sao. Nếu $y_1 > x_1^2$, $y_2 > x_2^2$ và $0 \le t \le 1$ thì $(1 - t)y_1 + t y_2 > (1 - t)x_1^2 + t x_2^2 \ge \big( (1 - t)x_1 + t x_2 \big)^2$, vì $x^2$ là một hàm lồi.
:::

::: answer chk:li-winding
1. $\mathbf{A}(\boldsymbol{\gamma}(t)) = (\sin 3t, \cos 3t)$ và $\boldsymbol{\gamma}'(t) = (-3\sin 3t, -3\cos 3t)$, nên hàm dưới dấu tích phân bằng $-3$ và số vòng quấn là $\frac{-6\pi}{2\pi} = -3$. Đường cong đi ba vòng quanh gốc tọa độ theo chiều kim đồng hồ.
2. Nó bằng 0, theo phần 2 của @prop:li-winding-rules: hình vuông nằm trong nửa mặt phẳng $x > \frac12$, nửa mặt phẳng này không chứa gốc tọa độ.
3. Có. Nửa mặt phẳng bên phải là tập lồi và không chứa gốc tọa độ, nên @thm:poincare-lemma áp dụng được. Một hàm thế là $\arctan(y / x)$, và trên nửa mặt phẳng đó nó chính là góc $\theta$.
:::

## Bài tập

::: solution exr:li-scalar-practice
1. $\boldsymbol{\gamma}(t) = (1 - t, t)$ có tốc độ $\sqrt2$, và trên đoạn thẳng này $x + y = 1$. Tích phân bằng $\sqrt2$.
2. Tốc độ là $\lVert (-\sin t, \cos t, 1) \rVert = \sqrt2$, nên tích phân bằng $\int_0^{2\pi} t \sqrt2 \, dt = 2\sqrt2\,\pi^2$.
3. $\boldsymbol{\gamma}(t) = (t, t^2)$ có tốc độ $\sqrt{1 + 4t^2}$, nên tích phân bằng $\int_0^1 t\sqrt{1 + 4t^2} \, dt = \Big[ \frac{1}{12} (1 + 4t^2)^{3/2} \Big]_0^1 = \frac{5\sqrt5 - 1}{12} \approx 0.85$.
:::

::: solution exr:li-vector-practice
1. Trên $(t, t)$, hàm dưới dấu tích phân là $t^2 + t^2$, và tích phân bằng $\frac23$.
2. Trên $(t, t^2)$, $dx = dt$ và $dy = 2t \, dt$, nên hàm dưới dấu tích phân là $t^2 + t^3 \cdot 2t$, và tích phân bằng $\frac13 + \frac25 = \frac{11}{15}$.
3. Trên trục $x$, $(t, 0)$, hàm dưới dấu tích phân là $t^2$, cho giá trị $\frac13$. Trên cạnh thẳng đứng, $(1, t)$, nó là $xy \cdot 1 = t$, cho giá trị $\frac12$. Tổng là $\frac56$.

Ba giá trị khác nhau, nên trường không bảo toàn. Phép thử cũng cho cùng kết luận: $\partial P / \partial y = 0$ nhưng $\partial Q / \partial x = y$.
:::

::: solution exr:li-work-helix
$\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = (-\sin t, \cos t, t) \cdot (-\sin t, \cos t, 1) = 1 + t$, nên công bằng $2\pi + 2\pi^2$. Dọc theo đường xoắn ốc chạy ngược chiều, công bằng $-(2\pi + 2\pi^2)$, theo @thm:line-integral-reparametrization.
:::

::: solution exr:li-closed-practice
1. Đóng, vì $\partial P / \partial y = 1 = \partial Q / \partial x$. Một hàm thế là $x^2 + xy + y^2$.
2. Đóng, vì cả hai đạo hàm đều bằng $2y$. Một hàm thế là $xy^2 + y$.
3. Không đóng: $\partial P / \partial y = x$ và $\partial Q / \partial x = y$.
4. Đóng, vì cả hai đạo hàm đều bằng $-e^x \sin y$. Một hàm thế là $e^x \cos y$.

Trong mỗi trường hợp trường đóng, mặt phẳng là hình sao, nên theo @thm:poincare-lemma tồn tại một hàm thế.
:::

::: solution exr:li-potential-space
1. $\partial P / \partial y = 1 = \partial Q / \partial x$, $\partial P / \partial z = 2x = \partial R / \partial x$ và $\partial Q / \partial z = 0 = \partial R / \partial y$. Lấy tích phân $P$ theo $x$: $f = x^2 z + xy + g(y, z)$. Khi đó $\partial f / \partial y = x + \partial g / \partial y = x$, nên $g = k(z)$. Tiếp theo $\partial f / \partial z = x^2 + k'(z) = x^2 + 1$, nên $k(z) = z$. Một hàm thế là $f(x, y, z) = x^2 z + xy + z$.
2. $\mathbf{F}(t\mathbf{x}) \cdot \mathbf{x} = (2t^2 xz + ty)x + tx \cdot y + (t^2 x^2 + 1)z = 3t^2 x^2 z + 2t xy + z$. Tích phân trên $0 \le t \le 1$ là $x^2 z + xy + z$, đúng là hàm thế ở trên.
3. Đường cong đi từ $(0, 0, 0)$ đến $(1, 2, 3)$, nên công bằng $f(1, 2, 3) - f(0, 0, 0) = 3 + 2 + 3 = 8$.
:::

::: solution exr:li-central-work
1. Ở đây $g(r) = 1/r^2$, có nguyên hàm $h(r) = -1/r$. Vậy $f(\mathbf{x}) = -1/\lVert \mathbf{x} \rVert$ là một hàm thế.
2. $\lVert (0, 3, 4) \rVert = 5$, nên công bằng $-\frac15 - (-1) = \frac45$.
3. Công bằng $1 - \frac1R$, và giới hạn của nó là 1. Lực đẩy đẩy điện tích ra xa và truyền cho nó một lượng năng lượng hữu hạn, ngay cả trên một đường đi dài vô hạn.
:::

::: solution exr:li-ellipse-circulation
1. $\oint x \, dy = \int_0^{2\pi} a\cos t \cdot b\cos t \, dt = \pi ab$, và $\oint -y \, dx = \int_0^{2\pi} (-b\sin t)(-a\sin t) \, dt = \pi ab$.
2. $\frac12 (\pi ab + \pi ab) = \pi ab$, chính là diện tích của elip. Chương 13 chứng minh rằng $\frac12 \oint x \, dy - y \, dx$ là diện tích của miền nằm bên trong mỗi đường cong đóng loại này.
3. $x \, dx = \nabla \big( \frac{x^2}{2} \big) \cdot d\mathbf{r}$, và đường cong là đóng, nên tích phân bằng 0.
:::

::: solution exr:li-estimate
1. $\lVert \mathbf{F} \rVert^2 = \sin^2(xy) + \cos^2(x + y) \le 2$, nên $M = \sqrt2$, và độ dài của đường tròn là $2\pi$.
2. Trường hằng $(1, 0)$ và đoạn thẳng từ $(0, 0)$ đến $(1, 0)$: tích phân bằng 1, $M = 1$ và $L = 1$. Tổng quát, dấu bằng xảy ra khi $\mathbf{F}$ có độ dài $M$ và hướng theo $\boldsymbol{\gamma}'$ tại mỗi điểm của đường cong.
3. $\mathbf{F}$ liên tục trên một hình tròn đóng tâm $\mathbf{p}$, nên theo @thm:extreme-value-rn nó bị chặn trên hình tròn đó bởi một số $M$ nào đó. Với $n$ lớn, đường tròn nằm trong hình tròn này, và cận cho $|\oint_{\boldsymbol{\gamma}_n} \mathbf{F} \cdot d\mathbf{r}| \le M \cdot 2\pi / n \to 0$. Trường góc không xác định tại $\mathbf{0}$, và trên đường tròn bán kính $1/n$ độ dài của nó là $n$. Khi đó cận là $n \cdot 2\pi/n = 2\pi$, và tích phân bằng $2\pi$ với mỗi $n$.
:::

::: solution exr:li-wire-helix
1. $\mathbf{B}(\boldsymbol{\gamma}(t)) = (-\sin t, \cos t, 0)$ và $\boldsymbol{\gamma}'(t) = (-\sin t, \cos t, 1)$, nên hàm dưới dấu tích phân bằng 1, và tích phân bằng $4\pi$.
2. Một điểm $(x, y, z)$ thuộc $V$ khi và chỉ khi $(x, y)$ thuộc tập $U$ của @prop:li-angle-potential. Vậy $V$ là tập mở, và $f(x, y, z) = \theta(x, y)$ thuộc lớp $C^1$ trên $V$, với $\nabla f = (\partial\theta / \partial x, \partial\theta / \partial y, 0) = \mathbf{B}$.
3. Đường xoắn ốc cắt nửa mặt phẳng tại $t = \pi$ và $t = 3\pi$, tại các điểm $(-1, 0, \pi)$ và $(-1, 0, 3\pi)$. Vậy nó không phải là một đường cong trong $V$, và định lý không áp dụng được. Dọc theo đường xoắn ốc, góc tăng thêm $4\pi$, nhưng $\theta$ nhảy lùi $2\pi$ mỗi lần đường xoắn ốc cắt qua nửa mặt phẳng.
:::

::: solution exr:li-compute
Tệp `examples/N2/lineint/lineint_test.go` thực hiện cả ba phần:

```go file=examples/N2/lineint/lineint_test.go region=samples
rot := func(p Vec) Vec { return Vec{-p.Y, p.X} }
for _, m := range []int{10, 100, 1000} {
    s := Polyline(rot, circle(m))
    fmt.Printf("m=%-5d estimate %.8f  error %.1e\n", m, s, s-2*math.Pi)
}
// The limacon r = 1/2 + cos t and three points.
m := 2000
p := make([]Vec, m+1)
for k := range p {
    t := 2 * math.Pi * float64(k) / float64(m)
    r := 0.5 + math.Cos(t)
    p[k] = Vec{r * math.Cos(t), r * math.Sin(t)}
}
for _, c := range []Vec{{0.25, 0}, {1, 0}, {-0.6, 0}} {
    w := Winding(p, c)
    fmt.Printf("around (%5.2f, %4.2f): estimate %+.6f  rounded %d\n", c.X, c.Y, w, int(math.Round(w)))
}
```
Kết quả in ra của nó:
```text
m=10    estimate 5.87785252  error -4.1e-01
m=100   estimate 6.27905195  error -4.1e-03
m=1000  estimate 6.28314397  error -4.1e-05
around ( 0.25, 0.00): estimate +2.000007  rounded 2
around ( 1.00, 0.00): estimate +1.000002  rounded 1
around (-0.60, 0.00): estimate -0.000000  rounded 0
```
1. Với một dây cung từ $\mathbf{p}_k$ đến $\mathbf{p}_{k+1}$ có trung điểm $\mathbf{m}$, số hạng tương ứng là $(-m_2, m_1) \cdot (\mathbf{p}_{k+1} - \mathbf{p}_k) = \det(\mathbf{m}, \mathbf{p}_{k+1} - \mathbf{p}_k)$. Với $\mathbf{m} = \frac12(\mathbf{p}_k + \mathbf{p}_{k+1})$, số hạng này bằng $\det(\mathbf{p}_k, \mathbf{p}_{k+1}) = \sin(2\pi/m)$, như nhau với mọi dây cung. Vậy tổng là $m \sin(2\pi/m)$. Với $h = 2\pi/m$ và $\sin h = h - h^3/6 + \dots$, tổng bằng $2\pi - (2\pi)^3/(6m^2) + \dots$, và $(2\pi)^3/600 \approx 0.41$, khớp với kết quả in ra.
2. Các giá trị làm tròn 2, 1 và 0 là các số vòng quấn của @fig:li-winding-number.
3. Nếu một trung điểm trùng đúng với $\mathbf{p}$, thì `Angle` chia 0 cho 0, và phép chia này cho giá trị dấu phẩy động NaN (not a number, “không phải một số”). Go không dừng lại vì điều này, và tổng là NaN. Nếu $\mathbf{p}$ nằm trên đường cong nhưng không phải là một trung điểm, chương trình trả về một số. Theo @pit:li-winding-on-curve, số này không có ý nghĩa gì, vì số vòng quấn không được định nghĩa cho các điểm nằm trên đường cong.
:::

::: solution exr:li-flow-no-cycle
1. Theo quy tắc dây chuyền, $\frac{d}{dt} f(\boldsymbol{\gamma}(t)) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$, và $\boldsymbol{\gamma}'(t) = \nabla f(\boldsymbol{\gamma}(t))$.
2. Đường cong thuộc lớp $C^1$, vì $\boldsymbol{\gamma}' = \nabla f(\boldsymbol{\gamma})$ liên tục. Theo @thm:gradient-theorem và phần 1,
$$ 0 = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) = \int_a^b \lVert \nabla f(\boldsymbol{\gamma}(t)) \rVert^2 \, dt . $$
Hàm dưới dấu tích phân liên tục và không âm, nên nó bằng 0 tại mỗi $t \in [a, b]$: nếu nó dương tại một điểm, thì nó dương trên một khoảng nhỏ, và tích phân sẽ dương. Vậy $\boldsymbol{\gamma}'(t) = \mathbf{0}$ với mọi $t \in [a, b]$, và $\boldsymbol{\gamma}$ là hằng trên $[a, b]$ theo định lý giá trị trung bình áp dụng cho từng tọa độ.
3. Các đường tròn là các đường dòng đóng không phải hằng. Vậy trường quay không phải là một gradient trên bất kỳ tập mở nào chứa một đường tròn như vậy. Điều này phù hợp với @ex:li-test.
:::

::: solution exr:li-winding-constant
1. Khai triển bình phương của chuẩn:
$$ \Big\lVert \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert^2} - \frac{\mathbf{v}}{\lVert \mathbf{v} \rVert^2} \Big\rVert^2 = \frac{1}{\lVert \mathbf{u} \rVert^2} - \frac{2 \, \mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2} + \frac{1}{\lVert \mathbf{v} \rVert^2} = \frac{\lVert \mathbf{v} \rVert^2 - 2\,\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{u} \rVert^2}{\lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2} = \frac{\lVert \mathbf{u} - \mathbf{v} \rVert^2}{\lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2} . $$
Trường góc là $\mathbf{A}(\mathbf{u}) = J(\mathbf{u} / \lVert \mathbf{u} \rVert^2)$ với phép quay $J(x, y) = (-y, x)$, phép quay này bảo toàn độ dài. Vậy cùng cận đó cũng đúng cho $\mathbf{A}$.
2. Vết $K$ đóng và bị chặn, vì nó là ảnh của $[a, b]$ qua một ánh xạ liên tục. Khoảng cách đến $\mathbf{p}_0$ là một hàm liên tục, nên theo @thm:extreme-value-rn nó có giá trị nhỏ nhất $d$ trên $K$, và $d > 0$ vì $\mathbf{p}_0 \notin K$. Với $\mathbf{x} \in K$ và $\lVert \mathbf{p} - \mathbf{p}_0 \rVert < d/2$ ta có $\lVert \mathbf{x} - \mathbf{p}_0 \rVert \ge d$ và $\lVert \mathbf{x} - \mathbf{p} \rVert > d/2$. Theo phần 1, với $\mathbf{u} = \mathbf{x} - \mathbf{p}$ và $\mathbf{v} = \mathbf{x} - \mathbf{p}_0$,
$$ \lVert \mathbf{A}_{\mathbf{p}}(\mathbf{x}) - \mathbf{A}_{\mathbf{p}_0}(\mathbf{x}) \rVert \le \frac{\lVert \mathbf{p} - \mathbf{p}_0 \rVert}{(d/2) \, d} . $$
Theo phần 1 và phần 3 của @prop:li-rules, $2\pi |w(\boldsymbol{\gamma}, \mathbf{p}) - w(\boldsymbol{\gamma}, \mathbf{p}_0)| \le 2 L \lVert \mathbf{p} - \mathbf{p}_0 \rVert / d^2$. Chia hai vế cho $2\pi$.
3. Cho $\mathbf{p}$ và $\mathbf{q}$ là hai điểm của một tập $S$ như vậy, và cho $\boldsymbol{\sigma} \colon [0, 1] \to S$ là một đường đi từ $\mathbf{p}$ đến $\mathbf{q}$. Theo phần 2, hàm $s \mapsto w(\boldsymbol{\gamma}, \boldsymbol{\sigma}(s))$ liên tục, và theo @thm:winding-integer các giá trị của nó là số nguyên. Nếu nó nhận hai giá trị khác nhau, thì theo định lý giá trị trung gian (@thm:intermediate-value) nó nhận mọi số nằm giữa hai giá trị đó, và trong các số này có những số không nguyên. Vậy nó là hằng, và $w(\boldsymbol{\gamma}, \mathbf{p}) = w(\boldsymbol{\gamma}, \mathbf{q})$.
4. Cho $\mathbf{q}$ là một điểm bên ngoài hình tròn được nối với $\mathbf{p}$ bằng một đường đi nằm ngoài $K$. Theo phần 3 của @prop:li-winding-rules, $w(\boldsymbol{\gamma}, \mathbf{q}) = 0$. Vết của đường đi là tập liên thông đường và không giao với $K$, nên theo phần 3, $w(\boldsymbol{\gamma}, \mathbf{p}) = w(\boldsymbol{\gamma}, \mathbf{q}) = 0$.
:::

::: solution exr:li-dog-leash
Với $0 \le s \le 1$, đặt $\boldsymbol{\gamma}_s = \boldsymbol{\delta} + s(\boldsymbol{\gamma} - \boldsymbol{\delta})$. Mỗi $\boldsymbol{\gamma}_s$ là một đường cong đóng trơn từng khúc với cùng phân hoạch đó, và nó không đi qua gốc tọa độ:
$$ \lVert \boldsymbol{\gamma}_s(t) \rVert \ge \lVert \boldsymbol{\delta}(t) \rVert - s \lVert \boldsymbol{\gamma}(t) - \boldsymbol{\delta}(t) \rVert > 0 . $$
Đặt $W(s) = w(\boldsymbol{\gamma}_s, \mathbf{0})$. Trên mỗi khúc $[t_{i-1}, t_i]$, hàm dưới dấu tích phân
$$ \phi(s, t) = \mathbf{A}\big( \boldsymbol{\delta}(t) + s(\boldsymbol{\gamma}(t) - \boldsymbol{\delta}(t)) \big) \cdot \big( \boldsymbol{\delta}'(t) + s(\boldsymbol{\gamma}'(t) - \boldsymbol{\delta}'(t)) \big) $$
liên tục trên tập đóng và bị chặn $[0, 1] \times [t_{i-1}, t_i]$, nên theo @thm:uniform-continuity-rn nó liên tục đều trên tập đó. Với $\varepsilon > 0$ có $\eta > 0$ sao cho $|\phi(s, t) - \phi(s_0, t)| < \varepsilon$ với mọi $t$ khi $|s - s_0| < \eta$. Khi đó các tích phân trên khúc này sai khác nhau không quá $\varepsilon (t_i - t_{i-1})$. Vậy $W$ liên tục trên $[0, 1]$. Theo @thm:winding-integer các giá trị của nó là số nguyên, nên $W$ là hằng, theo lập luận ở phần 3 của @exr:li-winding-constant. Do đó $w(\boldsymbol{\delta}, \mathbf{0}) = W(0) = W(1) = w(\boldsymbol{\gamma}, \mathbf{0})$.
:::

::: solution exr:li-punctured-plane
Đặt $\mathbf{G} = \mathbf{F} - c\mathbf{A}$. Đây là trường đóng, vì nó là tổng của các trường đóng, và $\oint_C \mathbf{G} \cdot d\mathbf{r} = 2\pi c - c \cdot 2\pi = 0$ theo @eq:li-angle-circle.

Cho $U_1$ là mặt phẳng bỏ đi nửa đường thẳng $\{(x, 0) : x \le 0\}$ và $U_2$ là mặt phẳng bỏ đi $\{(x, 0) : x \ge 0\}$. Chúng là các tập mở, và lần lượt là hình sao đối với $(1, 0)$ và $(-1, 0)$, nên theo @thm:poincare-lemma có hàm thế $g_1$ của $\mathbf{G}$ trên $U_1$ và hàm thế $g_2$ trên $U_2$. Giao của chúng là hợp của nửa mặt phẳng trên mở $H_+$ và nửa mặt phẳng dưới mở $H_-$. Trên giao đó $\nabla(g_1 - g_2) = \mathbf{0}$. Mỗi nửa mặt phẳng là tập lồi, nên theo @thm:gradient-theorem áp dụng dọc theo các đoạn thẳng, $g_1 - g_2$ là một hằng số $k_+$ trên $H_+$ và một hằng số $k_-$ trên $H_-$.

Theo lời giải của @chk:li-reparametrization, ta có thể chạy đường tròn đơn vị bắt đầu từ $(0, -1)$. Nửa bên phải $C_r$, từ $(0, -1)$ qua $(1, 0)$ đến $(0, 1)$, nằm trong $U_1$. Nửa bên trái $C_l$, từ $(0, 1)$ qua $(-1, 0)$ đến $(0, -1)$, nằm trong $U_2$. Do đó
$$ 0 = \oint_C \mathbf{G} \cdot d\mathbf{r} = \big( g_1(0, 1) - g_1(0, -1) \big) + \big( g_2(0, -1) - g_2(0, 1) \big) = k_+ - k_- . $$
Bây giờ đặt $g = g_1$ trên $U_1$ và $g = g_2 + k_+$ trên $U_2$. Trên giao, hai công thức cho cùng một giá trị, vì $k_+ = k_-$. Hợp của $U_1$ và $U_2$ là $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. Gần mỗi điểm, $g$ bằng $g_1$ hoặc bằng $g_2 + k_+$, nên nó thuộc lớp $C^1$ và $\nabla g = \mathbf{G}$.
:::

::: solution exr:li-gradient-lean
Chứng minh này chính là chứng minh của @thm:gradient-theorem. Quy tắc dây chuyền `HasFDerivAt.comp_hasDerivAt` cho đạo hàm của $t \mapsto f(\boldsymbol{\gamma}(t))$, và `integral_eq_sub_of_hasDerivAt` là định lý cơ bản thứ hai của giải tích. Chứng minh cũng cần hàm dưới dấu tích phân khả tích, và điều này suy ra từ tính liên tục của nó. Trong phiên bản Mathlib này, `ContDiff.differentiable` và `ContDiff.continuous_fderiv` nhận sự kiện `1 ≠ 0` làm một đối số. Tệp sau biên dịch được với Mathlib:
```lean
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

open intervalIntegral

/-- The gradient theorem: the line integral of the derivative of `f` along `γ`
is the change of `f` between the ends of the curve. -/
theorem gradient_theorem (f : ℝ × ℝ → ℝ) (γ : ℝ → ℝ × ℝ) (hf : ContDiff ℝ 1 f)
    (hγ : ContDiff ℝ 1 γ) (a b : ℝ) :
    ∫ t in a..b, fderiv ℝ f (γ t) (deriv γ t) = f (γ b) - f (γ a) := by
  apply integral_eq_sub_of_hasDerivAt
  · intro t _
    have h1 : HasFDerivAt f (fderiv ℝ f (γ t)) (γ t) :=
      (hf.differentiable one_ne_zero (γ t)).hasFDerivAt
    have h2 : HasDerivAt γ (deriv γ t) t := (hγ.differentiable one_ne_zero t).hasDerivAt
    exact h1.comp_hasDerivAt t h2
  · apply Continuous.intervalIntegrable
    have h1 : Continuous fun t => fderiv ℝ f (γ t) :=
      (hf.continuous_fderiv one_ne_zero).comp hγ.continuous
    have h2 : Continuous fun t => deriv γ t := hγ.continuous_deriv_one
    exact h1.clm_apply h2
```
:::

::: solution exr:li-fta
1. $\boldsymbol{\gamma}_0(t) = p(0) = a_0$ với mọi $t$. Vận tốc của nó là $\mathbf{0}$, nên tích phân đường của nó bằng 0.
2. Cho $R > 0$. Hàm $(\rho, t) \mapsto \mathbf{A}(p(\rho e^{it})) \cdot \frac{\partial}{\partial t} p(\rho e^{it})$ liên tục trên $[0, R] \times [0, 2\pi]$. Ở đây $\mathbf{A}$ xác định, vì $p$ không có nghiệm, và $\frac{\partial}{\partial t} p(\rho e^{it}) = p'(\rho e^{it}) \, i\rho e^{it}$ liên tục. Như trong lời giải của @exr:li-dog-leash, tính liên tục đều cho thấy $\rho \mapsto w(\boldsymbol{\gamma}_\rho, \mathbf{0})$ liên tục trên $[0, R]$. Các giá trị của nó là số nguyên, nên nó là hằng trên $[0, R]$, với mỗi $R$, và do đó là hằng trên $[0, \infty)$.
3. Đặt $z = \rho e^{it}$ và $S = |a_0| + \dots + |a_{n-1}|$. Vì $\rho > 1$, ta có $\rho^k \le \rho^{n-1}$ với $k \le n - 1$, và
$$ |p(z) - z^n| \le |a_{n-1}| \rho^{n-1} + \dots + |a_0| \le S \rho^{n-1} < \rho \cdot \rho^{n-1} = \rho^n = |z^n| . $$
Vậy $\boldsymbol{\gamma}_\rho$ và $\boldsymbol{\delta}(t) = z^n = \rho^n e^{int}$ thỏa mãn điều kiện của @exr:li-dog-leash. Đường cong $\boldsymbol{\delta}(t) = (\rho^n \cos nt, \rho^n \sin nt)$ chạy $n$ vòng ngược chiều kim đồng hồ quanh đường tròn bán kính $\rho^n$: hàm dưới dấu tích phân $\mathbf{A}(\boldsymbol{\delta}) \cdot \boldsymbol{\delta}'$ bằng $n$, và $w(\boldsymbol{\delta}, \mathbf{0}) = n$. Vậy $w(\boldsymbol{\gamma}_\rho, \mathbf{0}) = n$.
4. Theo phần 1 và phần 2, số vòng quấn bằng 0 với mọi $\rho$, và theo phần 3 nó bằng $n \ge 1$ với $\rho$ lớn. Mâu thuẫn này chứng tỏ $p$ có một nghiệm.
:::

::: hint exr:li-flow-no-cycle
Ở phần 2, hãy dùng @thm:gradient-theorem cho đường cong đóng, và sự kiện rằng một hàm liên tục không âm có tích phân bằng 0 thì bằng 0.
:::

::: hint exr:li-winding-constant
Ở phần 2, hãy tìm khoảng cách từ $\mathbf{p}$ đến các điểm của $K$, và dùng cận $ML$ của @prop:li-rules. Ở phần 3, một hàm liên tục nhận giá trị nguyên trên một khoảng thì là hằng.
:::

::: hint exr:li-dog-leash
Kéo con chó về phía người dọc theo sợi dây: xét các đường cong $\boldsymbol{\delta} + s(\boldsymbol{\gamma} - \boldsymbol{\delta})$ với $0 \le s \le 1$. Không đường cong nào trong số đó đi qua cái cây, và các số vòng quấn của chúng phụ thuộc liên tục vào $s$.
:::

::: hint exr:li-punctured-plane
Trường $\mathbf{F} - c\mathbf{A}$ có hàm thế trên mặt phẳng bỏ đi nửa âm của trục $x$ và trên mặt phẳng bỏ đi nửa dương của trục $x$. Hãy so sánh hai hàm thế này trên nửa mặt phẳng trên và trên nửa mặt phẳng dưới, rồi dùng tích phân quanh đường tròn.
:::

::: hint exr:li-gradient-lean
Dùng `intervalIntegral.integral_eq_sub_of_hasDerivAt`. Với đạo hàm, hãy kết hợp `HasFDerivAt` cho $f$ với `HasDerivAt` cho $\boldsymbol{\gamma}$. Với tính khả tích, hãy chứng minh rằng hàm dưới dấu tích phân liên tục, bằng `continuous_fderiv` và `continuous_deriv_one`.
:::

::: hint exr:li-fta
Với $\rho$ lớn, hãy so sánh $p(\rho e^{it})$ với $\rho^n e^{int}$ bằng @exr:li-dog-leash. Với tính liên tục theo $\rho$, hãy dùng tính liên tục đều của hàm dưới dấu tích phân trên $[0, R] \times [0, 2\pi]$.
:::
