---
title: "Đa tạp ổn định và đa tạp không ổn định"
source: content/N4-ordinary-differential-equations/09-linearization/05-lzn-stable-manifold.md
source_hash: "1de52be1"
translator: agent
reviewed_by: ""
---

Định lý Hartman-Grobman nói rằng các điểm mà nghiệm của chúng dần tới một điểm cân bằng hyperbolic tạo thành một bản sao tôpô của $E^s$. Mục này chứng minh nhiều hơn: chúng tạo thành một mặt trơn, đồ thị của một hàm trơn trên $E^s$, tiếp xúc với $E^s$ tại điểm cân bằng. Các đa tạp ổn định và không ổn định này sắp xếp chân dung pha. Trong ví dụ cạnh tranh, chúng tách hai kết cục, và chúng có thể được tính bằng phương pháp Runge-Kutta của Chương 1.

## Tập ổn định

::: definition def:lzn-stable-set (Tập ổn định và tập không ổn định)
Cho $\mathbf{p}$ là một điểm cân bằng của @eq:lzn-system. **Tập ổn định** của $\mathbf{p}$ là tập $W^s(\mathbf{p})$ gồm các điểm $\boldsymbol{\xi} \in W$ mà nghiệm của nó tồn tại với mọi $t \ge 0$ và thỏa mãn $\varphi_t(\boldsymbol{\xi}) \to \mathbf{p}$ khi $t \to \infty$. **Tập không ổn định** $W^u(\mathbf{p})$ được định nghĩa theo cùng cách với $t \le 0$ và $t \to -\infty$. Với một lân cận $U$ của $\mathbf{p}$, *tập ổn định địa phương* $W^s_U(\mathbf{p})$ là tập các điểm $\boldsymbol{\xi} \in U$ với $\varphi_t(\boldsymbol{\xi}) \in U$ với mọi $t \ge 0$.
:::

::: lean def:lzn-stable-set
:::

Cả hai tập đều bất biến: cùng với $\boldsymbol{\xi}$, chúng chứa toàn bộ quỹ đạo của nó. Với hệ tuyến tính $\mathbf{y}' = A\mathbf{y}$ với $A$ hyperbolic, tập ổn định của $\mathbf{0}$ là $E^s$ và tập không ổn định là $E^u$. Với một điểm hút, $W^s(\mathbf{p})$ là miền hút, một tập mở theo @thm:lzn-attracting. Với một điểm yên ngựa, nó mỏng. Với @eq:lzn-quadratic-saddle nó là parabol $y = -x^2/3$, và tập không ổn định là trục $y$.

::: theorem thm:lzn-stable-manifold (Định lý đa tạp ổn định)
Cho $\mathbf{f}$ thuộc lớp $C^k$, $k \ge 1$, trên tập mở $W \subseteq \mathbb{R}^n$, và cho $\mathbf{p}$ là một điểm cân bằng hyperbolic của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, với các không gian con ổn định và không ổn định $E^s$ và $E^u$ của $A = D\mathbf{f}(\mathbf{p})$. Có một lân cận $U$ của $\mathbf{p}$, một lân cận $B$ của $\mathbf{0}$ trong $E^s$ và một ánh xạ $\boldsymbol{\psi} \colon B \to E^u$ thuộc lớp $C^k$, với $\boldsymbol{\psi}(\mathbf{0}) = \mathbf{0}$ và $D\boldsymbol{\psi}(\mathbf{0}) = 0$, sao cho
$$ W^s_U(\mathbf{p}) = \{ \mathbf{p} + \mathbf{u} + \boldsymbol{\psi}(\mathbf{u}) : \mathbf{u} \in B \} . $$
Mọi nghiệm xuất phát trên tập này dần tới $\mathbf{p}$ với tốc độ mũ, và $W^s(\mathbf{p})$ là hợp của các tập $\varphi_{-t}\big(W^s_U(\mathbf{p})\big)$ với $t \ge 0$. Điều tương tự đúng với $W^u_U(\mathbf{p})$, với một ánh xạ từ một lân cận của $\mathbf{0}$ trong $E^u$ vào $E^s$.
:::

