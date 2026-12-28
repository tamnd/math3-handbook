---
title: Dòng
source: content/G4-manifolds/05-vector-fields-flows/03-vff-flows.md
source_hash: "09fc1a4a"
translator: agent
reviewed_by: ""
---

Mỗi điểm $p$ có đường cong tích phân cực đại $\gamma_p$ của nó. Bây giờ ta cho cả điểm xuất phát thay đổi. Đi theo tất cả các đường cong trong cùng một khoảng thời gian $t$ sẽ dời mọi điểm của $M$ cùng một lúc, như phép quay của quả địa cầu dời mọi điểm của nó.

::: definition def:vff-flow (Dòng)
Cho $X$ là một trường vectơ trơn trên $M$, với các đường cong tích phân cực đại $\gamma_p \colon J_p \to M$. **Miền của dòng** của $X$ là tập
$$ \mathcal{D} = \{ (t, p) \in \mathbb{R} \times M : t \in J_p \} , $$
và **dòng cực đại** của $X$ là ánh xạ $\theta \colon \mathcal{D} \to M$, $\theta(t, p) = \gamma_p(t)$. Ta gọi nó là **dòng của trường vectơ**, và viết $\theta_t(p) = \theta(t, p)$. Với mỗi $t$, ánh xạ $\theta_t$ xác định trên tập $M_t = \{ p \in M : (t, p) \in \mathcal{D} \}$.
:::

::: lean def:vff-flow
:::

Đường cong $t \mapsto \theta_t(p)$ là $\gamma_p$, và $\theta_0 = \mathrm{id}_M$. Hai ví dụ trong @fig:vff-flow-domain cho thấy hình dạng của $\mathcal{D}$. Với trường $\partial/\partial x$ trên khoảng $M = (0, 1)$, đường cong đi qua $x$ là $t \mapsto x + t$ chừng nào nó còn nằm trong $(0, 1)$. Vậy $J_x = (-x, 1 - x)$, và $\mathcal{D}$ là dải xiên $-x < t < 1 - x$. Với $x^2 \, \partial/\partial x$ trên $\mathbb{R}$, @eq:vff-escape cho $\theta_t(x) = x/(1 - tx)$ trên miền $tx < 1$.

::: figure fig:vff-flow-domain {fig=g4-vff-flow-domain width=1.0}
Hai miền của dòng $\mathcal{D}$ trong mặt phẳng $(t, x)$. (a) Trường $\partial/\partial x$ trên $(0, 1)$: dải $-x < t < 1 - x$. (b) Trường $x^2 \, \partial/\partial x$ trên $\mathbb{R}$: miền $tx < 1$ nằm giữa hai nhánh của hyperbol $tx = 1$. Trong mỗi hình, đoạn nằm ngang là miền xác định $J_x$ của một đường cong tích phân cực đại.
:::

Trong cả hai ví dụ, $\mathcal{D}$ mở và chứa đường thẳng $t = 0$. Dòng tuân theo một luật nhóm, trong phạm vi nó xác định.

::: lemma lem:vff-group-law (Luật nhóm)
Cho $p \in M$ và $s \in J_p$, và cho $q = \theta_s(p)$. Khi đó $J_q = J_p - s = \{ t - s : t \in J_p \}$, và $\theta_t(q) = \theta_{s + t}(p)$ với $t \in J_q$.
:::

::: proof
Đường cong $\gamma(t) = \gamma_p(s + t)$, với $t \in J_p - s$, xuất phát tại $q$, và vận tốc của nó là $\gamma_p'(s + t) = X_{\gamma(t)}$. Vậy nó là một đường cong tích phân xuất phát tại $q$. Theo @thm:vff-integral-curves, $J_p - s \subseteq J_q$ và $\gamma = \gamma_q$ trên $J_p - s$. Tương tự, đường cong $t \mapsto \gamma_q(t - s)$ là một đường cong tích phân xuất phát tại $p$, vì $\gamma_q(-s) = p$ theo phần đầu. Vậy $J_q + s \subseteq J_p$, và hai khoảng bằng nhau.
:::

