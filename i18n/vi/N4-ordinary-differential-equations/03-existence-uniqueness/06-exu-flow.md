---
title: Dòng
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/06-exu-flow.md
source_hash: "193d4130"
translator: agent
reviewed_by: ""
---

N2 gọi một đường cong có vận tốc là một trường vectơ cho trước là một đường dòng (@def:flow-line). Với một trường không phụ thuộc thời gian, các định lý của chương này nói rằng mỗi điểm nằm trên đúng một đường dòng cực đại. Dịch chuyển mọi điểm dọc theo đường dòng của nó trong cùng một khoảng thời gian cho một ánh xạ từ không gian vào chính nó. Mục này nghiên cứu các ánh xạ đó.

## Hệ ôtônôm

Cho $W \subseteq \mathbb{R}^n$ mở, và cho $\mathbf{f} \colon W \to \mathbb{R}^n$ Lipschitz địa phương. Hệ
$$ \mathbf{x}' = \mathbf{f}(\mathbf{x}) $$ {#eq:exu-autonomous}
là ôtônôm, như trong Chương 1: vế phải không phụ thuộc vào $t$. Đây là một hệ trên $U = \mathbb{R} \times W$, và vế phải Lipschitz địa phương ở đó. Như với một phương trình, một phép tịnh tiến thời gian biến nghiệm thành nghiệm: nếu $\mathbf{x}$ giải @eq:exu-autonomous trên $J$ thì $t \mapsto \mathbf{x}(t + s)$ giải nó trên $J - s$. Một phép tịnh tiến của một nghiệm cực đại là cực đại. Vậy nghiệm cực đại với $\mathbf{x}(t_0) = \boldsymbol{\xi}$ là phép tịnh tiến theo $t_0$ của nghiệm với $\mathbf{x}(0) = \boldsymbol{\xi}$, và chỉ cần bắt đầu tại thời điểm $0$.

::: definition def:exu-flow (Dòng)
Với $\boldsymbol{\xi} \in W$, gọi $J(\boldsymbol{\xi})$ là khoảng cực đại của nghiệm của @eq:exu-autonomous với $\mathbf{x}(0) = \boldsymbol{\xi}$, và gọi $\varphi_t(\boldsymbol{\xi})$ là giá trị của nghiệm này tại thời điểm $t \in J(\boldsymbol{\xi})$. Ánh xạ $(t, \boldsymbol{\xi}) \mapsto \varphi_t(\boldsymbol{\xi})$, trên tập $\Omega$ các cặp với $\boldsymbol{\xi} \in W$ và $t \in J(\boldsymbol{\xi})$, là **dòng** của @eq:exu-autonomous. Ánh xạ $\varphi_t$ là ánh xạ thời gian $t$.
:::

::: lean def:exu-flow
:::

Vậy $t \mapsto \varphi_t(\boldsymbol{\xi})$ là nghiệm cực đại đi qua $\boldsymbol{\xi}$, và $\boldsymbol{\xi} \mapsto \varphi_t(\boldsymbol{\xi})$ dịch chuyển mọi điểm trong khoảng thời gian $t$. Ánh xạ thời gian $t$ xác định trên các điểm $\boldsymbol{\xi}$ với $t \in J(\boldsymbol{\xi})$. Khi mọi nghiệm tồn tại với mọi thời gian thì $\Omega = \mathbb{R} \times W$, và mỗi $\varphi_t$ xác định trên toàn bộ $W$.