Tập $W^s_U(\mathbf{p})$ là **đa tạp ổn định địa phương** của $\mathbf{p}$, và $W^s(\mathbf{p})$ là **đa tạp ổn định** của nó. Tương tự, $W^u(\mathbf{p})$ là **đa tạp không ổn định** của nó. Đa tạp ổn định địa phương là một đồ thị trên $E^s$, có số chiều bằng số chiều của $E^s$, và nó tiếp xúc với $E^s$ tại $\mathbf{p}$, vì $D\boldsymbol{\psi}(\mathbf{0}) = 0$. Đa tạp ổn định toàn cục có thể gấp lại và cuộn quanh trong không gian pha, như trong @fig:lzn-stable-manifold. Khẳng định cuối của định lý đúng vì một nghiệm dần tới $\mathbf{p}$ thì đi vào $U$ và từ một thời điểm nào đó trở đi nằm lại trong đó.

## Điểm yên ngựa phẳng

Ta chứng minh định lý cho một điểm yên ngựa trong mặt phẳng, trong một hệ tọa độ mà ở đó phần tuyến tính là đường chéo và phần phi tuyến có một hằng số Lipschitz toàn cục nhỏ. Trường hợp tổng quát đi theo cùng hướng, với $E^s$ và $E^u$ thay cho hai trục và các chuẩn thích nghi của @lem:lzn-adapted thay cho các giá trị tuyệt đối [@teschl2012, Section 9.2]. Trong mặt phẳng ta dùng chuẩn max $|\mathbf{z}| = \max(|x|, |y|)$ với $\mathbf{z} = (x, y)$.