::: lean lem:vff-group-law
:::

## Sự phụ thuộc trơn vào giá trị ban đầu

Dòng trơn theo $p$ cũng như theo $t$. Điều này cần sự phụ thuộc trơn của nghiệm vào giá trị ban đầu của nó. N3 chứng minh sự phụ thuộc liên tục (@thm:cmap-dependence). Sự phụ thuộc trơn là một định lý của N4 (@cor:dep-ck), mà ta phát biểu ở đây không chứng minh; [@lee2013, Appendix D] cũng chứng minh nó.

::: lemma lem:vff-smooth-dependence (Sự phụ thuộc trơn vào giá trị ban đầu) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $F \colon W \to \mathbb{R}^n$ trơn trên một tập mở $W \subseteq \mathbb{R}^n$, và cho $\mathbf{x}_0 \in W$. Có một $\varepsilon > 0$, một tập mở $V \ni \mathbf{x}_0$ trong $W$ và một ánh xạ trơn $\Phi \colon (-\varepsilon, \varepsilon) \times V \to W$ sao cho với mỗi $\mathbf{x} \in V$, đường cong $t \mapsto \Phi(t, \mathbf{x})$ là nghiệm của $\mathbf{y}' = F(\mathbf{y})$, $\mathbf{y}(0) = \mathbf{x}$.
:::

Tính liên tục của $\Phi$ đã suy ra từ @thm:cmap-dependence, áp dụng với cùng một trường trong cả hai bài toán: hai nghiệm của bài toán đã cắt của @lem:vff-cutoff với các điểm xuất phát $\mathbf{x}$ và $\mathbf{z}$ thỏa $|\Phi(t, \mathbf{x}) - \Phi(t, \mathbf{z})| \le |\mathbf{x} - \mathbf{z}| \, e^{L|t|}$. Đạo hàm $D_{\mathbf{x}} \Phi$ là nghiệm của phương trình tuyến tính hóa $\mathbf{Y}' = DF(\Phi) \, \mathbf{Y}$, và chứng minh trong N4 cho thấy các thương sai phân hội tụ về nó.

## Định lý cơ bản về dòng

::: theorem thm:vff-fundamental-flows (Định lý cơ bản về dòng) {lean="none: thư viện này có miền của dòng, dòng cực đại và luật nhóm (def:vff-flow, lem:vff-group-law), nhưng chưa có chứng minh rằng miền của dòng là tập mở, việc này cần thêm khoảng 300 đến 500 dòng làm việc với các bản đồ, và cũng chưa có sự phụ thuộc trơn vào giá trị ban đầu, điều mà Mathlib chưa có"}
Cho $X$ là một trường vectơ trơn trên $M$, với miền của dòng $\mathcal{D}$ và dòng cực đại $\theta$.

1. $\mathcal{D}$ mở trong $\mathbb{R} \times M$ và chứa $\{0\} \times M$, và $\theta \colon \mathcal{D} \to M$ trơn.
2. Với mỗi $t$, tập $M_t$ mở, và $\theta_t$ là một vi phôi từ $M_t$ lên $M_{-t}$ với ánh xạ ngược $\theta_{-t}$.
3. Nếu $p \in M_s$ và $\theta_s(p) \in M_t$, thì $p \in M_{s + t}$ và $\theta_t(\theta_s(p)) = \theta_{s + t}(p)$.
4. Với $p \in M_t$, $d(\theta_t)_p(X_p) = X_{\theta_t(p)}$.
:::

::: proof
Mục 3 là @lem:vff-group-law. Ta chứng minh mục 1 trước.

