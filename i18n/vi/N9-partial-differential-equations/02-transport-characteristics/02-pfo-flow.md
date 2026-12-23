---
title: "Vận tốc biến thiên"
source: content/N9-partial-differential-equations/02-transport-characteristics/02-pfo-flow.md
source_hash: "58dedc82"
translator: agent
reviewed_by: ""
---

Một dòng sông chảy nhanh ở giữa và chậm ở hai bờ. Cho vận tốc phụ thuộc vào vị trí: $b \colon \mathbb{R}^n \to \mathbb{R}^n$ là một [[vector-field|trường vectơ]] lớp $C^1$, và
$$ u_t + b(x) \cdot \nabla u = 0 . $$ {#eq:pfo-transport}
Một hạt trong dòng chảy di chuyển dọc theo một nghiệm của $x' = b(x)$. Quy tắc dây chuyền cho
$$ \frac{d}{dt} u(x(t), t) = u_t + b(x(t)) \cdot \nabla u = 0 , $$
nên một lần nữa $u$ là hằng dọc theo quỹ đạo của mỗi hạt.

::: definition def:pfo-characteristic (Đường cong đặc trưng)
Một **đường cong đặc trưng** của @eq:pfo-transport là một đường cong $t \mapsto (x(t), t)$ trong $\mathbb{R}^n \times \mathbb{R}$ với $x'(t) = b(x(t))$. Cách giải một phương trình cấp một bằng một phương trình vi phân thường dọc theo các đường cong như vậy là **phương pháp đường đặc trưng**.
:::

::: lean def:pfo-characteristic
:::

Cho $\varphi_t$ là [[ode-flow|dòng]] của $b$, tức là $\varphi_t(\xi)$ là vị trí vào thời điểm $t$ của hạt xuất phát tại $\xi$.

::: theorem thm:pfo-transport (Vận chuyển bởi một dòng) {lean="none: Mathlib has no transport along the flow of a time-dependent vector field with the Jacobian of the flow"}
Cho $b \colon \mathbb{R}^n \to \mathbb{R}^n$ thuộc lớp $C^1$, và giả sử mọi nghiệm cực đại của $x' = b(x)$ tồn tại với mọi $t \in \mathbb{R}$. Cho $g \in C^1(\mathbb{R}^n)$. Khi đó @eq:pfo-transport có đúng một nghiệm $u$ lớp $C^1$ trên $\mathbb{R}^n \times [0, \infty)$ với $u(x, 0) = g(x)$, cụ thể là
$$ u(x, t) = g\big( \varphi_{-t}(x) \big) . $$ {#eq:pfo-flow-solution}
:::

::: proof
Tính duy nhất. Cho $u$ là một nghiệm và $\xi \in \mathbb{R}^n$. Đường cong $s \mapsto (\varphi_s(\xi), s)$ là đường đặc trưng, nên $u(\varphi_s(\xi), s)$ không phụ thuộc vào $s \ge 0$, và
$$ u(\varphi_t(\xi), t) = g(\xi) \qquad (t \ge 0) . $$ {#eq:pfo-along}
Theo @thm:exu-flow, $\varphi_t$ là một song ánh của $\mathbb{R}^n$ với ánh xạ ngược $\varphi_{-t}$. Đặt $\xi = \varphi_{-t}(x)$ để được @eq:pfo-flow-solution.

Sự tồn tại. Theo @cor:dep-ck với $k = 1$, ánh xạ $(t, \xi) \mapsto \varphi_t(\xi)$ thuộc lớp $C^1$ trên $\mathbb{R} \times \mathbb{R}^n$. Vậy hàm $u$ của @eq:pfo-flow-solution thuộc lớp $C^1$, và $u(x, 0) = g(x)$. Hàm này thỏa mãn @eq:pfo-along, vì $\varphi_{-t}(\varphi_t(\xi)) = \xi$. Lấy đạo hàm @eq:pfo-along theo $t$:
$$ u_t(\varphi_t(\xi), t) + b(\varphi_t(\xi)) \cdot \nabla u(\varphi_t(\xi), t) = 0 . $$
Mọi $(x, t)$ đều có dạng $(\varphi_t(\xi), t)$, nên @eq:pfo-transport đúng tại mọi điểm.
:::

Giả thiết về dòng đúng khi $\lVert b(x) \rVert \le A + B \lVert x \rVert$ với các hằng số $A$ và $B$ (@prop:exu-linear-growth), nói riêng là khi $b$ bị chặn. Nếu vận tốc còn phụ thuộc vào thời gian, cùng chứng minh đó vẫn đúng với ánh xạ nghiệm của $x' = b(x, t)$ thay cho $\varphi_t$ (@cor:dep-ck bao gồm trường hợp này).

Hãy so sánh hai phía của phương pháp. Phương trình vi phân thường $x' = b(x)$ có thể phi tuyến và khó giải, còn @eq:pfo-transport tuyến tính theo $u$. Một dòng giải phương trình vận chuyển cho mọi giá trị ban đầu $g$ cùng một lúc.

::: example ex:pfo-shear (Phép quay có trượt)
Cho $n = 2$ và $b(x) = \omega(|x|) (-x_2, x_1)$ với $\omega(r) = \frac{2}{1 + r^2}$. Một hạt ở lại trên đường tròn $|x| = r$ của nó, vì $x \cdot b(x) = 0$, và nó quay với vận tốc góc $\omega(r)$. Vậy $\varphi_t$ là phép quay đường tròn bán kính $r$ một góc $\omega(r) t$. Trường này thuộc lớp $C^1$ và $\lVert b(x) \rVert \le 2 \lVert x \rVert$, nên @thm:pfo-transport áp dụng được. Trong tọa độ cực, với $g = g(r, \theta)$, nghiệm là $u = g(r, \theta - \omega(r) t)$. Các hạt gần tâm quay nhanh hơn các hạt ở ngoài. @fig:pfo-flow cho thấy một hàng hạt thẳng trở thành một đường xoắn ốc như thế nào.
:::

::: figure fig:pfo-flow {fig=n9-pfo-flow width=0.95}
Dòng của @ex:pfo-shear tại các thời điểm $0$, $1$ và $3$. Một hàng hạt trên đoạn thẳng từ $(0, 0)$ đến $(3, 0)$ biến thành một đường xoắn ốc. Mỗi hạt ở lại trên đường tròn của nó, và các hạt ở trong quay nhanh hơn.
:::

Một phương trình dừng $b(x) \cdot \nabla u = 0$ không chứa thời gian, nhưng phương pháp vẫn như vậy: $u$ là hằng dọc theo các nghiệm của $x' = b(x)$. Khi đó các đường cong này trong $\mathbb{R}^n$ cũng được gọi là các đường cong đặc trưng.

::: example ex:pfo-rotation (Phép quay)
Xét $xu_y - yu_x = 0$ trong mặt phẳng. Vận tốc là $(-y, x)$, với các quỹ đạo $(r \cos s, r \sin s)$. Vậy $u$ là hằng trên mỗi đường tròn tâm tại gốc tọa độ, và mọi nghiệm $C^1$ trên mặt phẳng có dạng $u(x, y) = f(\sqrt{x^2 + y^2})$ với $f(r) = u(r, 0)$. Các giá trị $f(r)$ trên nửa đường thẳng $x = r \ge 0$, $y = 0$ có thể cho tùy ý, vì mỗi đường tròn cắt nó đúng một lần. Với một nghiệm $C^1$, $f$ phải thuộc lớp $C^1$ với $f'(0) = 0$, vì $u$ khả vi tại gốc tọa độ và $u(-r, 0) = u(r, 0)$. Các giá trị trên cả trục $x$ thì không thể cho tùy ý: một đường tròn cắt trục tại hai điểm, và đẳng thức $u(-r, 0) = u(r, 0)$ là bắt buộc.
:::

::: pitfall pit:pfo-global (Một dòng đến từ vô cực)
Cho $u_t + x^2 u_x = 0$ trên đường thẳng, với $u(x, 0) = 0$. Trường $x^2$ trơn, nhưng các nghiệm của nó bùng nổ trong thời gian hữu hạn, như trong @ex:exu-flow-quadratic. Hàm
$$ u(x, t) = \begin{cases} \big( t + \tfrac1x \big)^2 & \text{nếu } x < 0 \text{ và } t + \tfrac1x > 0 , \\ 0 & \text{trường hợp còn lại} \end{cases} $$
là một nghiệm thứ hai lớp $C^1$ trên $\mathbb{R} \times [0, \infty)$. Thật vậy, $t + \frac1x$ là hằng dọc theo các đường cong đặc trưng với $x < 0$. Hơn nữa, $s \mapsto \max(s, 0)^2$ thuộc lớp $C^1$, và $u = 0$ gần mỗi điểm $(0, t)$. Các đường cong đi qua các điểm với $x < -\frac1t$ không bao giờ xuất phát từ $t = 0$: đi ngược lại, chúng chạy ra $-\infty$ trước đó. Các giá trị ban đầu không nói gì về chúng.
:::

@alg:pfo-characteristics biến @eq:pfo-flow-solution thành một phép tính. Thuật toán đi ngược theo hạt từ $(x, t)$ về thời điểm $0$, bằng phương pháp Runge-Kutta cổ điển của N4 (@prop:dep-rk4-order), và đọc giá trị của $g$ ở đó.

::: algorithm alg:pfo-characteristics (Nghiệm tại một điểm)
1. đầu vào: trường $b$, giá trị ban đầu $g$, một điểm $x$, một thời điểm $t > 0$ và một số bước $N$
2. đặt $s = -t/N$ và $y = x$
3. lặp $N$ lần: tính $k_1 = b(y)$, $k_2 = b(y + \frac s2 k_1)$, $k_3 = b(y + \frac s2 k_2)$ và $k_4 = b(y + sk_3)$, rồi đặt $y = y + \frac s6 (k_1 + 2k_2 + 2k_3 + k_4)$
4. trả về $g(y)$
:::

```go file=examples/N9/transport/transport.go region=characteristics
y := append([]float64(nil), x...)
s := -t / float64(steps)
for k := 0; k < steps; k++ {
    k1 := b(y)
    k2 := b(along(y, s/2, k1))
    k3 := b(along(y, s/2, k2))
    k4 := b(along(y, s, k3))
    for i := range y {
        y[i] += s / 6 * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
    }
}
return g(y)
```

Với $u_t + xu_x = 0$, nghiệm chính xác là $g(xe^{-t})$. Với $g(x) = e^{-x^2}$, điểm $(2, 1)$ và $N = 10$ bước, chương trình cho sai số dưới $10^{-6}$, và với $20$ bước sai số nhỏ đi khoảng $16$ lần. Không cần lưới, và giá trị tại một điểm chỉ tốn một đường cong.

::: check chk:pfo-flow
1. Giải $u_t + u_x + 2yu_y = 0$ cho $u(x, y, t)$ với $u(x, y, 0) = g(x, y)$.
2. Tìm mọi nghiệm $C^1$ của $2u_x + 3u_y = 0$ trên mặt phẳng.
3. Trong @ex:pfo-shear, một hạt ở tại $(1, 0)$ vào thời điểm $t = \pi$. Từ $t = 0$ đến lúc đó nó đã quay một góc bao nhiêu? Tính $u(1, 0, \pi)$ với $g(x) = x_1$.
:::