::: proposition prop:lzn-planar-saddle (Đa tạp ổn định của một điểm yên ngựa phẳng)
Cho $\lambda, \mu > 0$, và xét
$$ x' = -\lambda x + g(x, y) , \qquad y' = \mu y + h(x, y) , $$ {#eq:lzn-planar-saddle}
trong đó $g$ và $h$ triệt tiêu tại $\mathbf{0}$ và thỏa mãn $|g(\mathbf{z}) - g(\mathbf{w})| \le L |\mathbf{z} - \mathbf{w}|$ và $|h(\mathbf{z}) - h(\mathbf{w})| \le L |\mathbf{z} - \mathbf{w}|$ với mọi $\mathbf{z}, \mathbf{w} \in \mathbb{R}^2$, với $4L \le \min(\lambda, \mu)$. Khi đó có một hàm $\psi \colon \mathbb{R} \to \mathbb{R}$ với $\psi(0) = 0$ và $|\psi(\xi) - \psi(\eta)| \le \frac13 |\xi - \eta|$ sao cho:

1. Nghiệm đi qua $(\xi, \zeta)$ bị chặn với $t \ge 0$ đúng khi $\zeta = \psi(\xi)$.
2. Các nghiệm này thỏa mãn $|\mathbf{z}(t)| \le 2 |\xi| e^{-\lambda t / 2}$ với $t \ge 0$.
3. Nếu $h$ thuộc lớp $C^1$ với $Dh(\mathbf{0}) = 0$, thì $\psi$ khả vi tại $0$ với $\psi'(0) = 0$.

Vậy tập ổn định của $\mathbf{0}$ là đồ thị của $\psi$.
:::

::: proof
Vế phải của @eq:lzn-planar-saddle là Lipschitz toàn cục, nên nó tăng nhiều nhất là tuyến tính, và mọi nghiệm tồn tại với mọi $t$ theo @prop:exu-linear-growth. Cho $X$ là không gian các ánh xạ liên tục bị chặn $\mathbf{z} \colon [0, \infty) \to \mathbb{R}^2$ với chuẩn $\lVert \mathbf{z} \rVert = \sup_{t \ge 0} |\mathbf{z}(t)|$. Nó đầy đủ: theo @thm:cmpl-bounded-functions các hàm bị chặn tạo thành một không gian đầy đủ, và một giới hạn đều của các hàm liên tục là liên tục.

*Các nghiệm bị chặn là các điểm bất động.* Cho $\mathbf{z} = (x, y)$ là một nghiệm bị chặn với $t \ge 0$, với $x(0) = \xi$, và viết $g(s)$ và $h(s)$ thay cho $g(\mathbf{z}(s))$ và $h(\mathbf{z}(s))$. Các hàm này bị chặn, vì $|h(\mathbf{z})| \le L|\mathbf{z}|$. Biến thiên hằng số (@thm:lsys-variation-constants) cho
$$ x(t) = e^{-\lambda t} \xi + \int_0^t e^{-\lambda(t - s)} g(s) \, ds , \qquad y(t) = e^{\mu t} \Big( y(0) + \int_0^t e^{-\mu s} h(s) \, ds \Big) . $$
Tích phân $\int_0^\infty e^{-\mu s} h(s) \, ds$ hội tụ. Vì $y$ bị chặn và $e^{\mu t} \to \infty$, biểu thức trong ngoặc dần tới $0$, nên $y(0) = -\int_0^\infty e^{-\mu s} h(s) \, ds$ và
$$ y(t) = -\int_t^\infty e^{-\mu(s - t)} h(s) \, ds . $$
Vậy $\mathbf{z}$ là một điểm bất động của toán tử $T_\xi$ trên $X$ xác định bởi
$$ T_\xi(\mathbf{z})(t) = \Big( e^{-\lambda t} \xi + \int_0^t e^{-\lambda(t - s)} g(\mathbf{z}(s)) \, ds , \; -\int_t^\infty e^{-\mu(s - t)} h(\mathbf{z}(s)) \, ds \Big) . $$ {#eq:lzn-saddle-operator}
Ngược lại, một điểm bất động của $T_\xi$ khả vi, là nghiệm của @eq:lzn-planar-saddle, như việc lấy đạo hàm hai tích phân cho thấy, và bị chặn, vì nó nằm trong $X$.

*$T_\xi$ là một ánh xạ co.* Với $\mathbf{z} \in X$, hai thành phần của $T_\xi(\mathbf{z})$ liên tục và bị chặn bởi $|\xi| + \frac{L}{\lambda} \lVert \mathbf{z} \rVert$ và $\frac{L}{\mu} \lVert \mathbf{z} \rVert$, nên $T_\xi$ biến $X$ vào $X$. Với $\mathbf{z}, \mathbf{w} \in X$,
$$ \Big| \int_0^t e^{-\lambda(t - s)} \big( g(\mathbf{z}(s)) - g(\mathbf{w}(s)) \big) ds \Big| \le L \lVert \mathbf{z} - \mathbf{w} \rVert \int_0^t e^{-\lambda(t - s)} ds \le \frac{L}{\lambda} \lVert \mathbf{z} - \mathbf{w} \rVert , $$
và tương tự các thành phần thứ hai sai khác nhau nhiều nhất $\frac{L}{\mu} \lVert \mathbf{z} - \mathbf{w} \rVert$. Vậy $\lVert T_\xi(\mathbf{z}) - T_\xi(\mathbf{w}) \rVert \le \frac14 \lVert \mathbf{z} - \mathbf{w} \rVert$. Theo @thm:cmap-banach, $T_\xi$ có đúng một điểm bất động $\mathbf{z}_\xi$. Vậy có đúng một nghiệm bị chặn với $x(0) = \xi$, và nó xuất phát tại $(\xi, \psi(\xi))$ với
$$ \psi(\xi) = -\int_0^\infty e^{-\mu s} h(\mathbf{z}_\xi(s)) \, ds . $$
Điều này chứng minh 1. Vì $T_0(\mathbf{0}) = \mathbf{0}$, ta có $\mathbf{z}_0 = \mathbf{0}$ và $\psi(0) = 0$.

*Đánh giá Lipschitz.* Các toán tử $T_\xi$ và $T_\eta$ chỉ khác nhau ở số hạng $e^{-\lambda t} \xi$, nên
$$ \lVert \mathbf{z}_\xi - \mathbf{z}_\eta \rVert \le \lVert T_\xi(\mathbf{z}_\xi) - T_\xi(\mathbf{z}_\eta) \rVert + \lVert T_\xi(\mathbf{z}_\eta) - T_\eta(\mathbf{z}_\eta) \rVert \le \tfrac14 \lVert \mathbf{z}_\xi - \mathbf{z}_\eta \rVert + |\xi - \eta| , $$
và $\lVert \mathbf{z}_\xi - \mathbf{z}_\eta \rVert \le \frac43 |\xi - \eta|$. Khi đó $|\psi(\xi) - \psi(\eta)| \le \frac{L}{\mu} \cdot \frac43 |\xi - \eta| \le \frac13 |\xi - \eta|$.

*Sự tắt dần.* Đặt $\alpha = \lambda / 2$, và cho $X_\alpha$ là không gian các ánh xạ liên tục $\mathbf{z}$ với $\lVert \mathbf{z} \rVert_\alpha = \sup_{t \ge 0} e^{\alpha t} |\mathbf{z}(t)| < \infty$, một chuẩn sup có trọng như trong @def:cmap-weighted-norm, nhưng với một trọng tăng. Nó đầy đủ vì cùng lý do như $X$, và $X_\alpha \subseteq X$. Với $\mathbf{z}, \mathbf{w} \in X_\alpha$,
$$ e^{\alpha t} \int_0^t e^{-\lambda(t - s)} L |\mathbf{z}(s) - \mathbf{w}(s)| \, ds \le L \lVert \mathbf{z} - \mathbf{w} \rVert_\alpha \int_0^t e^{-(\lambda - \alpha)(t - s)} ds \le \frac{2L}{\lambda} \lVert \mathbf{z} - \mathbf{w} \rVert_\alpha , $$
$$ e^{\alpha t} \int_t^\infty e^{-\mu(s - t)} L |\mathbf{z}(s) - \mathbf{w}(s)| \, ds \le L \lVert \mathbf{z} - \mathbf{w} \rVert_\alpha \int_t^\infty e^{-(\mu + \alpha)(s - t)} ds \le \frac{L}{\mu} \lVert \mathbf{z} - \mathbf{w} \rVert_\alpha , $$
và $e^{\alpha t} e^{-\lambda t} |\xi| \le |\xi|$. Vậy $T_\xi$ biến $X_\alpha$ vào chính nó và là một ánh xạ co trên đó với hằng số $\frac12$. Điểm bất động của nó trong $X_\alpha$ là một điểm bất động trong $X$, nên nó là $\mathbf{z}_\xi$. Từ $\lVert \mathbf{z}_\xi \rVert_\alpha \le |\xi| + \frac12 \lVert \mathbf{z}_\xi \rVert_\alpha$ ta có $\lVert \mathbf{z}_\xi \rVert_\alpha \le 2|\xi|$, đó là 2.

*Tính tiếp xúc.* Cho $\eta(r)$ là chuẩn lớn nhất của $Dh(\mathbf{w})$ với $|\mathbf{w}| \le r$. Khi đó $\eta(r) \to 0$ khi $r \to 0$, và $|h(\mathbf{w})| \le \eta(r) |\mathbf{w}|$ với $|\mathbf{w}| \le r$, theo bất đẳng thức giá trị trung bình. Theo 2, $|\mathbf{z}_\xi(s)| \le 2|\xi|$ với mọi $s \ge 0$, nên
$$ |\psi(\xi)| \le \int_0^\infty e^{-\mu s} \eta(2|\xi|) \, 2|\xi| \, ds = \frac{2 \eta(2|\xi|)}{\mu} |\xi| , $$
là $o(|\xi|)$. Đây là 3.
:::

Với khẳng định địa phương của @thm:lzn-stable-manifold tại một điểm yên ngựa phẳng, hãy viết hệ ở gần $\mathbf{p}$ trong các tọa độ của các vectơ riêng. Khi đó nó có dạng @eq:lzn-planar-saddle với $g$ và $h$ thuộc lớp $C^1$. Các đạo hàm của chúng triệt tiêu tại $\mathbf{0}$, nên hằng số Lipschitz của $g$ và $h$ trên một hình vuông nhỏ $|\mathbf{z}| \le r$ là nhỏ. Thay $g$ bằng $g \circ \boldsymbol{\pi}$ và $h$ bằng $h \circ \boldsymbol{\pi}$. Ở đây $\boldsymbol{\pi}$ là phép chiếu xuyên tâm lên hình vuông: $\boldsymbol{\pi}(\mathbf{z}) = \mathbf{z}$ với $|\mathbf{z}| \le r$ và $\boldsymbol{\pi}(\mathbf{z}) = r\mathbf{z}/|\mathbf{z}|$ trong trường hợp còn lại. Phép chiếu có hằng số Lipschitz $2$, nên với $r$ nhỏ hệ mới thỏa mãn các giả thiết của mệnh đề, và nó trùng với hệ cũ trên hình vuông. Một nghiệm nằm lại trong hình vuông mở với $t \ge 0$ là một nghiệm bị chặn của hệ mới, nên nó xuất phát trên đồ thị của $\psi$. Ngược lại, theo 2, một nghiệm xuất phát trên đồ thị với $|\xi| < r/2$ nằm lại trong hình vuông và dần tới $\mathbf{0}$.

## Đa tạp ổn định như các giới hạn

Ánh xạ co trong chứng minh có một hình ảnh. Bắt đầu với đường thẳng $E^s$, phỏng đoán đầu tiên cho $W^s$, và dịch chuyển nó ngược thời gian theo dòng. Một điểm tới được $E^s$ sau thời gian $t$ thì ở gần đa tạp ổn định, vì $E^s$ gần đa tạp đó ở gần $\mathbf{p}$ và dòng ngược thời gian kéo các điểm về phía $W^s$ và ra xa $W^u$. Vậy các đường cong $\varphi_{-t}(E^s)$ hội tụ tới $W^s$ ở gần $\mathbf{p}$ khi $t \to \infty$. Với @eq:lzn-quadratic-saddle, công thức nghiệm của @sec:lzn-hartman-grobman cho chúng một cách tường minh: các điểm có $\varphi_t(x, y)$ nằm trên trục $x$ là các điểm với
$$ y = -\frac{x^2}{3} \big( 1 - e^{-3t} \big) , $$
chúng dần tới parabol $y = -x^2/3$, như @fig:lzn-graph-transform cho thấy.

::: figure fig:lzn-graph-transform {fig=n4-lzn-graph-transform width=0.62}
Các đường cong $\Gamma_k = \varphi_{-kT}(E^s)$ của @eq:lzn-quadratic-saddle với $T = 0.3$ và $k = 0, \dots, 4$, bắt đầu với trục $x$ $\Gamma_0 = E^s$. Chúng tiến tới đa tạp ổn định $y = -x^2/3$ (màu nhấn).
:::

## Tính các đa tạp

Với đa tạp không ổn định, hình ảnh còn đơn giản hơn. Các điểm trên $E^u$ gần $\mathbf{p}$ thì ở gần $W^u$, và dòng xuôi thời gian kéo các điểm về phía $W^u$. Vậy nghiệm xuất phát tại $\mathbf{p} + \varepsilon \mathbf{v}$, với một vectơ riêng đơn vị $\mathbf{v}$ của trị riêng dương và một $\varepsilon$ nhỏ, chạy gần một nhánh của $W^u$. Sai số của nó vào khoảng $\varepsilon^2$ lúc xuất phát, do tính tiếp xúc, và không tăng, vì các nghiệm ở gần tiến về $W^u$. Đa tạp ổn định là đa tạp không ổn định của hệ đảo ngược $\mathbf{x}' = -\mathbf{f}(\mathbf{x})$, nên cùng phương pháp đó theo thời gian ngược cho ta đa tạp ổn định.

::: algorithm alg:lzn-unstable-manifold (Các nhánh của các đa tạp của một điểm yên ngựa phẳng)
1. đầu vào: trường $\mathbf{f}$, điểm yên ngựa $\mathbf{p}$, một $\varepsilon > 0$ nhỏ, một bước $h$, một số bước $n$ và một bán kính $r$
2. tính ma trận Jacobi $A$ của $\mathbf{f}$ tại $\mathbf{p}$ bằng sai phân trung tâm, và dừng với một thất bại nếu không có $\det A < 0$
3. tính các trị riêng $\lambda_s < 0 < \lambda_u$ của $A$ và các vectơ riêng đơn vị $\mathbf{v}_s$ và $\mathbf{v}_u$
4. với mỗi $\mathbf{v} = \pm \mathbf{v}_u$, với $\sigma = 1$, và $\mathbf{v} = \pm \mathbf{v}_s$, với $\sigma = -1$:
5. $\quad$ đặt $\mathbf{z}_0 = \mathbf{p} + \varepsilon \mathbf{v}$
6. $\quad$ với $i = 0, \dots, n - 1$: tính $\mathbf{z}_{i+1}$ bằng một bước của @alg:foe-rk4 với bước $h$ cho trường $\sigma \mathbf{f}$, và dừng nhánh khi $|\mathbf{z}_{i+1} - \mathbf{p}| > r$
7. $\quad$ trả về các điểm $\mathbf{z}_0, \mathbf{z}_1, \dots$ như một nhánh
:::

Gói Go `manifold` của tập này có phương pháp dưới dạng hàm `Manifolds`, hàm này gọi `Jacobian` và `Saddle` cho các bước 2 và 3 và `Branch` cho mỗi nhánh. Các bước 5 tới 7 là các dòng sau của `Branch`, với bước Runge-Kutta `rk.RK4` của Chương 1.

```go file=examples/N4/manifold/manifold.go region=unstable-manifold
s := 1.0
if backward {
    s = -1
}
field := func(_ float64, z []float64) []float64 {
    u, w := f(z[0], z[1])
    return []float64{s * u, s * w}
}
z := []float64{p[0] + eps*v[0], p[1] + eps*v[1]}
pts := [][2]float64{{z[0], z[1]}}
for i := 0; i < n; i++ {
    z = rk.RK4(field, 0, z, h)
    pts = append(pts, [2]float64{z[0], z[1]})
    if math.Hypot(z[0]-p[0], z[1]-p[1]) > r {
        break
    }
}
return pts
```

Các kiểm thử của gói kiểm tra phương pháp trên hai hệ mà câu trả lời đã biết. Với @eq:lzn-quadratic-saddle, các nhánh không ổn định được tính nằm trên trục $y$ và các nhánh ổn định nằm trên parabol $y = -x^2/3$, với sai số trong phạm vi $10^{-8}$. Với $x' = y$, $y' = x - x^3$, hàm $H = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$ không đổi dọc theo các nghiệm, và nhánh không ổn định bên phải của điểm yên ngựa $\mathbf{0}$ là đường cong $H = 0$. Nó đi ra tới $x = \sqrt 2$ và quay trở lại điểm yên ngựa. Các kiểm thử xác nhận $H = 0$ dọc theo nhánh trong phạm vi $10^{-9}$, giá trị $x$ lớn nhất trong phạm vi $10^{-4}$, và sự quay trở lại trong phạm vi $10^{-3}$. Một quỹ đạo như vậy, rời một điểm yên ngựa rồi quay trở lại nó, là một quỹ đạo homoclinic. Nó bị phá vỡ dưới các thay đổi nhỏ của hệ, và ví dụ tiếp theo cho thấy bằng cách nào.

Với một chút tắt dần, nó thực sự bị phá vỡ. @fig:lzn-stable-manifold cho thấy các đa tạp của điểm yên ngựa của phương trình Duffing tắt dần
$$ x' = y , \qquad y' = x - x^3 - \tfrac14 y . $$ {#eq:lzn-duffing}
Bây giờ $H' = -\frac14 y^2 \le 0$. Hai nhánh của đa tạp không ổn định xoắn ốc vào các điểm hút $(\pm 1, 0)$. Hai nhánh của đa tạp ổn định đi vào từ xa và cuộn giữa chúng. Chúng chia mặt phẳng thành hai miền hút của các điểm hút, hai miền này cuộn quanh nhau.

::: figure fig:lzn-stable-manifold {fig=n4-lzn-stable-manifold width=0.7}
Phương trình Duffing tắt dần @eq:lzn-duffing trong hộp $[-2, 2] \times [-1.5, 1.5]$, được tính bằng @alg:lzn-unstable-manifold. Đa tạp ổn định (nét liền màu nhấn) và đa tạp không ổn định (nét đứt màu nhấn) của điểm yên ngựa $\mathbf{0}$ tiếp xúc với các đường thẳng vectơ riêng (nét đứt màu nhạt) tại đó. Các nhánh không ổn định xoắn ốc vào các điểm hút $(\pm 1, 0)$. Các quỹ đạo màu đen xuất phát từ các cạnh của hộp kết thúc tại điểm hút này hoặc điểm hút kia, ở hai phía của đa tạp ổn định.
:::

Trong ví dụ cạnh tranh, đa tạp ổn định của điểm yên ngựa $(1, 1)$ là đường cong trong @fig:lzn-competition tách các quỹ đạo kết thúc tại $(3, 0)$ khỏi các quỹ đạo kết thúc tại $(0, 2)$. Đa tạp không ổn định của nó gồm hai quỹ đạo, mỗi quỹ đạo đi tới một điểm nút.

::: check chk:lzn-stable-manifold
1. Tập ổn định và tập không ổn định của gốc tọa độ với $x' = -x$, $y' = -2y$ là gì?
2. Với $x' = -x$, $y' = y + x^2$, những nghiệm nào bị chặn với $t \ge 0$?
3. Trong @alg:lzn-unstable-manifold, vì sao các nhánh ổn định dùng trường $-\mathbf{f}$?
:::