*Một dòng địa phương.* Cho $q \in M$. Áp dụng @lem:vff-smooth-dependence trong một bản đồ $(U, \varphi)$ tại $q$ cho các thành phần $\hat{X}$. Bổ đề cho một $\varepsilon > 0$, một tập mở $U_0 \ni q$ và một ánh xạ trơn $\Phi$ trên $(-\varepsilon, \varepsilon) \times \varphi(U_0)$. Với $p \in U_0$, đường cong $t \mapsto \varphi^{-1}(\Phi(t, \varphi(p)))$ là một đường cong tích phân xuất phát tại $p$. Theo @thm:vff-integral-curves, nó là một thu hẹp của $\gamma_p$. Vậy $(-\varepsilon, \varepsilon) \times U_0 \subseteq \mathcal{D}$, và $\theta$ trơn ở đó.

*Toàn bộ $\mathcal{D}$.* Cho $\mathcal{W}$ là tập các $(t, p) \in \mathcal{D}$ có một lân cận $I \times U$ nằm trong $\mathcal{D}$ mà trên đó $\theta$ trơn. Ở đây $I$ là một khoảng mở chứa $0$ và $t$, còn $U$ là tập mở. Khi đó $\mathcal{W}$ mở và $\theta$ trơn trên $\mathcal{W}$. Ta chứng minh $\mathcal{W} = \mathcal{D}$. Giả sử $(t_0, p_0) \in \mathcal{D} \setminus \mathcal{W}$, chẳng hạn với $t_0 > 0$; trường hợp $t_0 < 0$ tương tự. Cho $\tau$ là infimum của các $t \ge 0$ với $(t, p_0) \notin \mathcal{W}$. Dòng địa phương tại $p_0$ cho $\tau > 0$, và $\tau \le t_0$, nên $\tau \in J_{p_0}$. Cho $q_0 = \theta_\tau(p_0)$, và lấy $\varepsilon$ và $U_0$ của dòng địa phương tại $q_0$. Theo tính liên tục của $\gamma_{p_0}$, có một $t_1 \in (\tau - \varepsilon, \tau)$ với $\theta_{t_1}(p_0) \in U_0$. Vì $t_1 < \tau$, điểm $(t_1, p_0)$ nằm trong $\mathcal{W}$, với một lân cận $I \times U_1$ mà trên đó $\theta$ trơn. Thu nhỏ $U_1$ sao cho $\theta_{t_1}(U_1) \subseteq U_0$. Với $p \in U_1$ và $|t - t_1| < \varepsilon$, mục 3 cho
$$ \theta(t, p) = \theta\big( t - t_1, \theta(t_1, p) \big) , $$
và vế phải trơn theo $(t, p)$ vì là hợp thành của các ánh xạ trơn. Vậy $\theta$ trơn trên $(I \cup (t_1 - \varepsilon, t_1 + \varepsilon)) \times U_1$, tập này chứa $[0, t_1 + \varepsilon) \times \{p_0\}$. Khi đó $(t, p_0) \in \mathcal{W}$ với $0 \le t < t_1 + \varepsilon$, và $t_1 + \varepsilon > \tau$. Điều này mâu thuẫn với cách chọn $\tau$.

Mục 2. $M_t$ mở, vì $\mathcal{D}$ mở. Cho $p \in M_t$. Theo @lem:vff-group-law với $s = t$, miền xác định của đường cong đi qua $\theta_t(p)$ là $J_p - t$, chứa $-t$. Vậy $\theta_t(p) \in M_{-t}$ và $\theta_{-t}(\theta_t(p)) = \theta_0(p) = p$. Tương tự, $\theta_t \circ \theta_{-t}$ là ánh xạ đồng nhất của $M_{-t}$. Cả hai ánh xạ đều trơn theo mục 1.