::: example ex:exu-flow-quadratic (Dòng của $x' = x^2$)
Với $x' = x^2$ trên $W = \mathbb{R}$, @ex:exu-quadratic-maximal cho
$$ \varphi_t(\xi) = \frac{\xi}{1 - t\xi} , \qquad J(\xi) = \begin{cases} (-\infty, 1/\xi) & \xi > 0 , \\ \mathbb{R} & \xi = 0 , \\ (1/\xi, \infty) & \xi < 0 . \end{cases} $$
Với $t > 0$, ánh xạ thời gian $t$ xác định trên $(-\infty, 1/t)$, và nó ánh xạ khoảng này lên $(-1/t, \infty)$. Một phép tính trực tiếp cho $\varphi_s(\varphi_t(\xi)) = \xi/(1 - (s + t)\xi) = \varphi_{s + t}(\xi)$ ở mọi nơi hai vế xác định.
:::

## Tính chất nhóm

::: theorem thm:exu-flow (Tính chất dòng)
Cho $\mathbf{f} \colon W \to \mathbb{R}^n$ Lipschitz địa phương, với dòng $\varphi$. Khi đó:

1. $\varphi_0(\boldsymbol{\xi}) = \boldsymbol{\xi}$ với mọi $\boldsymbol{\xi} \in W$.
2. Cho $\boldsymbol{\xi} \in W$ và $s \in J(\boldsymbol{\xi})$. Khi đó $J(\varphi_s(\boldsymbol{\xi})) = J(\boldsymbol{\xi}) - s$, và
$$ \varphi_t(\varphi_s(\boldsymbol{\xi})) = \varphi_{t + s}(\boldsymbol{\xi}) \qquad \text{với mọi } t \in J(\boldsymbol{\xi}) - s . $$ {#eq:exu-group}
3. Nếu $J(\boldsymbol{\xi}) = \mathbb{R}$ với mọi $\boldsymbol{\xi} \in W$ thì mỗi $\varphi_t$ là một song ánh từ $W$ lên chính nó, với nghịch đảo $\varphi_{-t}$.
:::

::: proof
Phần 1 là điều kiện ban đầu. Với phần 2, đặt $\boldsymbol{\eta} = \varphi_s(\boldsymbol{\xi})$. Ánh xạ $\mathbf{y}(t) = \varphi_{t + s}(\boldsymbol{\xi})$ là một phép tịnh tiến của nghiệm cực đại đi qua $\boldsymbol{\xi}$, nên nó là một nghiệm cực đại, trên $J(\boldsymbol{\xi}) - s$. Giá trị của nó tại $t = 0$ là $\boldsymbol{\eta}$. Theo @thm:exu-maximal chỉ có một nghiệm cực đại với $\mathbf{x}(0) = \boldsymbol{\eta}$, nên $\mathbf{y}$ chính là nghiệm đó. Vậy khoảng $J(\boldsymbol{\xi}) - s$ của nó là $J(\boldsymbol{\eta})$, và $\varphi_t(\boldsymbol{\eta}) = \mathbf{y}(t) = \varphi_{t + s}(\boldsymbol{\xi})$.

Với phần 3, phần 2 với $t = -s$ cho $\varphi_{-s}(\varphi_s(\boldsymbol{\xi})) = \varphi_0(\boldsymbol{\xi}) = \boldsymbol{\xi}$ với mọi $s$ và $\boldsymbol{\xi}$. Thay $s$ bởi $-s$ ta cũng có $\varphi_s(\varphi_{-s}(\boldsymbol{\xi})) = \boldsymbol{\xi}$. Vậy $\varphi_s$ và $\varphi_{-s}$ là hai ánh xạ ngược nhau của $W$.
:::

Khi mọi nghiệm tồn tại với mọi thời gian, các ánh xạ $\varphi_t$ tạo thành một nhóm với phép hợp thành, và $t \mapsto \varphi_t$ biến tổng các thời gian thành hợp thành các ánh xạ. Với hệ tuyến tính $\mathbf{x}' = A\mathbf{x}$ của Chương 2, dòng là $\varphi_t(\boldsymbol{\xi}) = e^{tA}\boldsymbol{\xi}$, và @eq:exu-group là quy tắc $e^{(t + s)A} = e^{tA}e^{sA}$ của @eq:lsys-group.

Dòng của trường đảo ngược là dòng đi ngược thời gian. Nếu $\mathbf{x}$ giải $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ thì $\mathbf{y}(t) = \mathbf{x}(-t)$ giải $\mathbf{y}' = -\mathbf{f}(\mathbf{y})$. Vậy dòng $\psi$ của $-\mathbf{f}$ là $\psi_t = \varphi_{-t}$, trên các khoảng phản xạ. Một khẳng định về $t \to \omega_+$ cho trường $-\mathbf{f}$ là một khẳng định về $t \to \omega_-$ cho $\mathbf{f}$, và ta thường chỉ chứng minh một trong hai.

Chương 4 chứng minh rằng tập $\Omega$ mở và $\varphi$ liên tục trên nó, và thuộc lớp $C^1$ khi $\mathbf{f}$ thuộc lớp đó. Với một trường có hằng số Lipschitz toàn cục $L$, tính liên tục suy ra từ @thm:cmap-dependence: hai nghiệm bắt đầu tại $\boldsymbol{\xi}$ và $\boldsymbol{\eta}$ thỏa $\lVert \varphi_t(\boldsymbol{\xi}) - \varphi_t(\boldsymbol{\eta}) \rVert \le e^{L|t|} \lVert \boldsymbol{\xi} - \boldsymbol{\eta} \rVert$. @fig:exu-flow-map cho thấy một ánh xạ thời gian $t$ của con lắc: nó dịch chuyển một đĩa các trạng thái ban đầu và làm biến dạng đĩa, nhưng giữ nguyên diện tích.

::: figure fig:exu-flow-map {fig=n4-exu-flow-map width=0.85}
Dòng của con lắc $x_1' = x_2$, $x_2' = -\sin x_1$ mang đĩa bán kính $0.3$ quanh $(0, 1.5)$ (xám) tới các ảnh của nó tại các thời điểm $1$, $2$ và $3$ (xanh dương, cam, xanh lá). Các đường mảnh là quỹ đạo của tâm và của hai điểm trên biên. Các điểm gần đường phân lưu đi qua $(\pm\pi, 0)$ chuyển động chậm hơn các điểm khác, nên đĩa bị kéo dài dọc theo các quỹ đạo. Bốn miền có cùng diện tích, như Chương 4 chứng minh bằng công thức Liouville.
:::

Hình được tính bằng thuật toán sau, thuật toán mà các chương sau dùng cho chân dung pha của chúng. Nó áp dụng ánh xạ thời gian $t$ cho một lưới các điểm ban đầu, hoặc cho các điểm của một đường cong, bằng phương pháp Runge-Kutta cổ điển (@alg:foe-rk4).

::: algorithm alg:exu-flow-grid (Ánh xạ thời gian $t$ trên một lưới)
1. cho một trường phẳng $\mathbf{f}$, một thời gian $t$, một số bước $n$, một bán kính $R$, và các điểm lưới $\mathbf{p}_{ij} = (x_0 + i\,\Delta x, \, y_0 + j\,\Delta y)$
2. đặt $h = t/n$
3. với mỗi điểm lưới $\mathbf{p}_{ij}$
4. | đặt $\mathbf{q} = \mathbf{p}_{ij}$
5. | lặp lại $n$ lần: thay $\mathbf{q}$ bởi một bước của @alg:foe-rk4 với cỡ bước $h$ cho $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, và dừng với kết quả “thoát” nếu $\lVert \mathbf{q} \rVert > R$
6. | ghi lại $\mathbf{q}$ làm xấp xỉ của $\varphi_t(\mathbf{p}_{ij})$
7. trả về các điểm đã ghi
:::

Một $t$ âm cho một bước âm và dòng đi ngược. Phép kiểm tra ở bước 5 là cần thiết vì $\varphi_t(\mathbf{p})$ có thể không tồn tại: theo @cor:exu-blowup-strip, chuẩn của một nghiệm với $\omega_+ < t$ tăng không bị chặn, và bán kính $R$ bắt được điều đó. Phép kiểm tra không thể chứng minh một sự bùng nổ, và một nghiệm chỉ đơn giản là lớn cũng bị báo là thoát.

```go file=examples/N4/flow/flow.go region=map
h := t / float64(n)
q = append([]float64(nil), p...)
for k := 0; k < n; k++ {
    q = rk.RK4(f, float64(k)*h, q, h)
    if norm(q) > r || math.IsNaN(norm(q)) {
        return q, false
    }
}
return q, true
```

Các bài kiểm thử của chương trình kiểm tra phép quay $x' = -y$, $y' = x$, có ánh xạ thời gian $t$ là phép quay một góc $t$. Chúng cũng kiểm tra tính chất nhóm @eq:exu-group cho con lắc, và việc một quỹ đạo của $x' = x^2$ thoát ra trước thời điểm bùng nổ.

## Quỹ đạo

::: definition def:exu-orbit (Quỹ đạo)
**Quỹ đạo** của một điểm $\boldsymbol{\xi} \in W$ là tập $\{ \varphi_t(\boldsymbol{\xi}) : t \in J(\boldsymbol{\xi}) \}$ các điểm của nghiệm cực đại của nó. Các phần với $t \ge 0$ và với $t \le 0$ là quỹ đạo thuận và quỹ đạo nghịch.
:::

::: lean def:exu-orbit
:::

Quỹ đạo quên đi thời gian: nó là ảnh của nghiệm, không phải đồ thị của nghiệm. Đồ thị nằm trong $\mathbb{R} \times W$, còn quỹ đạo nằm trong $W$. Trong mặt phẳng, các chân dung pha của Chương 2 vẽ các quỹ đạo, với một mũi tên chỉ chiều thời gian. Một điểm cân bằng, tức một điểm với $\mathbf{f}(\boldsymbol{\xi}) = \mathbf{0}$, có nghiệm hằng, và quỹ đạo của nó là điểm duy nhất $\boldsymbol{\xi}$.

::: proposition prop:exu-orbits-disjoint (Các quỹ đạo không cắt nhau)
Hai quỹ đạo của @eq:exu-autonomous hoặc bằng nhau hoặc rời nhau. Nói riêng, một quỹ đạo không phải là điểm cân bằng thì không bao giờ tới một điểm cân bằng trong thời gian hữu hạn.
:::

::: proof
Giả sử quỹ đạo của $\boldsymbol{\xi}$ và của $\boldsymbol{\eta}$ có chung một điểm: $\varphi_s(\boldsymbol{\xi}) = \varphi_r(\boldsymbol{\eta})$. Theo @thm:exu-flow, quỹ đạo của điểm $\boldsymbol{\zeta} = \varphi_s(\boldsymbol{\xi})$ là $\{ \varphi_{t + s}(\boldsymbol{\xi}) : t \in J(\boldsymbol{\xi}) - s \}$, chính là quỹ đạo của $\boldsymbol{\xi}$. Tương tự, nó là quỹ đạo của $\boldsymbol{\eta}$. Nếu quỹ đạo của $\boldsymbol{\xi}$ chứa một điểm cân bằng $\mathbf{p}$ thì nó là quỹ đạo của $\mathbf{p}$, tức $\{\mathbf{p}\}$, nên $\boldsymbol{\xi} = \mathbf{p}$.
:::

Mệnh đề này là lý do các quỹ đạo trong một chân dung pha không bao giờ cắt nhau. Một nghiệm có thể dần tới một điểm cân bằng khi $t \to \infty$, như các nghiệm của một điểm nút ổn định, nhưng nó không thể tới được điểm đó. Với một hệ không ôtônôm, ảnh của hai nghiệm trong $\mathbb{R}^n$ có thể cắt nhau, vì hai nghiệm có thể đi qua một điểm tại những thời điểm khác nhau với những vận tốc khác nhau. Chỉ có đồ thị của chúng trong $\mathbb{R} \times \mathbb{R}^n$ là luôn tách rời.

## Tập bất biến

::: definition def:exu-invariant (Tập bất biến)
Một tập $S \subseteq W$ là một **tập bất biến** của @eq:exu-autonomous nếu quỹ đạo của mỗi điểm của $S$ nằm trong $S$: $\varphi_t(\boldsymbol{\xi}) \in S$ với mọi $\boldsymbol{\xi} \in S$ và $t \in J(\boldsymbol{\xi})$. Nó là bất biến dương nếu điều này đúng với $t \ge 0$.
:::

::: lean def:exu-invariant
:::

Mỗi quỹ đạo là bất biến, và mỗi hợp các quỹ đạo cũng vậy. Một điểm cân bằng là bất biến, và tập các điểm có nghiệm dần tới nó khi $t \to \infty$ cũng vậy. Phần bù của một tập bất biến là bất biến, vì các quỹ đạo hoặc bằng nhau hoặc rời nhau. Với điểm yên ngựa tuyến tính của Chương 2, hai đường thẳng riêng là bất biến, và bốn góc phần tư mở giữa chúng cũng bất biến. Với các mô hình hai quần thể trong Chương 9 và 11, góc phần tư mở $x > 0$, $y > 0$ là bất biến, và điều này nói rằng các quần thể luôn dương. Tính bất biến dương yếu hơn. Một đĩa đóng mà trường hướng vào trong tại mỗi điểm trên biên của nó là bất biến dương (@exr:exu-sublevel): nghiệm có thể đi vào nhưng không thể đi ra.

::: check chk:exu-flow
1. Tìm dòng của $x' = 1 + x^2$ trên $\mathbb{R}$, và kiểm tra @eq:exu-group.
2. Hai nghiệm của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ đi qua cùng một điểm, nghiệm thứ nhất tại thời điểm $0$ và nghiệm thứ hai tại thời điểm $5$. Hai nghiệm liên hệ với nhau thế nào?
3. Với $x' = x(1 - x)$ trên $\mathbb{R}$, liệt kê các quỹ đạo và cho biết những khoảng nào là bất biến.
:::