Mục 4. Với $|s|$ nhỏ, mục 3 cho $\theta_t(\gamma_p(s)) = \gamma_p(s + t)$. Đạo hàm tại $s = 0$, theo quy tắc dây chuyền @thm:tgt-chain-rule, là $d(\theta_t)_p(\gamma_p'(0)) = \gamma_p'(t)$, và đó chính là khẳng định.
:::

Chứng minh cho thấy thông tin địa phương lan dọc theo một đường cong như thế nào: gần mỗi điểm của $\gamma_{p_0}$, dòng trơn trong một khoảng thời gian ngắn, và luật nhóm nối các mảnh ngắn này thành toàn bộ đường cong.

::: example ex:vff-sphere-flow (Dòng của trường quay)
Theo @ex:vff-latitude, dòng của trường quay $Z = (-y, x, 0)$ của $S^2$ là
$$ \theta_t(x, y, z) = (x\cos t - y\sin t, \ x\sin t + y\cos t, \ z) = R_t \, p , $$
trong đó $R_t \in SO(3)$ là phép quay một góc $t$ quanh trục $z$. Ở đây $\mathcal{D} = \mathbb{R} \times S^2$, và luật nhóm là $R_s R_t = R_{s + t}$. Hình (b) của @fig:vff-sphere-rotation cho thấy $\theta_{\pi/3}$ trên một hình vuông nhỏ. Mục 4 nói rằng $R_t$ biến trường thành chính nó: $R_t Z(p) = Z(R_t p)$, và bạn có thể kiểm tra điều này từ công thức.
:::

## Tính một dòng

Hầu hết các dòng không có công thức. Để vẽ chúng, ta tích phân số @eq:vff-ode. Phương pháp Runge-Kutta cổ điển dùng bốn giá trị của trường cho mỗi bước, và sai số của nó trên một khoảng thời gian cố định có cấp $h^4$ theo bước $h$.

::: algorithm alg:vff-flow (Một dòng bằng phương pháp Runge-Kutta)
Đầu vào: một trường trơn $X$ trên một tập mở của $\mathbb{R}^n$, hoặc trên một đa tạp trong $\mathbb{R}^n$ cho bởi một trường của $\mathbb{R}^n$; một điểm $\mathbf{x}$; một thời gian $t$; số bước $m$.

1. Đặt $h = t/m$ và $\mathbf{y} = \mathbf{x}$.
2. Lặp lại $m$ lần: tính $\mathbf{k}_1 = X(\mathbf{y})$, $\mathbf{k}_2 = X(\mathbf{y} + \frac{h}{2}\mathbf{k}_1)$, $\mathbf{k}_3 = X(\mathbf{y} + \frac{h}{2}\mathbf{k}_2)$ và $\mathbf{k}_4 = X(\mathbf{y} + h\mathbf{k}_3)$, và thay $\mathbf{y}$ bởi $\mathbf{y} + \frac{h}{6}(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4)$.

Đầu ra: một xấp xỉ của $\theta_t(\mathbf{x})$, với sai số cấp $h^4$.
:::

```go file=examples/G4/flow/flow.go region=flow
// Field is a vector field on an open set of R^n, or on a manifold in R^n: it gives the vector X(x) at the point x.
type Field func(x []float64) []float64

// axpy returns x + a*v.
func axpy(x []float64, a float64, v []float64) []float64 {
    out := make([]float64, len(x))
    for i := range x {
        out[i] = x[i] + a*v[i]
    }
    return out
}

// Step returns one step of the classical Runge-Kutta method of order 4 for x' = X(x), from x with the step h.
func Step(X Field, x []float64, h float64) []float64 {
    k1 := X(x)
    k2 := X(axpy(x, h/2, k1))
    k3 := X(axpy(x, h/2, k2))
    k4 := X(axpy(x, h, k3))
    out := make([]float64, len(x))
    for i := range x {
        out[i] = x[i] + h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6
    }
    return out
}

// Flow returns theta_t(x), the point at the time t on the integral curve of X that starts at x, by n steps of
// Step. A negative t runs the curve backwards.
func Flow(X Field, x []float64, t float64, n int) []float64 {
    h := t / float64(n)
    y := append([]float64(nil), x...)
    for k := 0; k < n; k++ {
        y = Step(X, y, h)
    }
    return y
}
```

Gói này cũng chứa các trường của chương này.

```go file=examples/G4/flow/flow.go region=fields
// Rotation returns the field x -> a x x on R^3, the velocity of the rotation about the axis a. It is tangent to
// every sphere about 0. Rotation([]float64{0, 0, 1}) is (-y, x, 0).
func Rotation(a []float64) Field {
    return func(x []float64) []float64 {
        return []float64{a[1]*x[2] - a[2]*x[1], a[2]*x[0] - a[0]*x[2], a[0]*x[1] - a[1]*x[0]}
    }
}

// Hopf is the field (-x2, x1, -x4, x3) on R^4, which is tangent to S^3 and has no zero there: it is
// multiplication by i on C^2.
func Hopf(x []float64) []float64 {
    return []float64{-x[1], x[0], -x[3], x[2]}
}

// Torus returns the field d/dtheta + alpha d/dphi on the torus of revolution with the radii a > b, as a field on
// R^3: at the point with the angles (theta, phi) it is the derivative of the parametrization along (1, alpha).
func Torus(a, b, alpha float64) Field {
    return func(x []float64) []float64 {
        theta := math.Atan2(x[1], x[0])
        r := math.Hypot(x[0], x[1])
        phi := math.Atan2(x[2], r-a)
        st, ct, sp, cp := math.Sin(theta), math.Cos(theta), math.Sin(phi), math.Cos(phi)
        R := a + b*cp
        return []float64{-R*st - alpha*b*sp*ct, R*ct - alpha*b*sp*st, alpha * b * cp}
    }
}

// TorusPoint is the point of the torus of revolution with the radii a > b at the angles theta and phi.
func TorusPoint(a, b, theta, phi float64) []float64 {
    R := a + b*math.Cos(phi)
    return []float64{R * math.Cos(theta), R * math.Sin(theta), b * math.Sin(phi)}
}
```

Các phép thử kiểm tra phương pháp với các dòng mà ta đã biết. Với trường quay và $p = (0.6, 0, 0.8)$, dòng tại $t = 1.3$ với $200$ bước khớp với $R_{1.3}\,p$ tới $10^{-10}$, và điểm nằm trên $S^2$ với sai số $10^{-12}$. Hai dòng với các thời gian $0.7$ và $0.6$ cho dòng với thời gian $1.3$ tới $10^{-10}$, đúng như luật nhóm nói. Trên mặt xuyến với các bán kính $2$ và $0.75$, dòng của $\partial/\partial u + \sqrt{2} \, \partial/\partial v$ trong thời gian $2$ với $400$ bước đến điểm có các góc $(u_0 + 2, v_0 + 2\sqrt{2})$ với sai số $10^{-8}$. Trên $S^3$, đường cong của trường Hopf đi qua $(\frac12, \frac12, \frac12, \frac12)$ khép lại sau thời gian $2\pi$, với sai số $10^{-9}$ khi dùng $1000$ bước.

Phương pháp không biết gì về đa tạp. Một trường của $\mathbb{R}^3$ tiếp xúc với $S^2$ có các đường cong chính xác nằm trên $S^2$, nhưng mỗi bước của phương pháp đưa điểm rời khỏi mặt cầu một lượng rất nhỏ. Qua thời gian dài, sai số này tăng lên, và khi đó các chương trình chiếu các điểm trở lại đa tạp hoặc tích phân trong các bản đồ.

::: check chk:vff-flows
1. Tìm miền của dòng của $\partial/\partial x$ trên $M = \mathbb{R} \setminus \{0\}$.
2. Tìm dòng của $x \, \partial/\partial x + 2y \, \partial/\partial y$ trên $\mathbb{R}^2$, và kiểm tra luật nhóm.
3. Với $Z$ và $R_t$ của @ex:vff-sphere-flow, kiểm tra $R_t Z(p) = Z(R_t p)$.
:::
